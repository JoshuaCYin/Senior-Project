# NOTE: Test code is written by Claude

import pytest
from fastapi.testclient import TestClient

from main import MAX_DAYS, app
from planner import confidence, connect, find_conflicts

client = TestClient(app)

VALID_REQUEST = {
    "allergens": ["milk"],
    "pantry": ["rice", "pasta"],
    "slots": {"breakfast": "restaurant", "lunch": "product", "dinner": "cook"},
    "days": 1,
}

# looks up the address by function name, so renaming the address doesn't break this
def test_lists_allergens():
    response = client.get(app.url_path_for("list_allergens"))
    assert response.status_code == 200
    assert {"milk", "peanut", "gluten"} <= set(response.json())

def test_valid_request_returns_a_safe_plan():
    response = client.post("/plan", json=VALID_REQUEST)
    assert response.status_code == 200
    plan = response.json()
    assert [slot["meal"] for slot in plan["slots"]] == ["breakfast", "lunch", "dinner"]
    assert all(slot["item"] for slot in plan["slots"])  # an empty plan would pass the next check
    with connect() as conn:
        assert find_conflicts(conn, VALID_REQUEST, plan) == []

# bad input has to give an error, never a plan
@pytest.mark.parametrize("change", [
    {"allergens": ["peanuts"]},
    {"slots": {"dinner": "cooking"}},
    {"slots": {"brunch": "cook"}},
    {"days": 0},
    {"days": MAX_DAYS + 1},
], ids=["misspelled allergen", "unknown situation", "unknown meal", "zero days", "too many days"])
def test_bad_input_is_rejected(change):
    assert client.post("/plan", json={**VALID_REQUEST, **change}).status_code == 422

# leaving allergens out must not be treated as "no allergies"
def test_missing_allergens_is_rejected():
    request = {key: value for key, value in VALID_REQUEST.items() if key != "allergens"}
    assert client.post("/plan", json=request).status_code == 422

# Open Food Facts completeness sometimes goes a little over 1
def test_product_confidence_stops_at_one():
    assert confidence({"situation": "product", "completeness": 1.1}) == 1.0

from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from planner import connect, make_plan

app = FastAPI(title = "Plannergy API")

# What a request looks like
MAX_DAYS = 7 # days that the plan accounts for

Meal = Literal["breakfast", "lunch", "dinner"] # only these exact words for the meals are allowed
Situation = Literal["any", "product", "restaurant", "cook"]

# we will check every request against this class and reject bad ones before the code runs
class PlanRequest(BaseModel):
    allergens: list[str]
    pantry: list[str] = [] # pantry is skippable
    slots: dict[Meal, Situation] = {}
    days: int = Field(default = 1, ge = 1, le = MAX_DAYS)



# Returns allergen list in JSON
@app.get("/allergens")
def list_allergens():
    with connect() as conn: # database connection
        rows = conn.execute("""
                            SELECT name
                            FROM allergen
                            ORDER BY name
                            """)
    return [row["name"] for row in rows]

# Sends user data and gets a plan back
@app.post("/plan")
def create_plan(request: PlanRequest): # requests must match the PlanRequest class
    with connect() as conn:
        try:
            return make_plan(conn, request.model_dump(), request.days)
        except ValueError as error:
            raise HTTPException(status_code = 422, detail = str(error)) # if request is invalid format, return 422
        
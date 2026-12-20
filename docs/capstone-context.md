# Capstone context

Background on Plannergy, pulled from the five Capstone I (CIS 482, Fall 2026) sprint progress reports. It covers what the project is for, what it has to do, and what was promised.

These are the plans as they stood when each report was written (September to November 2026). If this file and docs/decision-log.md disagree, the decision log is newer and wins. Known differences are listed at the end.

## The project in short

- Name: Plannergy (tentative). It was called Cookable in Sprint 1.
- Supervisor: Dr. Ayano.
- What it is: an allergy-safe meal planner that covers three eating situations in one plan: cooking at home, buying groceries, and eating out.
- Output: one default plan. Other options stay hidden unless the user asks for them, so they don't have to spend effort choosing.

## Problem and users

- Main users: people managing multiple major food allergies who want less safety checking and fewer daily meal decisions. Also people with other dietary limits, like vegetarian or kosher.
- Why it matters: less decision fatigue, time saved, and meals kept safe. The research also pointed to a real mental health burden from food allergies.
- How the problem changed after research: it went from "people with food allergies need recipes, restaurants, or products that are safe" to "people with allergies need a meal plan that considers multiple eating situations."

## Research findings (Sprint 2)

- Apps looked at include Samsung Food, Fig, and Spokin. Spokin couldn't be tested because it is iOS only.
- Many meal planning and recipe apps already have allergy tags and filters, so filtering alone isn't new.
- The gap: existing apps usually keep the three eating situations separate, and they give people options to sort through instead of helping them decide.
- A paper from about 6 years ago found most apps didn't try to drive engagement or have a unique user experience.
- Public food data exists but can be incomplete or out of date, and almost none of it covers cross-contamination.

## Requirements (Sprint 3)

The report only listed the most important ones. The full list, including FR2, FR3, and FR8, is in the [requirements doc](https://docs.google.com/document/d/1z1FAkt1iFY-RFZEff1mRNEPzKBp1jJz2OYUSHmjTuH4/edit?usp=sharing).

Functional:

- FR0: The user can create an account, log in, and log out. Allergens, pantry, and preferences are saved to the account.
- FR1: The user can save allergens from the 9 major US allergens, plus custom ingredients.
- FR4: The user chooses how many days the plan covers, and the system generates one default plan for that many days.
- FR5: The system leaves out any recipe, product, or menu item that contains a listed allergen.
- FR6: Every plan item shows a confidence label and its data source.
- FR7: If no safe option with data exists for a meal, the system says so and offers a fallback.
- FR9: Not worded in the report. It is tied to the eating out story (US4).
- FR10: Grocery list.
- FR11: Swap a plan item.
- FR12: Dislike feedback.

Non-functional:

- NFR1, safety: zero allergen conflicts across recommendations.
- NFR4, accessibility: readable contrast, labeled inputs, and a layout that adapts to phone, tablet, and desktop.
- NFR5, privacy and security: store only what's needed, use HTTPS, use location only when the user asks for eat-out options, don't sell data, hash passwords, and let each user see only their own data.
- NFR6, maintainability: code in Git with a README, and data import kept modular so new sources can be added.
- NFR7, cost: runs on free or very low-cost hosting.

### Priorities

- Must: FR0 to FR9, FR13, and NFR1 to NFR5. At least one option from each of the three situations should be able to appear in a plan. This is what makes the project different, so it has to be in the MVP.
- Should: FR10 (grocery list), FR11 (swap), NFR4 (accessibility), NFR5 (privacy).
- Could: FR12 (dislike feedback), an engagement layer (encouragements, reminders, gamification), multiple household profiles, a budget setting, and export to a calendar.

The report lists NFR4 and NFR5 under both Must and Should, so that still needs settling.

### Out of scope

Barcode or label scanning, ingredient substitution, any guarantee about cross-contamination, local restaurants without published allergen data, medical advice or allergy severity, native iOS or Android apps, payments or a business model, ordering or delivery, and nutrition or calorie tracking.

### User stories and acceptance criteria

| Story | Need | Requirements | Done when |
|---|---|---|---|
| US1: As someone with a peanut allergy, I want to enter my allergens so every suggestion is safe. | Safety | FR1, FR5, NFR1 | With an allergy saved, no plan item contains that allergen. Saved allergens are still there after logging out and back in. |
| US2: As a busy student, I want one plan for the week so I don't spend energy choosing. | Less effort | FR4, FR11 | One plan appears without picking options. Alternatives stay hidden until requested. |
| US4: As someone eating out with friends, I want a place with a dish I can eat. | Social eating | FR9, FR6 | The suggestion comes from a restaurant with published allergen data and shows its source. |

## Success measures

| Measure | Target |
|---|---|
| Allergen conflicts across 50+ test profile and plan combinations | 0 |
| Plans that can include all 3 eating situations, or show a fallback | 100% |
| Plan generation time | Under 5 seconds |
| Time from setup to first plan | Not sure, probably under 3 minutes |
| Default plan items testers keep without swapping | Over 60% |
| "How easy was deciding what to eat?" (1 to 5), before and after some use | Improves |
| Testers who correctly explain what the confidence labels mean | Over 80% |
| System Usability Scale score | 68 or higher |

## Design and technology (Sprint 4)

- Frontend: React.
- Backend: FastAPI and Python, for routing and the plan generation.
- Database: PostgreSQL on Supabase, run locally in Docker for the prototype.
- Logins: Supabase Auth, with email and password plus sign-in through services like Google.
- Data: Open Food Facts trimmed to US products, hand-entered restaurant menu items, and scraped recipes. Import scripts only run when adding data.
- Hosting: local Docker for the prototype, then Azure for the app and Supabase for the database and logins.

Alternatives and why they weren't picked:

- Frontend: plain HTML/CSS/JS (too much hand-written code for interactive screens), Angular/Vue/Svelte (less popular), Django templates (harder to make interactive), Streamlit (not for apps with accounts).
- Backend: Django (more than needed, kept as the backup), Flask (no automatic data checking or docs), Node/Express and PHP (don't use my Python skills).
- Database: SQLite (one write at a time, and cloud hosts can wipe the file), MongoDB (awkward for linked data), MySQL (Supabase isn't built on it).
- Logins: building it myself (too many security edge cases).
- Data: Spoonacular, Edamam, and Nutritionix (small free tiers, kept as backups), USDA FoodData Central (no apparent allergen tags, also a backup), Google Places (much better coverage, but needs a credit card and doesn't allow caching, so saved for when there are real users).
- Hosting: Render (free servers sleep and the free database is deleted after 30 days, kept as a backup), Vercel (close second), Google Cloud Run (needs a credit card, possible backup), AWS (free credits already used), Neon and Azure PostgreSQL (would split the data from the logins).

## Risks and backup plans

- Not enough safe options for people with many allergies. This is one of the riskiest assumptions. The plan was to count safe items for profiles with 1, 3, and 5 allergens, then narrow the MVP or add backup data sources if there are too few. The Sprint 5 report doesn't give results for this count.
- The app may not be useful. Show the prototype to people with allergies and get feedback.
- Missing allergen data in a default plan. Add a clear note on the meal, next to the "always double-check" note.
- Allergen labels in the data don't match what users are allergic to. Use a custom allergen list to map them.
- Recipe ingredient text is hard to clean up. Test on a small set, hand-fix the ones that fail, and write down why.
- Recipe sites may block scraping. Check their terms, and enter recipes by hand if needed.
- Passing login tokens between React, FastAPI, and Supabase. Build a small "log in and fetch one thing" test early.
- One user seeing another's allergy data. Only trust the user ID in the checked login token, test that user A can't read user B's plan, and look at Row Level Security.
- Leaked passwords or keys. Keep them in a file that never goes to GitHub.
- Security is the least familiar area. Follow the OWASP Top 10 checklist.
- Learning React and FastAPI together may take too long. Fall back to Django.
- Free tiers change or sleep. Package the app with Docker so it can move.
- Hosting and connecting all the parts is usually a shaky phase.
- The full planning algorithm may be more complex than expected, since eating habits vary so much.

## What the proof of concept showed (Sprint 5)

Built: the plan generation, run from the terminal. It checks allergens across menu items, products, and recipes, checks recipe ingredients against a pantry, and then filters, scores, and picks meals. Products came from Open Food Facts in a local database. Restaurants, recipes, and user profiles were stand-in data. There was no frontend and no user tables.

Results: it passed its three checks (generates plans, avoids allergens, ranks meals into a default plan). US-only Open Food Facts data came to about 72.5 MB, which should fit the Supabase free tier.

Main lessons:

- Defining and matching allergens was the hardest part. Simple text matching gives false positives, and ingredients go by many names. The tag lookup table with an "unsure" flag came out of this.
- The lookup table labels came from Claude and weren't checked row by row.
- The project looks feasible, but a truly practical version may take a year or two.
- The scope needs firm limits, because there's always more this could do.

Design changes that came out of it:

- Leftovers should be part of the plan. One recipe can fill more than one meal slot, now or later, and the user can add or remove leftovers by hand.
- Plans need a set structure: plan, then meal, then meal item. That lets items be swapped and combined.

## Spring plan (Capstone II)

| Weeks | Work | Milestone |
|---|---|---|
| 1-2 | User tables with some fake users, logins, saved plans, more recipes and restaurants | Foundational backend done |
| 3-4 | React screens connected to the API, components for the needed features, start deployment and logins if possible, buy a domain if needed | Foundational frontend done |
| 5-6 | Deploy to Azure and Supabase, Cloudflare setup, basic security check | Live link |
| 7-8 | Coding buffer, and ask a few people to test | Testers onboarded |
| 9-10 | Run the success measures, fix bugs | Results compared to the targets above |
| 10-12 | Cleanup, look into a phone app, and try should and could haves if there's time | Ready deliverables |

Week 10 is in two rows because that's how the report has it.

To have ready before spring: a basic design prototype or style guide, more basic recipe and restaurant data, and the user tables. Signing up for Azure can happen any time.

## What has changed since the reports

- The app is now mobile first and will be an installable website (a PWA), decided 2026-11-24. The reports talked about maybe using React Native later.
- The prototype has an API now (backend/main.py, started 2026-12-07). The Sprint 5 report describes a terminal script only.

## Original files

The reports, diagrams, tech stack table, naming notes, and presentation script are in Downloads/CIS 482/Archive on the project owner's laptop. The comparative analysis paper is there too.

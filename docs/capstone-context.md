# Capstone context

Background on Plannergy, pulled from the five Capstone I (CIS 482, Fall 2026) sprint progress reports. It covers the research, what the proof of concept showed, and what has changed since.

The requirements, design, plan generator, pages, and roadmap are in [docs/specs](specs/README.md), copied word for word from the original documents. Use those instead of this file for what the app has to do.

These are the plans as they stood when each report was written (September to November 2026). If this file and docs/decision-log.md disagree, the decision log is newer and wins. Known differences are listed at the end.

## The project in short

- Name: Plannergy (tentative). It was called Cookable in Sprint 1.
- Supervisor: Dr. Ayano.
- What it is: an allergy-safe meal planner that covers three eating situations in one plan: cooking at home, buying groceries, and eating out.
- Output: one default plan. Other options stay hidden unless the user asks for them, so they don't have to spend effort choosing.

## Research findings (Sprint 2)

- Apps looked at include Samsung Food, Fig, and Spokin. Spokin couldn't be tested because it is iOS only.
- Many meal planning and recipe apps already have allergy tags and filters, so filtering alone isn't new.
- The gap: existing apps usually keep the three eating situations separate, and they give people options to sort through instead of helping them decide.
- A paper from about 6 years ago found most apps didn't try to drive engagement or have a unique user experience.
- Public food data exists but can be incomplete or out of date, and almost none of it covers cross-contamination.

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

## Before spring

To have ready: a basic design prototype or style guide, more basic recipe and restaurant data, and the user tables. Signing up for Azure can happen any time.

## What has changed since the reports

- The app is now mobile first and will be an installable website (a PWA), decided 2026-11-24. The reports talked about maybe using React Native later.
- The prototype has an API now (backend/main.py, started 2026-12-07). The Sprint 5 report describes a terminal script only.

## Original files

The reports, diagrams, tech stack table, naming notes, and presentation script are in Downloads/CIS 482/Archive on the project owner's laptop. The documents the specs were copied from are in Downloads/2026 Fall Semester/CIS 482.

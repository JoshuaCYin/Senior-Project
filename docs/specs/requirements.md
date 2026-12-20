# Requirements

_Copied word for word from: [CIS 482] Sprint 3 Deliverables._

## Requirements

### Functional (each written so it can be tested):

- FR0: The user can create an account, log in, and log out. Allergens, pantry, and preferences are saved to the account.
- FR1: The user can save allergens from the 9 major US allergens, plus custom ingredients.
- FR2: The user can add, edit and remove pantry items manually.
- FR3: The system stores recipes with their ingredients tagged by allergen.
- FR4: The user chooses how many days the plan covers, and the system generates one default plan for that many days
- FR5: The system leaves out any recipe, product or menu item that contains a listed allergen.
- FR6: Every plan item shows a confidence label and its data source.
- FR7: If no safe option with data exists for a meal, the system says so and offers a fallback, such as a pantry meal.
- FR8: Every recommendation includes a “double-check before eating” notice.
- FR9: Eat-out suggestions come only from restaurants with published allergen info or known-safe restaurants in the area the user picks.
- FR10: The plan favors recipes that use pantry items and builds a grocery list for whatever is missing.
- FR11: The user can view the alternatives for any meal (hidden by default) and swap one in.
- FR12: The user can mark a meal as disliked so it is suggested less often.
- FR13: The user can delete their account and all of their data.

### Non-functional (quality targets rather than features):

- NFR1, Safety: Zero allergen conflicts across recommendations (and the test suite if we build one).
- NFR2, Performance: A 7-day plan generates in under 5 seconds.
- NFR3, Usability: A new user can set up a profile and get a first plan in under 3 minutes without help.
- NFR4, Accessibility: Readable contrast, labeled inputs, layout adapts to phone, tablet, and desktop screen sizes.
- NFR5, Privacy and security: Store only what’s needed; HTTPS; location used only when the user asks for eat-out options; no selling of data; passwords hashed; each user can only see their own data.
- NFR6, Maintainability: Code in Git with a README; data import kept modular so new sources can be added later.
- NFR7, Cost: Runs on free or very low-cost hosting.

## User Stories

| Story | Stakeholder Need | Requirements | Acceptance Criteria |
|---|---|---|---|
| US1: As someone with a peanut allergy, I want to enter my allergens so every suggestion is safe. | Safety | FR1, FR5, NFR1 | Given an allergy is saved, when a plan is made, no item contains that allergen. After logging out and back in, saved allergens are still there. |
| US2: As a busy student, I want one plan for the week so I don’t spend energy choosing. | Less effort | FR4, FR11 | One plan appears without picking options; alternatives stay hidden until requested |
| US3: As someone on a budget, I want meals that use what I already have. | Cost, pantry | FR2, FR10 | Pantry-matching recipes rank first; the grocery list shows only missing items |
| US4: As someone eating out with friends, I want a place with a dish I can eat. | Social eating | FR9, FR6 | Suggestion comes from a restaurant with published allergen data and shows its source |
| US5: As a cautious user, I want to know how sure the app is. | Trust | FR6, FR7, FR8 | Every item has a label; when data is missing, the app shows a fallback, never a guess |
| US6: As a user who dislikes a suggestion, I want to swap it quickly. | Control | FR11, FR12 | A swap takes 2 taps or fewer; a disliked item isn’t suggested again |
| US7: As a user who knows safe restaurants, I want a plan that prioritizes them. | Safety, trust, social eating | FR9 | Suggestion comes from a known-safe restaurant shows its source (e.g., that the user approved it) |

Note: each story starts from a stakeholder need, worded as if they were from a user, and the table shows which requirements make the app meet that need, with the acceptance criteria showing how I can check it.

## Prioritization

### Must

- FR0-FR9, FR13
- NFR1-NFR5
- At least one option from each of the three situations should be able to appear in a plan (this is the differentiator, so it must be in the MVP)

### Should

- FR10 (grocery list), FR11 (swap), NFR5 (privacy)

### Could

- FR12 (dislike feedback)
- An engagement layer (encouragements, reminders, gamification)
- Multiple household profiles
- A budget setting
- Export to a calendar
- Password reset by email, email code login, or signing in with a third-party account (e.g., Google)

### Out of Scope (after MVP, far future, or never)

- barcode or label scanning
- ingredient substitutions
- any guarantee about cross-contamination
- local restaurants without published allergen data
- medical advice or allergy-severity handling
- native iOS or Android apps
- payments or a business model
- ordering or delivery
- nutrition and calorie tracking

## Constraints & Assumptions

### Constraints

- One developer
- The MVP must be built within the capstone timeline
- The MVP is a responsive web app that runs in modern desktop and mobile browsers
- Near-zero budget
- Data must be free, public, or easy to obtain
- Data coverage is weak for small towns and local restaurants

### Assumptions

- Users know their own allergens
- Published allergen menus and Open Food Facts are sufficiently accurate for my prototype
- Users have access to the Internet and a modern web browser
- I can test this on myself and/or other

## Project Success Measures

| Measure | Target |
|---|---|
| Allergen conflicts across 50+ test profile and plan combinations | 0 |
| Plans that can include all 3 eating situations, or show a fallback | 100% |
| Plan generation time | < 5 sec |
| Time from setup to first plan | Not sure, probably < 3 min |
| Default plan items testers keep without swapping | > 60% |
| Decision easiness score (“How easy was deciding what to eat?” 1-5 scale), before vs after some use | Improves |
| Testers who correctly explain what the confidence labels mean | > 80% |
| SUS score (https://en.wikipedia.org/wiki/System_usability_scale) | 68 or higher (industry average) |

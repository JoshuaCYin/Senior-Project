# Design and technology

_Copied word for word from: [CIS 482] Sprint 4 Deliverables._

## Chosen Technologies

- Frontend: React
- Backend: FastAPI
- Database: PostgreSQL on Supabase
- Logins: Supabase Auth
- Data: Open Food Facts (trimmed to US), hand-entered restaurants, scraped recipes
- Hosting: Local with Docker for prototype, Azure + Supabase for deployment

## Justifications

- React, Tailwind CSS: Widely used in industry, can carry over to a phone app later with React Native
- FastAPI: Uses Python which I’m familiar with; checks incoming data automatically, includes automatic documentation It can also serve the phone app later.
- PostgreSQL on Supabase: PostgreSQL can handle many users at once, runs as its own server, JSON (jsonb) search support, and includes data checking. I’ve also used it in the past. Supabase because it would be alongside the logins, it offers a free tier, and it supports PostgreSQL.
- Supabase Auth: Specialists handle password safety and security; should be able to work for a phone app later.
- Data: Free; should offer enough data for a prototype.
- Hosting: Local with Docker is free + fast, and Docker makes moving easy. Azure offers a free student tier + widely used in industry, Supabase offers a free tier. I already used my free credits on AWS, otherwise that would’ve been the first option.

## Proposed Architecture/Design

- Frontend: React handles the interface and interactions.
- Backend: FastAPI and Python handle routing and the plan-generation algorithm.
- Database: A PostgreSQL database stores the user data, plans, and food-related data.
- Supabase Auth handles sign ups and logins, allowing both plain email + password sign-in and social/3rd-party sign-in (e.g., Google).
- The import scripts only run occasionally, when I want to add data to the system. It would scrape recipes, import products from Open Food Facts, and format restaurant menu item data, then feed those to the database.
- The database for the prototype would be on a local Docker image, then moved to Supabase or Azure later on

## Alternatives Considered and Why They Weren’t Chosen

### Frontend:

- plain HTML, CSS, JS: interactive screens like drag-and-drop meal plans mean writing lots of code to keep the page in stable by hand. React handles that, and it can carry over to a phone app later.
- Angular/Vue/Svelte: doesn’t seem as popular as React
- Django templates: harder to make very interactive, don’t carry to a phone app.
- Streamlit: not for apps with user accounts

### Backend:

- Django: Bigger and with more built in than needed when React handles the frontend, but kept as a backup.
- Flask: no automatic data checking or built-in automatic documentation
- Node.js/Express: doesn’t use my Python skills. I might reconsider it once I’m more familiar with JavaScript
- PHP: doesn’t use my Python skills, and less common for new apps. It also seems like those who use it don’t like it.

### Database:

- SQLite: only one write at a time, is a single file that cloud hosts can wipe on restart.
- MongoDB: stores flexible documents rather than tables, so more hassle for data needing lots of linking.
- MySQL: capable for my project, but Supabase isn’t built on it, and there are fewer free hosts (from what I could see).

### Login:

- Building it myself: unusual/not recommended, and lots of edge cases and security to learn about

### Data:

- Spoonacular/Edamam/Nutritionix: small/limited free tiers, then paid. If there isn’t enough data in my chosen sources, these would be backups.
- USDA FoodData Central: focused on nutrition, no apparent allergen tags. Also a backup source
- Google Places: extremely better coverage, but needs a credit card on file and disallows caching. Saved for when real users need it.

### Hosting:

- Render: Free servers sleep after being idle for 15 minutes, and free database is deleted after 30 days. Kept as a backup.
- Vercel: close but not as used in industry
- Google Cloud Run: needs a credit card on file. Possible backup.
- AWS: free credits already used.
- Neon (for database): capable, but would add another platform, splitting from the Supabase logins.
- Azure PostgreSQL (for database): free for only 12 months, and also splits data from logins.

## Risks and Backup Plan

### Design risks:

- (One of the riskiest assumptions) Not enough safe options for people with multiple and many allergies, which could be caused by both quality and quantity of the data: For Sprint 5, I would count safe items for profiles with 1, 3, and 5 allergens, and if there are too few, narrow the MVP’s scope or add data sources (the backups).
- My project may not be useful: I would show the prototype to some people with allergies and gather their feedback.
- Missing allergen data on one of the default plans: add a clear note on the meal(s), alongside the “always double-check” note.

### Integration risks:

- The data’s allergen labels don’t always match what users are allergic to: a custom allergen list maps the data’s allergen labels and the ingredient words
- Turning recipe ingredient text into clean ingredients is hard (when the ingredients aren’t listed by themselves): I would test on a small set of recipes and hand-fix the ones that fail, and document how/why.
- Recipe sites may block scraping: check their policies/terms, and fall back to entering recipes by hand.
- Making React, FastAPI, and Supabase pass login tokens to each other correctly: I would build a small “log in and fetch one thing” test early on.
- Open Food Facts may not fit in the 500MB database on the Supabase free tier: I would trim it to US products and the columns I need

### Security risks:

- One user seeing another’s allergy data: the backend would only trust the user ID inside the checked login token, plus a test where user A tries to read user B’s plan. There’s also the bonus that PostgreSQL seems to include Row Level Security.
- Login Weaknesses: I would use Supabase Auth (as planned) or tested libraries, and not invent my own code that could be insecure.
- Leaked passwords or keys: I would keep them in a file that’s excluded from GitHub/anywhere public.
- Security is my least familiar area: I can learn about/follow the OWASP Top 10 checklist

### Technology risks:

- Learning React and FastAPI at the same time might be too time-consuming: I can fall back to Django, as mentioned earlier.
- Free tiers change, sleep, or pause: I plan to package the app with Docker so it can move hosts more easily.

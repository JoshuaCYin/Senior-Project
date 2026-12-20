# Specs

What Plannergy has to do and how it's planned to work. These files are copied word for word from my Capstone I (CIS 482, Fall 2026) documents, so only the layout was changed. This README is the only file here that isn't a copy.

- [overview.md](overview.md): problem statement, objectives, users, and proposed solution
- [requirements.md](requirements.md): functional and non-functional requirements, user stories, priorities, scope, constraints, and success measures
- [design.md](design.md): technologies, architecture, alternatives, and risks
- [plan-generator.md](plan-generator.md): how plans are made (filter, score, pick) and what needs to change
- [pages.md](pages.md): the app's pages by priority
- [roadmap.md](roadmap.md): the spring semester plan

If these disagree with docs/decision-log.md, the decision log is newer and wins. For example, design.md mentions React Native for a later phone app, but the app is now going to be an installable website (decided 2026-11-24).

## Still to decide

Places where the documents disagree or leave something open. Don't guess on these, ask the project owner.

- Privacy (NFR5) is listed as both Must and Should.
- FR12 says a disliked meal is suggested less often, but US6 says it isn't suggested again.
- Signing in with a third-party account like Google is a Could in requirements.md, but design.md has it as part of the logins.
- FR10 favors recipes that use pantry items, but the note in plan-generator.md says the plan shouldn't prefer cooking at home if the user doesn't want it to. Only recipes can earn the 30 percent for pantry match, so "any" meals lean toward cooking.
- FR7 gives a pantry meal as an example fallback, but the prototype only shows a message to try a different eating situation.
- overview.md mentions diet history and a short reason for the default choice. Neither one has a requirement.
- pages.md has product search and recipe search as Should, but there are no requirements for them.
- Week 10 is in two rows of the spring plan.
- Sprint 4 planned to count the safe items for profiles with 1, 3, and 5 allergens. The documents don't give any results for it.

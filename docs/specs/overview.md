# Overview

_Copied word for word from: [CIS 482] Sprint 3 Deliverables, [CIS 482] Sprint 2 Deliverables, [CIS 482] Project Proposal._

## Finalized Problem Statement

People with food allergies make many small, high-stakes food decisions every day, whether they’re cooking at home, buying groceries or eating out. Existing apps handle these three situations separately and return lists of options, so the user still needs to do the deciding and be subject to the worry.

## Project Objectives

- O1: Produce one top-ranked, allergy-safe meal plan that mixes home cooking, grocery products and eating out.
- O2: Never recommend an item that contains one of the user’s listed allergens, based on the data available.
- O3: Be upfront and honest about missing or uncertain data instead of guessing (in other words, don’t be confidently incorrect).
- O4: Reduce the time and effort it takes to decide what to eat.
- O5: Be free to use.

## Stakeholders/User Analysis

| Stakeholder | Realistic User Example | Key Needs |
|---|---|---|
| Primary: adult with food allergies who plans their own meals | John, 20, college student, peanut & tree nut allergies. Has access to a small kitchen, tight budget, eats out with friends around twice a week | • a safe plan he can trust<br>• less mental effort<br>• uses what he already has<br>• fits his budget |
| Primary: working adult with food allergies | James, 30, shellfish & egg allergies, wants to plan the week on Sunday | • a fast weekly plan<br>• grocery list<br>• quick swaps if needed |
| Secondary: parent or caregiver | A parent plans meals for a child with food allergies | Same needs as above, but for someone else (multi-person support can be a “could have”) |
| Supervisor & course | Dr. Ayano | A working, documented, testable MVP |
| Data sources | Open Food Facts, chain restaurant allergen menus | • correct attribution<br>• respect of their usage terms |

## My Solution

These findings suggest an opportunity for my project to stand out by combining home cooking, grocery shopping, and eating out into one personalized tool. Rather than simply presenting information and leaving users to compare options, my tool would use users’ allergies, dietary restrictions, preferences, and history to recommend a default choice with a brief explanation and a few alternatives.

## Goal

The goal is to reduce decision fatigue and make everyday food choices easier without taking control away from the user.

## Why This Problem Is Important

This problem affects a large number of people with food allergies. The burden is constant, subtly draining their physical and mental energy every day. To avoid worst-case scenarios, people with food allergies need to pay close attention to available restaurants and grocery stores, as well as to the labels, ingredients, contact, and cross-contamination in their foods. For example, in small towns or tourist attractions, finding allergen-free foods can be extremely difficult, which requires people with allergies to prepare and pack a meal ahead of time.

Safety is of the utmost concern for this population, and when combined with the invisible nature of many ingredients (such as peanuts or soy) in end products, the constant need for vigilance negatively affects mental health [3]. A solution would help users by reducing decision fatigue, saving time, and keeping meals safe.

## Solution Approach

My project will be an automated meal planner for people with multiple food allergies. I am proposing a web app that reduces the need to make meal decisions while delivering relevant, allergy-safe meal options by surfacing a single default plan that accounts for three eating situations: cooking at home, eating out, and shopping.

## Gap Identified

A gap I identified was that existing food allergy apps often cover only one part of eating (cooking at home, buying groceries, or eating out), and if they are all included, they don’t base plans on all three. Furthermore, they give people information or options to sort through rather than actually helping them decide what to eat.

## My Proposed Solution

My tool would ingest diet history, restrictions, preferences, and other user information, synthesize them, then list options and present to the user a default choice with a short reason, plus a few top-ranked alternatives. The tool would leave the final decision to the user while reducing overall decision-making effort without sacrificing the quality of the choices.

The project is feasible because the data needed mostly exists and is free or public. Open Food Facts offers an API (although tightly rate limited) and downloadable product and ingredient data, and many chain restaurants publish allergen menus online. Filtering by allergens, matching to a pantry, and ranking options are standard programming problems that fit my existing skills in Python, SQL, and data work. The MVP is also small, with no scanning or substitutions, and I can test it on myself within one semester.

The most significant feasibility concern is the quality and coverage of the data. Recommending a default choice, or any choice for that matter, would only work if the data is complete, accurate, and reliable, and it would be weakest where the problem is worst (small towns, local restaurants with no public allergen info or reviews). To manage this, the MVP would only use sources with published allergen data, show how confident each suggestion is, and fall back to a clearly labeled backup option when nothing nearby has data, instead of guessing.

One immediate ethical risk that comes to mind is an unsafe or unrealistic recommendation. Additionally, there may be data privacy and security concerns, such as location or dietary habits. To address these, the interface could remind users to double-check suggestions, and the MVP would store no real health data.

## Conclusion

My project addresses the draining process of meal planning for people with multiple food allergies by developing a web app that recommends one relevant meal plan. It will be evaluated using the time it takes to reach a meal plan, how often the default suggestion is accepted, and my own rating of how much effort it required, compared with planning the same meals without the app.

## References

[1] Food Allergy Research & Education (FARE), “National Indicator Report on Food Allergy,” FoodAllergy.org. [Online]. Available: https://www.foodallergy.org/resources/national-indicator-report-food-allergy. [Accessed: Sep. 28, 2026].

[2] C. M. Warren, O. N. Aktas, L. J. Manalo, T. R. Bartell, and R. S. Gupta, “The epidemiology of multifood allergy in the United States: A population-based study,” Ann. Allergy Asthma Immunol., vol. 130, no. 5, pp. 637–648.e5, May 2023, doi: 10.1016/j.anai.2022.12.021.

[3] T. B. Casale et al., “The mental health burden of food allergies: Insights from patients and their caregivers from the Food Allergy Research & Education (FARE) Patient Registry,” World Allergy Organization Journal, vol. 17, no. 4, Art. no. 100891, 2024, doi: 10.1016/j.waojou.2024.100891. [Online]. Available: https://pmc.ncbi.nlm.nih.gov/articles/PMC10973659/.

[4] F. Mandracchia, E. Llauradó, L. Tarro, R. M. Valls, and R. Solà, “Mobile phone apps for food allergies or intolerances in app stores: Systematic search and quality assessment using the Mobile App Rating Scale (MARS),” JMIR mHealth and uHealth, vol. 8, no. 9, Art. no. e18339, Sep. 2020, doi: 10.2196/18339. [Online]. Available: https://mhealth.jmir.org/2020/9/e18339.

[5] Spokin, "About the Spokin app." [Online]. Available: https://www.spokin.com/about-the-spokin-app. [Accessed: Sep. 28, 2026].

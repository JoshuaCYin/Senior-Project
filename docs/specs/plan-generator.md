# Plan generator

_Copied word for word from: [CIS 482] Sprint 5 Deliverables (presentation script), [CIS 482] Master Document._

## How the Plan Generator Works

So, how does it actually make a plan? It works in three steps: filter, score, and pick.

Step one is the filter. We get all the options from the three eating situations: products, restaurant menu items, and recipes.

Then we filter out anything that contains any of the user's allergens. This is the main step that decides if something is safe or not.

and then step two is the score. Each safe option gets a score based on two things:

- One, confidence: how much we can trust the allergen data for that option. Restaurant items get a high confidence, because the restaurant publishes its own allergen chart (and we’re trusting them). Recipes are also high, because we (should) know every ingredient. For store products, it depends on how complete the product's information is in Open Food Facts.
- And two, we do a pantry match: we check how many of a recipe's ingredients the user already has at home. If you have all of them, that's a full match. Products and restaurant items don't use the pantry, so they get zero here.

Then the score is a weighted sum of those two things: 70 percent confidence, and 30 percent pantry match. Both go from 0 to 1, so that final score does too.

For example, say the user has rice at home. A plain rice recipe has a confidence of 0.85, and a full pantry match of 1. So its score is about 0.9. A restaurant item has a higher confidence, 0.9, but no pantry match, so it only gets about 0.63.

So the rice wins.

I picked 70/30 as the weights because safety and trust should matter the most. But of course, these numbers are just a starting point, and I can adjust them later with feedback from testers.

finally, Step three is the pick. The program sorts all the options from the highest score to the lowest. Then it fills the meals in two passes:

- First, the meals where the user picked a specific eating situation. For example, if they want to cook breakfast, it takes the best recipe.
- Then, it fills the meals set to "any." They get the best options that are left, from any situation.

It never uses the same option twice. And if there is no safe option left for a meal, it doesn't crash or guess.

It just shows a message that tells the user to try a different eating situation for that meal.

## What Changed and What Is Still Risky

As I was building this prototype, I discovered some changes I need to make in my plans and design.

First, I need to account for leftovers. People often cook once and produce several servings, and then eat it over a few meals. So the plan needs to support that.

Second, a meal can have more than one item, like a sandwich and a drink. So the hierarchy would basically be that a plan will consist of meals, and each meal consist of individual items.

There are also still some risks. Connecting everything and putting it online so that other people can see it is always a difficult step, in my experience. And the full plan generator may be more complex than I think, because people eat in so many different ways, and if I want this to help as many people as possible, it would need to account for a lot of things.

## Note from the master document

Uh plan shouldn’t prefer cooking at home if the user doesn’t want it to

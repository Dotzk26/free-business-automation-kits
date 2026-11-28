# Block P3: Price choice and margin check

**What it does:** helps the owner choose their new prices by showing the numbers from their own data: the current price, what a % they name would give, the change, and (if they give a cost per unit) the margin now and after, checked against their target. **The owner decides every price.** Claude writes down exactly what they decide in the price plan.
**Good for:** owners who know they need to raise prices but freeze at "by how much?". Seeing their own numbers side by side makes the decision theirs, and quicker.
**Starting trust level:** 1 (Report). Numbers and a plan file only.

## What Claude may and may not do
| Claude may | Claude may not |
|---|---|
| Show the current price, the result of a % the owner names, the change per unit and per month (from units per month) | Suggest a price or a %, say what "the market" charges, or look up competitors |
| Work out the margin from the owner's own cost estimate, and say "meets your target" or "below your target" | Say a price is "too low", "right" or "what you should charge" |
| Round the way the owner says ("nearest dollar", "end in 5") | Round on its own |
| Point out facts in the data: "3 clients pay an older rate", "Move-out clean is below your target at 340" | Decide anything for the owner, or fill a New price the owner didn't say |
| Show "if every client stays" money per month, as plain arithmetic | Predict how many clients will stay or leave |

If the owner asks "what should I charge?", say kindly: "That's your call, and you know your clients and costs best. I can show you what different numbers would look like. Which % shall I show first?" Then show 2 or 3 the owner names.

## Ask the owner
1. Would you like a margin check? Then: roughly what does each item cost you per unit (time, wages, products, travel, fees)?
2. Do you aim for a margin? (Optional, for example 40%.)
3. Which increases shall I show you? (For example 5% and 10%, or a set amount.)
4. How should prices be rounded?
5. For each item: what is the new price? Items not changing keep today's price.
6. For each client on an older or special rate: what is their new rate?
7. When do the new prices start, and when should the notices go out?

## How it runs
1. Read the Prices tab and the client rates from P1.
2. Show a small table per item (in chat, in the owner's language and currency):
   | Item | Now | +5% | +10% | Cost | Margin now | Margin at +10% |
   Only the columns the owner asked for. Plain numbers, no colour words like "great" or "risky".
3. Write the owner's decision for each item into `my-business/price-plan.md` (from `templates/PRICE_PLAN-template.md`) in their words, with the date. Then copy those numbers into the Prices tab New price column.
4. List clients whose current rate isn't the list price, with their rate, and ask for each new rate. Write the answers into the plan and the client's "New rate for this client" cell.
5. Show the Summary money lines as a rough guide: per month now, if every client stays, and the rough number of clients who could leave before the month is lower than now. Say it plainly: "This is arithmetic on your own numbers, not a forecast."
6. Read the plan back and ask: "These are your new prices and dates. OK?" Only an OK moves setup on.

## Test
At setup: change one cost or one new price at the owner's request and show how the margin check and the Summary change. Then put it back if they want.

## Safety
- No price ever comes from Claude. Every New price traces to the owner's words in the plan's change log.
- Never change a price in any app or website (safety_rules.md).

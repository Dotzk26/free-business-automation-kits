# BONUS: Best sellers and slow movers

**What the owner gets:** once a month (or every Monday, their choice), a short list from the sales export they already drop: the top 10 items or services by sales and by quantity, the items that sold least or not at all, and what moved up or down the list compared with last period. One extra tab in the KPI sheet, no extra work.
**How it works:** reads the item or product column of the same sales export N2 already reads (if the export has one), groups by item, and writes a small table plus 3 lines in the report.
**Starting trust level:** 1 (Report). Read-only on the export; writes only the owner's own sheet and report. Never Level 2 or higher.

## When to offer it
- After the first 2 weekly reports, or when the owner asks "what sells best?", "what should I stop stocking?", "which service is most popular?".
- Only if the sales export has an item, product or service column. If it doesn't, say so honestly and show the owner where an "item sales" or "product sales" report usually is in their app, so they can add that export to the drop.

## The rules that matter
- **Facts, not advice.** "Oat latte was the top item by sales" is a fact. "Stop selling the seed loaf" is a decision for the owner. Slow movers are listed as "sold least", never "should be dropped".
- Item names come from the export exactly. Variants (sizes, colors) are grouped only if the owner says so.
- Discounted, refunded and free items follow the numbers brief's sale rules.
- Small numbers: an item that sold 2 vs 1 is not "up 100%". Only show percentage changes for items with at least 10 units in both periods.
- No customer details. Item totals only.

## Set it up
Create `my-business/automations/best-sellers/` with `RULES.md` (export and item column, period, grouping rules, items to ignore such as "bag fee" or "tip", change log), `log.md`, and `TASK.md` (written like `templates/month-review-task.md`, run monthly after the month-in-review, or added as a step to the weekly TASK if the owner wants it weekly). Add a tab called **Items** to the KPI sheet (backup first): Period · Item · Quantity · Sales · Share of sales · Rank · Rank last period · Change in rank. Test, then schedule with the owner's approval, as in SETUP Stage 6.

## Ask the owner
1. Monthly or weekly?
2. By sales, by quantity, or both? (default both)
3. Items to leave out (fees, tips, gift cards, delivery)?
4. Group variants (sizes, flavors, colors) or keep them separate?
5. How many in each list? (default top 10 and bottom 5)

## How it runs
1. Read the period's sales export(s) with the read tool: item, quantity, amount, date. Keep rows inside the period.
2. Group by item (with the owner's grouping rules), sum quantity and sales, rank both ways.
3. Compare with last period's ranks from the Items tab.
4. Write the period's rows to the Items tab (new rows only; never rewrite old periods).
5. Add 3 lines to the report: top item and its share of sales; the biggest climber or faller (10+ units); items that sold least or not at all (from items seen in the last 3 periods).
6. Log it.

## Test
Run it on last month's export (or the backfilled weeks). Show the Items tab. Ask "Does this match what you see on the shelf or in the diary?"

## Safety
- Read-only. Never changes prices, stock, menus, listings or the app.
- No advice on what to drop or reprice. For money decisions: talk to your accountant.

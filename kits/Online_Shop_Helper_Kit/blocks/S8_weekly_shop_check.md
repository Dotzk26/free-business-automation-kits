# Block S8: Weekly shop check (report and low-stock heads-up)

**What it does:** once a week, a short shop report from the seller's exports and the shop check log: orders, top products, refunds, the questions customers asked most, plus a simple **low-stock heads-up** (products at or under the seller's level) and a health check of the setup.
**Good for:** knowing what sold, what's running low and what customers keep asking, in 2 minutes on Monday.
**Starting trust level:** 1 (Report). It reads exports and logs and writes a report to the seller. It changes nothing on its own and sends nothing to customers.

## Ask the seller
1. Which day and time for the weekly report? (A few hours after you download fresh exports, for example Monday 11 AM.)
2. Low-stock level: one number for all products (default 3) or per product? Which products to skip (made to order, print-on-demand, digital)?
3. What matters most to you? (orders, top products, refunds, questions, stock)

## How it runs
1. **Find the exports:** the newest orders, products and inventory files in `my-shop/exports/`. If the newest orders export is older than 8 days, write the report with what exists and put "Download a fresh orders export" at the top. If there is no export at all, report only from the log and Gmail order emails, and say so.
2. **Count, from the data only** (last 7 days, and the 7 days before for comparison):
   - **Orders:** number of orders and items, gross sales total in the seller's currency as shown in the export (say "before fees" unless the export shows net).
   - **Top products:** the 5 best sellers by units (and by sales if the export has line totals).
   - **Refunds:** number and total refunded, if the export has refund columns; otherwise "not in this export".
   - **Questions:** from `my-shop/log.md`: number of customer questions by type (where is my order, shipping, sizing, returns, downloads, other), the 3 questions asked most, how many Needs owner items are still open.
   If a number can't be worked out, write "not known", never guess.
3. **Low-stock heads-up** (from the products or inventory export only): list products and variants with stock at or under the seller's level, skipping the products the seller excluded. One line each: product, variant, stock now. If the export has no stock column, say so. **That's all:** no reorder quantities, no supplier orders, no forecasts, no changes to stock. (If the seller wants reorder planning, they can use their platform's tools or another tool built for it.)
4. **Patterns,** carefully: say "seems to" with one week of data; only call it a pattern after 3 or more weeks (for example "sizing questions keep coming for the linen shirt").
5. **Suggest next week** (max 5 bullets): add an FAQ answer that came up 3 times, a clearer size note on a listing (the seller edits it), a fresh orders export mid-week, pins for a top product, a listing to refresh. Suggestions only; the seller says yes before any RULES.md or brief change.
6. **Write** the report to `my-shop/weekly/<date>.md` from `templates/weekly-report-template.md`.
7. **Notify** in under 200 characters: "Last week: 23 orders, top seller Gold Hoops, 1 refund, 4 items low on stock. 2 need you. Open Claude for details." (example numbers)
8. Run the short health check from SUPPORT.md L0 and add any problem to the report.

## Test
Run it on the exports from setup. Ask "Does this match what you saw?"

## Safety
- Read only. No sending, no changes to exports, the shop or stock.
- No income or growth promises. Numbers are what the exports and log show, nothing more. First names or order numbers only; no addresses.

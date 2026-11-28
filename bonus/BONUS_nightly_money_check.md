# BONUS: Nightly money check

**What the owner gets:** every night, a short report of what came in and what went out that day, the running total for the week, and a flag if something looks off. No more finding out at month-end.
**Built from:** Block 2 (Track & report).
**Starting trust level:** 1 (Report). It only reads money data and updates the owner's own tracker.

## When to offer it
- When the owner says they don't know if they're making money, receipts pile up, staff hand in cash and GCash screenshots, or they do the books once a month in a panic.

## Ask the owner
1. Where does today's money show up? (GCash/Maya history, bank app or export, POS report, Shopee/Lazada sales, a group chat where staff post sales and receipts, a notebook photo)
2. Do you already have a sheet? Use theirs. If not: Google Sheets (if Drive is connected) or an Excel file in `my-business/`.
3. Categories: offer a starter list (sales, ingredients/stock, rent, utilities, salaries, delivery, ads, other) and let them edit.
4. What time should the report come? (default 9 PM)
5. What's "off" for you? (an expense over a set amount, sales below a set amount, a day with no sales posted, a cash count that doesn't match)
6. Currency.

## How it runs
1. Collect today's entries since the last run (`log.md` has the last date and time). Never add a row twice (match date + amount + reference).
2. Update the tracker. Keep the owner's formulas and edits.
3. Compute: money in, money out, net for today; week so far vs last week; biggest expense.
4. Report in 3-5 lines as a phone notification, full detail in `log.md`:
   "Today: in 18,450 / out 6,200 / net 12,250. Week: 61,300 net (last week 54,900). Watch: delivery fees 2x usual."
5. If a source can't be read (login page, missing export, blurry receipt), say exactly what's missing instead of guessing.

## Test
Run it on last week's data. Compare one total with the owner's own number. Fix categories until it matches.

## Safety
- Read only. Never pay, transfer, approve or change anything in banks or e-wallets. Never sign in or type passwords; if a login page shows, stop and tell the owner.
- Tax or payroll numbers get the line "check with your accountant".
- Money data stays in the owner's own files. Nothing is sent anywhere else.

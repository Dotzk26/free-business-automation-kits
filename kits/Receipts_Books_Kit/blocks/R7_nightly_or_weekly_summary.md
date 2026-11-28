# Block R7: Nightly or weekly summary

**What it does:** after each run, tells the owner in a few lines what was added, the totals so far this month, and what needs their eye, so they never have to open the sheet to know where things stand.
**Good for:** knowing your numbers every week instead of finding out at month-end.
**Starting trust level:** 1 (Report). It only reads the sheet and sends a short note.

## Ask the owner
1. **Nightly or weekly?** Nightly (a short note after each run) or weekly (one note, e.g. Monday 8 AM, with the nightly runs still filling the sheet quietly). Owners with few receipts usually prefer weekly.
2. How should it reach you? Phone notification through the Claude mobile app (best, if available), or a summary file you open in the Drive app (`Books/Summaries/`), or an email to yourself (Gmail connector, if available).
3. What's "worth a heads-up" for you? (a single cost over a set amount, a month's spending on one category above a set amount, the Please check list growing past a number)

## How it runs
1. Read the Monthly Summary and tonight's new rows (R4) and the Please check list (R5).
2. **Write the summary** from `templates/books-update-template.md` to `Books/Summaries/<YYYY-MM-DD>.md` (and a copy in `my-business/books/summaries/`):
   - added tonight: number of receipts and income entries, money out and money in;
   - month so far: income, expenses, difference (income minus expenses), top 3 expense categories;
   - Please check: number of items and the first 3 questions;
   - possible duplicates left out of the totals: number;
   - heads-ups from the owner's own thresholds, as plain facts ("Fuel this month is 310, above your 250 heads-up").
3. **Notify** (under 200 characters), for example: "Books: 6 receipts added (out 184.20). November so far: in 3,240 / out 1,905. 2 to check. Open Claude for details." (example numbers) PushNotification tool if available; if it isn't loaded, load it with tool search first.
4. Weekly mode: the same, covering the last 7 days, plus open Please check items older than 14 days (once).
5. Log it in `my-business/books/log.md`.

## Wording rules
- Numbers only as the sheet shows them. "Difference" or "money in minus money out", never "profit" or "taxable income".
- No advice ("you should cut fuel"). Facts and the owner's own heads-ups only.
- No customer or staff surnames, no card digits.

## Test
Send a summary for the test batch through the chosen channel. Ask "Is this the right length? Anything you want added or removed?"

## Safety
- Read only. Never change rows here.
- A summary is not the owner's approval of anything.

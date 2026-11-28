# Block R9: Weekly check

**What it does:** once a week, checks that the books pipeline is healthy and the sheet adds up, and asks the owner to tick off the rows they've checked.
**Good for:** catching small problems (sync stopped, a misread pattern, a task paused) before month-end.
**Starting trust level:** 1 (Report). It reads, checks and reports. It changes nothing on its own.

## Ask the owner
1. Which day and time? (e.g. Monday 8 AM, or with the weekly summary if R7 is weekly.)
2. How do you want to "check" rows? (A: open the sheet and type "Yes" in Checked by owner. B: tell Claude "this week's rows are fine" after looking at the weekly summary, and Claude writes "Yes" for exactly those rows.)

## How it runs
1. **Health check** (SUPPORT.md L0, read-only): scheduled tasks enabled and ran when expected; synced folder reachable and Drive for desktop up to date; files waiting in `Receipts Inbox` for more than 2 days; pending-rows.csv empty; the sheet opens and the Monthly Summary still has formulas; Drive storage nearly full?
2. **Sheet sanity check:**
   - totals in Monthly Summary match a fresh sum of the Transactions rows for this month (excluding Possible duplicate and Excluded);
   - no row with an amount stored as text, a date stored as text, or a blank category;
   - no Entry ID used twice;
   - every row from the last 7 days has a receipt link or path (or Source "No receipt").
3. **Accuracy pattern check:** look at rows the owner corrected this week. If the same kind of mistake happened twice (e.g. a faded vendor's totals), suggest one fix (a vendor rule, a photo tip, Route B for that vendor). Suggest only; change RULES.md only with a yes.
4. **Checked by owner:** count rows from last week not yet checked. Ask once: "12 rows from last week aren't checked yet. Want to look now?"
5. **Bonuses:** if the first month-end pack is done and the bonuses haven't been offered (setup-status.md), add one line offering them.
6. Write the report to `my-business/books/weekly/<date>.md` and include a 1 to 2 line version in the weekly summary.

## Test
Run it once at the end of setup. Ask "Does this make sense to you?"

## Safety
- Read only, except writing "Yes" in Checked by owner for the exact rows the owner named.
- No advice about spending or taxes in the report.

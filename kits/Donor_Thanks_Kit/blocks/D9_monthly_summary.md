# Block D9: Monthly summary

**What it does:** on the first work day of each month, writes a short summary of last month's gifts and donors from the donor sheet: number of gifts and total, by fund and source, new donors, returning donors, thank-yous sent on time, receipts done, lapsed donors, opt-outs, and anything waiting. Ready to read at a board meeting.
**Good for:** treasurers and boards who want the numbers without building a report.
**Starting trust level:** 1 (Report). It reads the sheet and the log and writes a report. It changes nothing on its own.

## Ask the owner
1. Which day? (Default: the first work day of the month.)
2. Who reads it? (Owner only, or a version for the board with donor IDs instead of names.)
3. What matters most? (Totals by fund, new donors, thank-you speed, receipts.)

## How it runs
1. Work out from the GIFTS and DONORS rows for last month, with the same rules as the SUMMARY sheet (the SUMMARY sheet itself always shows the month of its Report date, usually the current month; don't change the setting for the report): gifts and total, by fund and by source; new donors (first gift last month); returning donors; monthly donors active; thank-yous sent and how many within the target days (from "Date received" and "Thank-you sent"); thank-yous still open; receipt letters done and still to do; lapsed donors and lapsed notes sent; opt-outs. If a number can't be worked out, write "not known", never guess.
2. **Compare** with the month before and the same month last year if the sheet has it. Say "seems to" with one or two months of data; only call it a trend after 3 or more months.
3. **Waiting list:** overdue thank-yous, receipts to do, Needs owner items older than a week, exports not dropped for a source this month, impact facts older than 12 months.
4. **Suggest** (max 5 bullets): a new impact fact to collect, a fund name to tidy, a second approver if thank-yous were late, a source to export more often. Suggestions only; the owner says yes before any RULES.md or brief change.
5. **Write** the report to `my-org/donors/monthly/<YYYY-MM>.md`. Board version (if wanted): totals and counts only, donor IDs instead of names, no emails or addresses.
6. **Notify** in under 200 characters, no names: "November: 42 gifts, 9 new donors, all thanked on time. 3 receipts to do. Open Claude for details." (example numbers)
7. The monthly task also runs D8 and the short health check (SUPPORT.md L0).

## Test
Run it on the gifts imported in setup. Ask "Does this match what you saw?"

## Safety
- Read only. No sending, no sheet changes beyond the monthly backup.
- Numbers are what the sheet shows, nothing more. No fundraising promises or forecasts.
- Anonymous donors are never named. Board versions carry no personal details.

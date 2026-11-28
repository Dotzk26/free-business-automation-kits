# Block R9: Monthly "who's due" summary

**What it does:** on the 1st of each month, a short summary from the sheet: who is due this month and next month (by service and area), what last month's reminders led to (booked, declined, opted out, no reply), who is overdue or lapsed, the call or text list, and a health check of the setup. Plus a reminder to drop a fresh job history export.
**Good for:** planning the month's schedule and seeing that the reminders really bring jobs back.
**Starting trust level:** 1 (Report). It reads the sheet and the log and writes a summary. It changes nothing on its own.

## Ask the owner
1. Which day and time? (Default: the 1st of each month, 8 AM.)
2. What matters most to you? (Bookings from reminders, who's due by area, overdue customers.)

## How it runs
1. **Due this month and next:** count and list (first name, service, area, due date, status) from the sheet's Customers tab and the "Due by month" table on the Summary tab.
2. **Last month's results** from the Outcomes tab and the log: due emails sent, follow-ups sent, booked (and how many after the follow-up), declined this time, opt-outs, closed, no reply, bounced. If a number can't be worked out, write "not known", never guess.
3. **Waiting:** approved drafts not yet sent; "Needs owner" items older than 2 days; customers who asked for a later month ("call me in May") whose month has come.
4. **Overdue and lapsed:** counts, and the oldest 10 by first name and service (owner decides).
5. **Call or text list:** customers with no email who are due.
6. **Patterns,** carefully: "seems to" with 1 or 2 months of data; only call it a pattern after 3 or more months (for example "most bookings seem to come from the first email, not the follow-up", only if the log shows it).
7. **Suggest** (max 5 bullets): an interval to adjust, a season rule, a reminder that got corrected often, customers with missing emails to collect at their next visit. Suggestions only; the owner says yes before any change.
8. **Fresh export reminder:** "Please drop this month's export from [field service app] into `my-business/job-history/` so new jobs are counted." (Skip if the source is Gmail invoices only.)
9. **Write** the summary from `templates/MONTHLY_SUMMARY-template.md` to `my-business/service-due/monthly/<YYYY-MM>.md`.
10. **Notify** in under 200 characters: "December: 23 customers due, 9 booked from last month's reminders, 2 opted out. 4 to call. Open Claude for details." (example numbers)
11. Run the short health check from SUPPORT.md L0 and add any problem to the summary.

## Test
Run it on the setup sheet. Ask "Does this match what you expected?"

## Safety
- Read only. No sending, no sheet rewrites beyond the weekly backup.
- No income or growth promises. Numbers are what the sheet and log show, nothing more. First names or Customer IDs only.

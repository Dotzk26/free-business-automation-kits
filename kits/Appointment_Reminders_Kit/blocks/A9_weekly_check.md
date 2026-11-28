# Block A9: Weekly check

**What it does:** once a week, a short report from the sheet and the log: appointments, reminders sent, confirmed, rescheduled, cancelled, late cancels, no-shows, rebooked, plus a few careful suggestions and a health check of the setup.
**Good for:** seeing whether reminders and confirmations are working for your business, with real numbers from your own sheet.
**Starting trust level:** 1 (Report). It reads the sheet and the log and writes a report. It changes nothing on its own.

## Ask the owner
1. Which day and time for the weekly report? (for example Monday 8 AM)
2. What matters most? (no-shows, late cancels, confirmations, gaps, a particular staff member)

## How it runs
1. **Count** from the sheet and log for last week: appointments; reminders sent (48h, 24h, by Claude, by the owner, by the tool); confirmed; reschedule offers and how many led to a new time; cancelled; late cancels; no-shows; not marked; rebook messages sent; rebooked. If a number can't be worked out, write "not known", never guess.
2. **Compare carefully:** only against the owner's own earlier weeks in this sheet. With fewer than 4 weeks of data, say "too early to tell". Never compare with industry figures or promise a drop in no-shows.
3. **Waiting list:** approved drafts not sent; Needs owner items older than 2 days; appointments still Not marked; clients flagged for repeat no-shows.
4. **Suggest next week** (max 5 bullets): a prep note that clients asked about, a service with more late cancels, a reminder time that seems to get fewer confirmations, a source that keeps missing emails, gaps that keep appearing. Suggestions only; the owner says yes before any change.
5. **Write** the report to `my-business/appointments/weekly/<date>.md`.
6. **Notify** in under 200 characters: "Last week: 42 appointments, 36 confirmed, 2 no-shows, 1 rebooked. Open Claude for details." (example numbers)
7. Run the short health check from SUPPORT.md L0 and add any problem to the report.

## Test
Run it on the appointments read in setup. Ask "Does this match what you saw?"

## Safety
- Read only. No sending, no sheet rewrites beyond the weekly backup.
- No income or no-show reduction promises. Numbers are what the sheet and log show, nothing more. First names or appointment numbers only.

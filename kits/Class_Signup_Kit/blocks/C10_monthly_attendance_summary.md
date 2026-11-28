# Block C10: Monthly attendance summary

**What it does:** on the 1st of each month, a short summary from the roster: last month's sessions, seats offered and booked, fill rate, attended, no-shows, cancellations, the waitlist (how many joined, how many got a seat), feedback in a few lines, this month's sessions with seats left, and a health check of the setup.
**Good for:** seeing which classes fill, which need a push, and whether the reminders keep no-shows down.
**Starting trust level:** 1 (Report). It reads the roster and the log and writes a summary. It changes nothing on its own.

## Ask the owner
1. Which day and time? (Default: the 1st of each month, 8 AM.)
2. What matters most to you? (Full classes, no-shows, waitlists, which class people come back for.)

## How it runs
1. **Last month** (by class start date) from the Summary tab's "Monthly attendance" column and the Signups tab: sessions held, sessions cancelled, seats offered, seats booked, fill rate, attended, no-shows, attendance rate (of people marked), sign-ups cancelled, joined a waitlist, got a seat from the waitlist. Per class: the same in one line each. If a number can't be worked out (attendance not marked), write "not known", never guess.
2. **Emails sent last month** from the log: confirmations, waitlist notes, reminders, seat offers, thank-yous; opt-outs.
3. **Feedback:** 3 to 5 one-line summaries from `my-business/roster/feedback.md` (first names only), plus any "Needs owner" feedback still open.
4. **This month:** every upcoming session with seats, booked, seats left, waitlist and status. Under minimum or Missing info first.
5. **Waiting:** approved drafts not yet sent; "Needs owner" items older than 2 days; sessions still waiting for attendance.
6. **Patterns,** carefully: "seems to" with 1 or 2 months of data; only call it a pattern after 3 or more months (for example "the Saturday taster seems to fill a week ahead", only if the roster shows it).
7. **Suggest** (max 5 bullets): add a date for a class with a long waitlist, move a class that keeps missing its minimum, mark attendance more often, collect missing emails. Suggestions only; the owner says yes before any change.
8. **Write** the summary from `templates/MONTHLY_SUMMARY-template.md` to `my-business/roster/monthly/<YYYY-MM>.md`.
9. **Notify** in under 200 characters: "November: 14 classes, 112 seats booked, 9 no-shows, 6 seats filled from waitlists. Open Claude for details." (example numbers)
10. Run the short health check from SUPPORT.md L0 and add any problem to the summary.

## Test
Run it on the setup roster (or a sample roster). Ask "Does this match what you expected?"

## Safety
- Read only. No sending, no roster rewrites beyond the weekly backup.
- No income or growth promises. Numbers are what the roster and log show, nothing more. First names or Sign-up numbers only; no child's details beyond a first name.

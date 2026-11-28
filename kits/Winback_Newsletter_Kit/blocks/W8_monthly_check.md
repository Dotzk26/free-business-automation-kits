# Block W8: Monthly check

**What it does:** once a month, a short report: list size and health, new opt-outs, how many were emailed per segment, how many came back after a win-back email, and (if the owner pastes or exports them) the newsletter app's own numbers. Plus a few suggestions and a health check of the setup.
**Good for:** knowing whether the emails are worth it, without a dashboard.
**Starting trust level:** 1 (Report). It reads files and writes a report. It changes nothing on its own.

## Ask the owner
1. Do you want to paste or export your newsletter app's report each month (opens, clicks, unsubscribes)? (optional; Claude never logs into the app)
2. What matters most to you? (people coming back, bookings, list growth, fewer unsubscribes)

## How it runs
1. **Count** from the working file, the do-not-email list and the log: customers OK to email, Excluded, Do not email (new this month), No email; emailed per segment this month; "came back after the email" (a newer visit after their win-back email); newsletter sent yes or no.
2. **App numbers (optional):** if the owner exported or pasted their app's campaign report, add opens, clicks and unsubscribes exactly as shown. Note that open numbers in many apps are rough because of email privacy features. Never estimate numbers that aren't there; write "not known".
3. **Patterns,** carefully: say "seems to" with one or two months of data; only call it a pattern after 3 or more months.
4. **Suggest next month** (max 5 bullets): a segment window to adjust, an offer to retire or refresh (from the owner's list), a subject line style that got more replies, material to gather, people to re-permission. Suggestions only; the owner says yes before any change.
5. **Write** the report to `my-business/reports/<YYYY-MM>.md`.
6. **Notify** in under 200 characters: "November: 22 emailed in win-back, 4 came back after the email, 3 unsubscribed. Open Claude for details." (example numbers)
7. Run the short health check from SUPPORT.md L0 and add any problem to the report.

## Test
Run it once after setup on the setup batch. Ask "Does this match what you saw?"

## Safety
- Read only. No sending, no changes beyond writing the report.
- No income or growth promises. Never say an email "caused" a visit or sale; say "came back after the email". Counts and first names only.

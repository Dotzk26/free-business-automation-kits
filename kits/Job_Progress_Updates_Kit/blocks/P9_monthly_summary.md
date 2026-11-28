# Block P9: Monthly summary

**What it does:** once a month, drafts a short summary for each client with an active (or just finished) job: what got done this month, what's next month, decisions still open, and the schedule, with 4 to 8 of the month's best photos. Also writes the owner a one-page overview of all jobs from the Job Sheet.
**Good for:** property owners who live elsewhere, longer builds, and clients who skim weekly emails.
**Starting trust level:** 2 (Draft) for client summaries; 1 (Report) for the owner's overview.

## Ask the owner
1. Which jobs get a monthly summary? (default: active jobs longer than 4 weeks, and all property management clients)
2. Which day? (default: the first work day of the month)
3. Monthly summary instead of weekly updates for some clients? (some property owners prefer one email a month)

## How it runs
1. **Client summaries:** for each chosen job, read last month's **sent** updates (Updates tab, Status Sent, and the update files in `my-business/jobs/<id>/`), the open Decisions and any notes since the last update. Write the summary from `templates/update-monthly-TEMPLATE.md` using only facts already sent or in the owner's notes. Pick 4 to 8 photos already used in last month's updates (P3 rules still apply). Build the PDF and Gmail draft (P5), add to the REVIEW (P6), Updates row Type "Monthly summary" (P8).
2. **Owner overview** (`my-business/monthly/<YYYY-MM>.md`): from the Monthly tab and the Jobs tab: updates sent, jobs active, jobs with no update for more than 10 days, decisions open and overdue, jobs marked Behind in their last update, updates skipped and why. If a number can't be worked out, write "not known", never guess.
3. **Suggestions** (max 5): for example "J-102 has had no photos for 2 weeks", "3 decisions are overdue on J-101: a reminder?" Suggestions only.
4. **Notify** in under 200 characters: "Monthly summaries ready for 3 clients. 2 decisions overdue. Reply OK all or open Gmail Drafts."

## Test
In setup, run the owner overview once on the setup data. Client summaries start at the first month end.

## Safety
- Same facts rules as P4. A monthly summary never adds a fact that wasn't in a sent update or the owner's notes.
- No progress percentages unless the owner gave them. No cost totals unless the owner gave them.

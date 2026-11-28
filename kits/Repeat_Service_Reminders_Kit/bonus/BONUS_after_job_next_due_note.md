# BONUS: After-job "next service due" note

**What the owner gets:** the day after a job, a short thank-you email to that customer that says what was done and when the next service is due, and asks one simple question: "Want a reminder when it's due?" Customers know what to expect, their next due date is set in the sheet right away, and the owner builds a list of customers who said yes to reminders.
**How it works:** reads new jobs from the job history (R1: the export, Gmail invoices or "done: Mike, AC tune-up today"), drafts one note per finished job for the owner's OK, and updates the sheet when the customer answers.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved notes) only when the owner asks. Never Level 4.

## When to offer it
- After the first monthly summary, or when the owner mentions customers forgetting, "they never know when to call us", or missing emails.
- Skip it if the owner's field service app already sends a job-complete email the owner likes; offer to add the "next due" line to that email's wording instead (the owner changes it in their app).

## The rules that matter
- Only customers who just had a job done. One note per job. No promos, no review request in the same email (keep it simple), no newsletter sign-up.
- The "next due" date comes from the Services interval (or the customer's override). If the service is a one-off, no note unless the owner wants a plain thank-you.
- "Yes, remind me" is noted in the sheet (Notes: "Asked for reminders [date]"). That's useful in countries where consent matters (EMAIL_RULES.md).
- "No reminders, thanks" means Opt-out = Yes. The opt-out line is in every note.

## Set it up
Create `my-business/automations/after-job-note/` with `RULES.md` (same layout as `templates/reminder-RULES.md`, keeping only what applies: where new jobs come from, wait time, send hours, wording, change log), `log.md`, and `TASK.md` (written like `templates/daily-reply-check-task.md`, run once a day on work days). Test, then schedule with the owner's approval, as in SETUP Stage 7.

## Ask the owner
1. How do I know a job is finished? (A new row in the export, an invoice email in Gmail, or you tell me "done: ...".)
2. How long after the job? (Default: the next working day at 10 AM.)
3. What should the note say about the job? (One line, for example "We tuned up your furnace and replaced the filter." Never prices or technical findings unless you write them.)
4. Ask "Want a reminder when it's due?" or just say "We'll send you a reminder"? (Default: ask; in some countries asking is the safer choice.)

## How it runs
1. Once a day, list jobs finished since the last run that don't have a note yet. Skip Do not contact, commercial accounts, "Check first", and customers with an open complaint.
2. Draft: "Hi [first name], thanks for having us today. [One line on what was done, from the owner.] Your next [service] will be due around [Month YYYY]. Want me to send you a reminder a few weeks before? Just reply yes." plus the opt-out line and footer. 4 to 5 lines.
3. Add the drafts to the day's REVIEW as "After-job note" items. Send only what the owner approves (R7 rules).
4. Replies: "yes" adds "Asked for reminders [date]" to Notes; "no" sets Opt-out = Yes; questions or complaints go to the owner (Needs owner).
5. Make sure the sheet row has the new Last service date (R2), so the next due date is right.

## Test
Draft notes for the last 3 finished jobs, don't send. Check the wording and the next due dates with the owner.

## Safety
- Only customers who just had a job done. One note per job. No promos, no pressure, no technical claims the owner didn't write.

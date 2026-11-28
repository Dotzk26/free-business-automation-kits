# BONUS: Client decision reminders

**What the owner gets:** when a client decision in the Job Sheet (tile color, hedge type, keep or replace) is close to or past its needed-by date and still open, a short, polite reminder email (or paste text) drafted for the owner's OK. Jobs stop waiting on choices people forgot about.
**How it works:** reads the Decisions tab (Status Open, a Needed by date the owner gave), drafts one reminder per decision, and lists them in the REVIEW. Same "draft, approve, then send" flow as the updates.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved reminders) only when the owner asks. Never Level 4.

## When to offer it
- After the first 2 weekly runs, or when the owner mentions clients who are slow to decide, or the Monthly tab shows overdue decisions.

## The rules that matter (read before setup)
- **Only decisions with a needed-by date the owner gave.** No date, no reminder (the weekly update still lists the decision).
- **What happens if it's late:** only if the owner's note says so, in the owner's words ("if we don't have it by Monday, tiling moves a week"). Never invent consequences, extra costs or pressure.
- **At most 2 reminders per decision**: one 2 days before the needed-by date (optional), one the day after it passes. Then the decision goes to the owner as "Needs owner: call the client?"
- If the decision is already mentioned in this week's update, no separate reminder that week.
- When the client answers (the owner says "Grace picked hornbeam", or Claude sees the reply in Gmail at the next run), set the decision to Answered and stop.

## Set it up
Create `my-business/automations/decision-reminders/` with `RULES.md` (same layout as `templates/update-RULES.md`, keeping only what applies: reminder timing, delivery, voice notes, never-say list, change log), `log.md`, and `TASK.md` (written like `templates/weekly-update-task.md`, run once a day at a time the computer is on, or folded into the weekly run if the owner prefers fewer tasks). Test, then schedule with the owner's approval, as in SETUP Stage 7.

## Ask the owner
1. Reminder before the date as well as after, or only after? (default: only after)
2. Daily check, or only with the weekly run?
3. Any client who should never get reminders (the owner calls them instead)?

## How it runs
1. Read the Decisions tab: Status Open, Needed by given, and (today is 2 days before, or the day after) the date. Skip decisions already in a draft this week.
2. Draft each reminder: first name, the decision in one line, the owner's needed-by date, the owner's reason if given, a thank-you. 2 to 4 lines. Email clients: Gmail draft in the client's update thread. Paste clients: text in the REVIEW.
3. Add them to the REVIEW as "Decision reminder" items. Send only what the owner approves (P7 rules).
4. Log each one (date, job ID, decision #, sent yes or no) in the Job Sheet Notes for that decision.

## Test
Draft reminders for any open decision with a past date, don't send. Check the tone with the owner and save it in RULES.md.

## Safety
- No made-up deadlines, costs or consequences. Polite, short, from the owner's facts.
- Only to the client(s) in the job card.

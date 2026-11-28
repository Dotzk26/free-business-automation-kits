# BONUS: Review requests after a job

**What the owner gets:** after a job is done or a client's appointment is over, a short, friendly thank-you email asking for an honest review, drafted for the owner's OK. Every finished client gets the same request, so more real customers leave reviews.
**How it works:** reads finished jobs from the lead sheet (Status Won or Booked with a past date) or the calendar, drafts one request per client, and lists them in the REVIEW. Same "draft, approve, then send" flow as the lead replies.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved requests) only when the owner asks. Never Level 4.

## When to offer it
- After the first full week, or when the owner mentions reviews, Google ratings, "nobody leaves reviews", or wanting more word of mouth.

## The rules that matter (read before setup)
- **Ask every finished client the same way.** Never ask only happy clients and skip unhappy ones (that's "review gating", which the US FTC's rule on consumer reviews targets, and many review sites ban too).
- **Never offer anything for a review** (no discount, gift or entry into a draw), and never ask for a specific star rating.
- **Never write a review**, suggest review text, or post reviews for anyone.
- Clients with an open complaint get no request; the owner handles them first.
- One request per client per job, plus at most one gentle reminder (optional, owner's choice), then stop. Stop words mean no further emails.

## Set it up
Create `my-business/automations/review-requests/` with `RULES.md` (same layout as `templates/lead-RULES.md`, keeping only what applies: where finished jobs come from, review link, wait time, send hours, voice notes, never-say list, change log), `log.md`, and `TASK.md` (written like `templates/lead-run-task.md`, run once a day). Test, then schedule with the owner's approval, as in SETUP Stage 6.

## Ask the owner
1. Where do you want reviews? (Google Business Profile review link, Facebook Page, a booking site.) Get the exact public review link. Claude never logs into those sites.
2. How do I know a job is finished? (Status Won or Booked with a date in the past in the lead sheet, a calendar event that ended, or the owner says "done: Hannah".)
3. How long after the job? (default: the next day at 10 AM)
4. Which clients never get a request? (complaints, friends and family, certain business clients)
5. A gentle reminder after 5 days: yes or no? (default no)

## How it runs
1. Once a day, list finished jobs since the last run that don't have a request yet and aren't on the skip list or Do not contact.
2. Draft each request: first name, a thank-you for the specific job ("thanks for having us for your end of lease clean"), one line asking for an honest review if they have a minute, the review link, a sign-off. 3 to 4 lines. Email clients: Gmail draft in their thread. Paste clients: text in the REVIEW.
3. Add them to the day's REVIEW as "Review request" items. Send only what the owner approves (L6 rules).
4. Log each one (date, first name, sent yes or no). Add "Review asked" in the sheet's Notes.
5. If a client replies with a complaint, mark Needs owner and stop.

## Test
Draft requests for the last 3 finished jobs, don't send. Check the voice with the owner and save it in RULES.md.

## Safety
- Same request for every finished client. No incentives, no star requests, no review text, no gating.
- Only clients who did business with the owner. Never message people who didn't.

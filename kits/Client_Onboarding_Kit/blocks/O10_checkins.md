# Block O10: Day-7 and day-30 check-ins

**What it does:** drafts one short check-in on day 7 and one on day 30 after the client's start date (or the kickoff date if there's no start date), with the owner's own questions, so new clients feel looked after and small problems come up early.
**Good for:** catching "I'm a bit lost" before it becomes "I want to cancel".
**Starting trust level:** 2 (Draft).

## Ask the owner
1. What should the day-7 check-in ask? (default: "How is it going so far? Is anything unclear, or is there anything you need from us?")
2. And day 30? (default: "You're a month in. How is it going? Anything we could do better?")
3. Count from the start date or the kickoff? (default: start date if you set one, otherwise the kickoff date)
4. Any clients who skip check-ins? (repeat clients, short one-off jobs)
5. Change the days? (for example day 14 instead of day 7)

## How it runs
1. Run `onboard_tool.py status` and take clients whose Stage is **Day-7 check-in due** or **Day-30 check-in due**. No start date and no kickoff date means no check-in is due.
2. Draft from `templates/emails/4_day7_checkin.md` or `5_day30_checkin.md`: first name, one personal line about their service, the owner's questions, and the sign-off. 3 to 6 lines. Email clients: Gmail draft in the onboarding thread. Paste clients: REVIEW text.
3. Add to the REVIEW. After sending (O8), the tracker gets Day-7 or Day-30 check-in sent = today. After the day-30 check-in the client is **Complete**.
4. **Replies:** a happy reply is logged ("Rosa: all good"). Questions the brief answers get a draft for approval. A complaint, a refund or cancellation request, a scope or price question, or anything that sounds unhappy is **Needs owner** with no draft.

## Test
Show the owner a day-7 draft for the setup's first client, using a pretend start date. Don't send.

## Safety
- Same check-in for every client of a service. No review requests, discounts or offers inside check-ins unless the owner adds that line to the brief, and then the same line for every client (no asking only happy clients).
- No health, fitness, money or legal advice in check-ins; those questions go to the owner.

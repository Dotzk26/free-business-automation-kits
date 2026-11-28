# BONUS: Waitlist gap filler

**What the owner gets:** when a cancellation, reschedule or no-show opens a slot in the next few days, Claude checks the owner's own waitlist (clients who asked to be told if an earlier time opens up) and drafts a short "a slot opened" email to the best matches, for the owner's OK. First to reply gets it, after the owner confirms the booking.
**How it works:** keeps a simple Waitlist tab in the appointment workbook. Watches the appointment sheet for slots that just opened (A1, A5, A8). Matches waitlist clients by service, staff, days and times they said work. Drafts the offer, lists it in the REVIEW, and when someone says yes, asks the owner to book it.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved offers) only when the owner asks. Never Level 4. Booking always needs the owner's OK for that exact booking.

## When to offer it
- After the first full week, or when the owner mentions empty gaps after cancellations, a long wait for appointments, or clients asking "tell me if anything opens up".

## The rules that matter (read before setup)
- **Only clients who asked to be on the waitlist.** The owner adds them, or a client replies "please tell me if something earlier opens". Never add clients from old bookings on Claude's own guess. Never use a bought or found list.
- **Small batches, no blasts:** at most [3] waitlist clients per opened slot, one email each (not one email to many), most suitable first. If nobody answers in [3] hours, the owner may approve the next 3.
- **Honest wording:** "a slot has opened", never fake urgency. If two people say yes, the first reply gets it and the other gets a kind "it's been taken, you're still on the list" draft.
- One offer per client per week by default. "Take me off the list" means off the list at once.
- No fees, no deposits, no payment links. Health settings: neutral labels, minimum data.

## Set it up
Create `my-business/automations/waitlist/` with `RULES.md` (same layout as `templates/appt-RULES.md`, keeping only what applies: waitlist tab location, matching rules, batch size, wait time between batches, how far ahead a slot must be (default at least 3 hours, at most 7 days), send hours, message wording, change log), `log.md`, and add a Waitlist tab to the appointment workbook with these columns: Wait # · Added · First name · Contact · Service label · Staff preference · Days and times that work · Until (date) · Offers sent · Status (Waiting / Offered / Booked / Removed) · Notes. This bonus runs inside the existing reply check and morning run (add a step to TASK-1 and TASK-2 with the owner's OK), so no new scheduled task is needed. Test, then update the scheduled tasks with the owner's approval, as in SETUP Stage 6.

## Ask the owner
1. Who should be on your waitlist right now? (The owner names them, or Claude lists clients who asked in recent emails for the owner to confirm.)
2. How short notice is still useful? (Default: slots at least 3 hours away.)
3. How many people per slot, and how long to wait before the next ones? (Default 3, then 3 hours.)
4. Offer the exact slot only, or the slot plus the booking link?
5. When someone says yes: you book them in your booking tool (default), or Claude adds the Google Calendar event after your OK for that exact booking?

## How it runs
1. When A1, A5 or A8 marks an appointment Cancelled, Late cancel, Rescheduled (old slot) or No-show for a future slot, check the slot is really free in the calendar and inside the time window.
2. Find waitlist matches: Status Waiting, service fits the slot length, staff preference fits, the day and time is in their "works" list, not offered in the last 7 days, not past their "Until" date.
3. Draft one email per match (up to the batch size): "Hi [first name], a [service label] slot has opened on [Day] at [time] with [staff]. Would you like it? Reply YES and I'll confirm it for you. You're still on the list either way. [sign-off] Prefer to come off the waitlist? Reply 'remove me'."
4. Add the drafts to the day's REVIEW as "Waitlist offer" items. Send only what the owner approves (A7 rules).
5. Replies: first YES goes to the REVIEW as "Book [first name] for [slot]?"; after the owner's OK and the booking, draft the confirmation (message template 04) and move them to Booked. Later YES replies get the "it's been taken" draft. "Remove me": Status Removed.
6. Log every offer and outcome. Add a line to the weekly report: slots offered, slots filled from the waitlist (from the sheet only).

## Test
Add 2 fictional waitlist rows marked TEST, mark a test appointment as cancelled, and show the drafted offers. Don't send. Remove the TEST rows after.

## Safety
- Only people who asked to be on the waitlist. Small batches, one email each, no urgency tricks.
- Never book, move or cancel without the owner's OK for that exact change. Never mention fees.

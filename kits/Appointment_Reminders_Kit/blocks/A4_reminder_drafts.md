# Block A4: Reminder drafts (48 hours and 24 hours before)

**What it does:** drafts a reminder for each appointment at two points: **about 48 hours before** (with the prep notes for that service and a request to confirm) and **about 24 hours before** (short: day, time, place, see you soon). Email clients get a Gmail draft; paste clients get the text in the REVIEW.
**Good for:** clients who would come if they remembered, and arrive prepared.
**Starting trust level:** 2 (Draft). Drafts only. Nothing is sent here.

## Ask the owner (mostly done in the business brief)
1. Timing: 48h and 24h, or another pair (72h and same morning)? At most 2 reminders per appointment.
2. Prep notes per service (from the brief): what should the client do or bring?
3. Should the 48h reminder ask the client to confirm? (Default yes.)
4. Policy line: should the 48h reminder mention the notice period for changes? (Default yes, the brief's exact wording, once.)
5. Which bookings already get a reminder from your booking tool? (RULES.md, "Reminder split".)

## How the timing works with a daily morning run
The morning run drafts every reminder that falls due before the next morning run, so the owner can approve them in one go:
- **48h reminder:** drafted on the morning 2 days before the appointment day (for a Thursday appointment, Tuesday morning).
- **24h reminder:** drafted on the morning of the day before (Wednesday morning). For appointments before [early cut-off in RULES.md, default 10 AM], it may go the afternoon before; the reply check handles that send.
- If a draft would only be ready after the appointment's 24h point because the computer was off, it still goes out as long as the appointment is more than [minimum lead, default 3] hours away. Otherwise the appointment goes in the morning summary as "no reminder sent".
- Appointments booked less than 48 hours ahead skip the 48h reminder and get the 24h one with the prep notes.

## How it runs
1. Read `my-business/business-brief.md`, the "Message wording" and "Approved examples" in RULES.md every run.
2. For each appointment in the sheet whose reminder is due, check: Status is Booked, Confirmed or Rescheduled; Reminder route is "Claude" or "paste" (skip "tool"); client is not on "No reminders"; the reminder hasn't been drafted already.
3. **48h reminder** (from `message-templates/01_reminder_48h.md`): greeting with first name; day, date and time; service label; place (or "online, link in your invite"); **prep notes** for that service from the brief; "Reply YES to confirm, or reply if you need to change"; the policy line if the brief says so; sign-off; the "no reminders" line. 4 to 7 short lines.
4. **24h reminder** (from `message-templates/02_reminder_24h.md`): if the client already confirmed, a short "See you tomorrow at 2 PM" with place and one key prep line. If not confirmed by the deadline, A5 drafts a reschedule offer instead of this reminder.
5. **Health settings:** neutral service label, generic prep notes only, no practitioner notes, nothing from the event description.
6. **Children:** address the parent or guardian contact (safety_rules.md).
7. **Create the draft:** email clients, a Gmail draft to the client's own address only, with a clear subject ("Reminder: your appointment on Thu 14 Nov at 2 PM"); if Claude already wrote to this client about this appointment, reply in that thread. Paste clients: the text in the REVIEW, "paste and send in [app]".
8. Update the sheet: Next step "owner approves 48h" or "owner approves 24h".

## Test
Draft both reminders for 2 real upcoming appointments with different services. Ask "Is this how you'd remind them? Are the prep notes right?" Save the owner's edits as "Approved examples" in RULES.md.

## Safety
- Real days, times, places and prep notes only. Never invent availability or urgency.
- No fees, no money owed, no health details, no shaming language.
- Never send here. Never attach files that aren't in the brief's "files I can send" list.

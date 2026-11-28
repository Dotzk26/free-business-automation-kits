# Block A5: Confirmations, change requests and reschedule offers

**What it does:** reads client replies to reminders and marks them Confirmed; turns "can we move it?" into a draft with 2 or 3 real free times (or the booking link); and for anyone who hasn't confirmed by the deadline, drafts one friendly reschedule offer instead of a plain 24h reminder ("still good for tomorrow? if not, here are other times"). After the owner approves a new time, it drafts the reschedule confirmation.
**Good for:** finding out early who won't come, so the slot can be reused, without the owner chasing anyone.
**Starting trust level:** 1 (Report) for reading replies and marking confirmations. 2 (Draft) for every message. Changing a calendar event needs the owner's OK for that exact change.

## Ask the owner
1. Confirmation deadline: by when should a client confirm? (Default: noon the day before, or 12 hours before the 24h reminder is due.)
2. When someone hasn't confirmed: draft a reschedule offer (default), or a plain 24h reminder, or tell you only?
3. New times: offer 2 or 3 times from your calendar, your booking link, or both? (Work hours, minimum notice, service length, buffer: from the brief.)
4. When a client picks a new time, who changes the booking: you in your booking tool (default), or Claude in Google Calendar after your OK for that exact change?
5. "Running late" replies: what should the answer say? (The brief's late policy, or "Needs owner".)

## How it runs
1. **Read replies:** in Gmail, replies in reminder threads or from client addresses since the last run; in `paste-inbox.md`, the owner's notes ("Ana confirmed", "Ben wants Thursday"). Booking tool emails about changes come through A1.
2. **Sort each reply:**
   - "Yes", "confirmed", "see you then" (any language): Status **Confirmed**, no draft needed.
   - "Can we move it?", "I can't make it, another day?": Status **Change requested**. Draft a reply with 2 or 3 free times from the calendar for that service (spread over different days, soonest first, never a time already offered to 2 others waiting) and/or the booking link, from `message-templates/03_reschedule_offer.md`.
   - "Cancel", "I can't come" with no new time: Status **Cancelled**, or **Late cancel** if inside the late window. A8 logs late cancels. Draft a short, kind acknowledgement with the booking link if the brief allows; no policy or fee mention unless the owner adds it.
   - "Running late": draft the brief's late wording, or Needs owner.
   - Health details, complaints, fee questions, angry replies, anything unclear: **Needs owner**, no draft, a 2-line summary.
   - "No reminders" / "stop": Notes "No reminders", no more reminders for that client.
3. **Unconfirmed by the deadline:** for clients whose 48h reminder asked for a confirmation and who haven't replied, draft one **reschedule offer** in place of the 24h reminder: "Just checking you're still OK for tomorrow at 2 PM. If that time no longer works, I can do Fri 10 AM or Sat 1 PM instead, or book here: [link]." Status **Reschedule offered**. Only one per appointment. If they still don't reply, the appointment stays as it is; Claude never cancels it.
4. **Client picks a new time:** the REVIEW asks the owner "Move Ben to Thu 4 PM?" Only after the owner's OK for that exact change: if the owner said Claude may edit Google Calendar, update or create that event (title from RULES.md, first name and neutral label only); otherwise the owner changes it in their booking tool and says "done". Then draft the reschedule confirmation from `message-templates/04_reschedule_done.md`. If the time is gone by then, offer new times.
5. Update the sheet after every step.

## Test
Pick one real reminder thread (or a test email the owner sends to themselves as a "client") and run each reply type once. Show the reschedule offer and ask "Would you really take these times?"

## Safety
- Never cancel, move or create a booking or event without the owner's OK for that exact change. Never cancel for not confirming.
- One reschedule offer per appointment. No pressure, no fees, no "you'll lose your slot" unless that exact policy line is in the brief and the owner approves it.
- Only real free times from the calendar, marked "times I can offer", never "booked".

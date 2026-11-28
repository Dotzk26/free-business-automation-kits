# BONUS: Booking reminders and confirmations

**What the owner gets:** when a lead becomes a booking, a short confirmation is drafted right away, and a friendly reminder is drafted the day before, from the Google Calendar event. Fewer clients forget, fewer last-minute "what time was it again?" messages.
**How it works:** reads upcoming events in the owner's booking calendar that belong to leads in the sheet, drafts reminders for the owner's OK, and updates the sheet when a client confirms or asks to move.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved reminders) only when the owner asks. Never Level 4.

## When to offer it
- After the first full week, or when the owner mentions no-shows, late cancellations or clients forgetting.
- Skip it if the owner's booking app already sends reminders (many do); say so honestly so clients don't get two.

## Set it up
Create `my-business/automations/booking-reminders/` with `RULES.md` (same layout as `templates/lead-RULES.md`, keeping only what applies: booking calendar, how events are matched to clients, reminder timing, send hours, what to include, change log), `log.md`, and `TASK.md` (written like `templates/lead-run-task.md`, run once a day in the morning). Test, then schedule with the owner's approval, as in SETUP Stage 6.

## Ask the owner
1. Which calendar holds bookings, and how do I know which client an event is for? (Event title with the first name and the Lead #, or the client's email as a guest, set by L4 when booking.)
2. When should the reminder go? (default: the day before, morning; for early morning jobs, two days before)
3. What should it include? (date, time, address or area of the job or the studio address, what to prepare, the cancellation policy from the brief)
4. If a client asks to move: offer new times (L4) for the owner's OK, or the owner handles it?
5. Does your booking app already send reminders? (If yes, don't set this up for those bookings.)

## How it runs
1. Each morning, read the next 2 days of events in the booking calendar. Match each to a lead in the sheet (Status Booked). Skip events with no matching lead, personal events, and clients on Do not contact.
2. Draft a reminder: first name, the service, day and time, where, one "what to prepare" line, the cancellation line from the brief, and "Reply here if you need to change anything." 3 to 5 lines. Email clients: Gmail draft. Paste clients: REVIEW text.
3. New bookings since the last run with no confirmation sent: draft a confirmation the same way.
4. Add them to the day's REVIEW. Send only what the owner approves (L6 rules).
5. Replies: "confirmed" marks Notes "Confirmed"; "can we move" goes to the REVIEW with new times from L4; "cancel" goes to the owner (Needs owner). Claude never moves or cancels an event without the owner's OK for that exact change.

## Test
Draft reminders for the next 2 real bookings, don't send. Check timing and wording with the owner.

## Safety
- Only clients who booked. No health details in reminders or events (clinics: time and place only).
- Never create, move or cancel calendar events without the owner's OK for that exact change. Never charge or mention fees not in the brief.

# 03 Reschedule offer

Used in two cases:
- **A. Unconfirmed:** the client didn't reply to the 48h reminder by the deadline. Sent once, in place of the 24h reminder.
- **B. Change requested:** the client asked to move.

Times come only from the owner's real calendar (work hours, notice, service length, buffer), marked as times "I can offer", never "booked". Or the booking link.

## A. Unconfirmed: Warm
Hi [first name], just checking you're still OK for tomorrow, [Day], at [time]. No problem if not! I could also do [option 1] or [option 2], or you can pick a time here: [booking link]. Just reply and let me know. [sign-off name]

Prefer no reminders? Reply "no reminders".

## A. Unconfirmed: Plain
Hi [first name], are you still able to come tomorrow, [Day], at [time]? If that no longer works, other times I can offer are [option 1] and [option 2] [, or book here: link]. Please reply either way. [sign-off name]

Prefer no reminders? Reply "no reminders".

## A. Unconfirmed: Clinic-safe
Hi [first name], we haven't heard back about your appointment tomorrow, [Day], at [time]. If you can still come, no need to do anything. If you need another time, we can offer [option 1] or [option 2], or reply and we'll find one. [clinic name]

Prefer no reminders? Reply "no reminders".

## B. Change requested: Warm
Hi [first name], of course! I can do [option 1], [option 2] or [option 3]. Which suits you best? [Or pick any time here: booking link.] [sign-off name]

## B. Change requested: Plain
Hi [first name], no problem. Times I can offer: [option 1], [option 2], [option 3]. Reply with the one you'd like and I'll confirm it. [sign-off name]

## B. Change requested: Clinic-safe
Hi [first name], thanks for letting us know. We can offer [option 1], [option 2] or [option 3] with [practitioner first name]. Please reply with the one that suits you. [clinic name]

## Notes for Claude
- Option format: "Fri 15 Nov at 10 AM". Spread across different days and times of day, soonest first.
- Never say the old slot is cancelled until the owner confirms the change.
- If the brief's policy applies to the change (inside the notice window), add nothing about fees. If the owner wants a policy line, they add it in the REVIEW.
- Case A is sent at most once per appointment. No reply after it: the appointment stays as it is.

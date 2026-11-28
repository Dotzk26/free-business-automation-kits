# Block C3: Seats and waitlist

**What it does:** decides, by the roster's rules, who has a seat and who is waiting: the first people up to the number of seats are **Booked**, the rest are **Waitlist 1, 2, 3...** in sign-up order. When someone cancels (or seats go up), the next person on the waitlist moves to **Offer seat**, and C6 drafts the offer. It also watches each session: Full, Under minimum, Today or running, Finished.
**Good for:** no double-booking, no forgotten waitlist, and a fair first come, first served order.
**Starting trust level:** 1 (Report). It only reads and updates the roster.

## Ask the owner
1. Seats per class, and a minimum to run (optional).
2. How long does a waitlisted person have to say yes to a freed seat? (Default 1 day. On the last day before the class: the owner decides each offer.)
3. When a class is under its minimum a few days before (default 3), what do you usually do? (Run it anyway, move it, or cancel it: Claude only flags it and drafts what you decide.)

## The rules (the roster formulas and `roster_tool.py` use the same ones)
- **Queue position:** each active sign-up's place in its session, counted in row order. Not counted: Cancelled rows, and offers answered "No" or "No answer" (status **Passed**).
- **Booked:** position up to the number of seats, and either they joined with a seat, or they joined the waitlist and answered **Yes** to an offer.
- **Offer seat / Offer sent / Offer expired:** a person who joined the waitlist whose position is now inside the seats (someone ahead cancelled or passed, or seats went up). Offer seat = not offered yet; Offer sent = offered, waiting; Offer expired = no answer within the hold days.
- **Waitlist n:** position beyond the seats; n = position minus seats.
- **Session status:** Cancelled (owner said so) · Missing info (no start date or no seats) · Finished (end date, or start date for a one-day class, is before today) · Today or running (starts today, or a multi-day class in progress) · Full (no seats left) · Under minimum (has a minimum, fewer active sign-ups than the minimum, and starts within the minimum check days) · Open.

## How it runs
1. Read the roster (C2) after C1's new rows and cancellations are in.
2. **New sign-ups:** before C2 adds a row, count the active sign-ups for that session. Free seat: Joined as = Seat. No free seat: Joined as = Waitlist.
3. **Cancellations:** set Cancelled = today's date on that row (and Payment = Refunded only if the owner or their tool says so). The next waitlisted person becomes **Offer seat** by the formula. Hand to C6.
4. **Offer answers** (from C6 and C8): "yes" sets Offer answer = Yes (they're Booked, and C4 drafts their confirmation); "no" sets Offer answer = No (Passed); no answer within the hold days shows **Offer expired**: at the next run, set Offer answer = No answer (Passed) and the next person becomes Offer seat. On the last day before the class, ask the owner before passing anyone.
5. **Watch the sessions:** list Full sessions with a waitlist, Under minimum sessions (top of the REVIEW: "Glaze workshop: 3 of 4 minimum, starts in 3 days. Run, move or cancel?"), and Missing info sessions.
6. **Seats changed by the owner:** going up: offers to the waitlist in order. Going down below the booked number: never remove anyone; REVIEW item for the owner with who would be affected.
7. Hand the lists to C4, C6 and C7.

## Test
On the setup roster, cancel one booked person in a copy (or in the dry run) and show the owner how the first waitlisted person moves to Offer seat, then how "yes", "no" and no answer change it. Undo the test.

## Safety
- Never overbook. Never tell anyone they have a seat unless the roster says Booked.
- One offer per open seat at a time. Never skip someone in the queue unless the owner says so in writing (note why in Notes).
- Cancelling a class or a sign-up never deletes a row.

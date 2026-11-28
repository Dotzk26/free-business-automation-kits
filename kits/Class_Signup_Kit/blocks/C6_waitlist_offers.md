# Block C6: Waitlist seat offers

**What it does:** when a seat opens (a cancellation, a "no" to an earlier offer, an expired offer, or more seats), drafts a seat offer to the next person on the waitlist: "A seat just opened in [class] on [day]. Would you like it? Just reply yes by [time]." Then reads the answer and passes it to C3: yes (Booked, and C4 drafts the confirmation), no, or no answer (the seat goes to the next person).
**Good for:** full classes that stay full, and waitlisted people who feel looked after.
**Starting trust level:** 1 (Report) for reading answers. 2 (Draft) for every offer.

## Ask the owner
1. How long do people have to answer? (Default 1 day; the Start tab's "Seat offer hold".)
2. On the last day before the class: offer it yourself, or should Claude draft it for your OK right away? (Default: Claude drafts it and puts it at the very top of the REVIEW, marked urgent; the hold becomes "by [time] today", the owner's choice.)
3. If a freed seat was paid for: is the new person's payment through your usual tool? (Claude only repeats the owner's payment wording.)

## How it runs
1. **Find open seats:** rows with Next step **Send seat offer** (the formula picks the next person in order), and **Offer expired: next** rows (set Offer answer = No answer at this run; the next person then becomes Send seat offer).
2. **Draft the offer** (`message-templates/05_seat_offer.md`): subject "A seat opened: [class], [day date]", the class, date, time and place, "reply yes by [day and time]" (now plus the hold days, inside the owner's send hours), the payment line in the owner's words, and "no worries if not: I'll offer it to the next person". 40 to 90 words. Gmail draft to that person only.
3. **One offer per open seat.** If 2 seats open, 2 people get offers (the first 2 in the queue). Never the same seat to 2 people.
4. **After the owner sends it** (C8 sets Seat offer sent), read replies in that thread at each sign-up check:
   - **Yes:** Offer answer = Yes. They're Booked. C4 drafts the "you're in" confirmation.
   - **No / can't:** Offer answer = No (Passed). The next person becomes Send seat offer.
   - **No answer by the hold time:** the roster shows Offer expired; at the next run Offer answer = No answer.
   - **"Yes, but can I bring a friend?"** or anything unclear: "Needs owner", no draft.
5. **Late cancellations** (on the last day before the class, or after it starts): don't wait for the next check. Put "Seat open for tomorrow: Lucy is next. Offer it?" at the top of the REVIEW and notify the owner.

## Test
In the dry run or on a copy of the roster: cancel a booked person, draft the offer to Waitlist 1, then show what "yes", "no" and no answer do. Undo the test.

## Safety
- Offers only to people on that session's waitlist, in order. Never "first to reply gets it" emails to the whole waitlist.
- Never say they're booked until they say yes and the roster says Booked.
- An offer never asks for payment details. Payment stays in the owner's tool.

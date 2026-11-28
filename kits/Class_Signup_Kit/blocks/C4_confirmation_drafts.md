# Block C4: Confirmation drafts (and waitlist notes)

**What it does:** for every sign-up whose Next step is **Send confirmation**, writes a short confirmation in the owner's voice: the class, the date and start time (and the end date or schedule for multi-day workshops and courses), the place, what to bring, when to arrive, how payment works in the owner's own words, and how to cancel. For **Send waitlist note**, a friendly "the class is full, you're number 2 on the waitlist" note. Every email becomes a **Gmail draft**; nothing is sent here.
**Good for:** people who arrive at the right place, on time, with the right things.
**Starting trust level:** 2 (Draft). Drafts only.

## Ask the owner (mostly done in the business brief)
1. Attendee email language and tone; greeting and sign-off; name to sign with.
2. Arrival and practical notes per class (parking, entrance, rain plan, pick-up time for children, how online links are shared).
3. Payment wording ("Paid, thank you" only when the tool says so; otherwise the owner's own words).
4. Cancel policy in one line, in the owner's words.

## How it runs
1. Read `my-business/business-brief.md`, the "Email notes" and "Approved examples" in RULES.md, and `message-templates/` every run.
2. **Confirmation** (`message-templates/01_confirmation.md`):
   - **Subject:** "You're booked: [class], [day date]".
   - **Greeting** with their first name (for children: the parent's first name, and the child's first name in the text: "Mila's place is confirmed").
   - **When:** day, date and start time from the Sessions tab; end date or schedule note for multi-day ("Sat 12 and Sun 13 Dec, 10 AM to 3 PM both days"; "6 Thursdays from 7 Jan, 7 PM to 9 PM").
   - **Where:** the location from the Sessions tab, plus the arrival note from the brief. Online: how the link will reach them (the owner's wording; Claude never invents a link).
   - **What to bring** from the Sessions tab.
   - **Payment:** the owner's wording, and "Paid, thank you" only if the Payment column says Paid in my tool.
   - **Cancel line** from the brief ("Can't make it? Just reply and I'll offer your seat to someone on the waitlist.").
   - **Sign-off** and the business details footer.
   Keep it short: 60 to 120 words before the footer.
3. **Waitlist note** (`message-templates/02_waitlist_note.md`): the class is full, their place on the waitlist (from the Seat column), that you'll email if a seat opens and how long they'll have to answer, and (only if the brief allows) the next date with seats. No promise they'll get in.
4. **Waitlist person who said yes to an offer:** the same confirmation, starting "Good news: you're in."
5. **No email:** no draft. "Message yourself" list in the REVIEW with a short suggested text.
6. **Create the draft:** a Gmail draft to that person's (or parent's) own address only, no CC or BCC. Replies to a form notification go to the email in the form, never to the form system.
7. Don't set Confirmation sent or Waitlist note sent here; C8 sets them only when the email is really sent.

## Test
Draft confirmations for 2 real sign-ups (and one waitlist note if any class is full). Ask: "Is this how you'd write it? What would you change?" Save the owner's edits as "Approved examples" in RULES.md.

## Safety
- Real dates, times, places, prices and policies only. Never invent a link, a parking tip, a discount or a deadline.
- Never say "your seat is booked" unless the Seat column says Booked.
- No health, allergy or pick-up details in any email. Never attach files that aren't in the brief's "files I can send" list.

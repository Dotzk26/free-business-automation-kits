# Block C9: After-class thank-you (feedback form and next class)

**What it does:** after each session, asks the owner who came, marks attendance in the roster, then drafts a short thank-you for each person who attended: thanks, the feedback form link (or "just reply"), and an invite to the next class from the brief, with the opt-out line and footer.
**Good for:** feedback that actually comes back, and people who book again.
**Starting trust level:** 1 (Report) for attendance. 2 (Draft) for every thank-you.

## Ask the owner
1. Your feedback form link (or "just reply to this email"). `SIGNUP_FORM_TEMPLATE.md` has a 3-question form.
2. Which class do you invite people to next, after each class? (For example taster to beginners course; Sunday flow to the yin workshop.) Booking link or "reply to book".
3. When should the thank-you go? (Default: the day after the class, at the daily class run. Multi-day workshops and courses: after the last day.)
4. Should people who didn't come get anything? (Default: no email; the owner decides. A "we missed you" note is the owner's call, drafted only when asked.)

## How it runs
1. **Attendance:** at the daily class run, for each session that finished yesterday (Next step **Mark attendance**), ask the owner in the REVIEW: "Hand-building evening (Thu): 4 booked: Hannah, Dev, Grace, Tom. Who came? Reply 'all came', 'all except Grace' or tick the names." The owner can also mark Attended (Yes / No) on the phone in the roster, or say it any time ("all came except Mia").
2. Set Attended = Yes or No on each Booked row. Unmarked rows stay "Mark attendance" (the REVIEW asks again once, then leaves them for the owner).
3. **Thank-you** (Next step **Send thank-you**, `message-templates/06_after_class_thank_you.md`): subject "Thanks for coming to [class]", 2 or 3 warm lines in the owner's voice, the feedback link, one line about the next class with its date (only real sessions from the Sessions tab with seats left, or the booking link from the brief), then the "why you're getting this" line, the opt-out line and the footer. 50 to 110 words before the footer.
   - **Children's classes:** to the parent, about the child ("Thanks for bringing Mila to the robot workshop").
   - **Free classes:** a plain thank-you with the feedback link; the next class line only if they ticked "tell me about new classes" (EMAIL_RULES.md).
   - **The next class is full:** say there's a waitlist, never "only 1 seat left" unless the roster shows exactly that and the owner allows it.
4. **Feedback replies:** when someone replies with feedback, log a one-line summary in `my-business/roster/feedback.md` (first name, session, the gist), and put it in the REVIEW. Complaints, refunds, injuries or anything about a child's welfare: "Needs owner", no draft. Nice words are never turned into public reviews or testimonials without the person's clear permission, which the owner asks for themselves.
5. Gmail drafts to each person (or parent) only, one email each.

## Test
Pick a class that finished recently (or a sample row). Mark attendance with the owner, then draft one thank-you. Ask: "Does this sound like you? Is the next class right?"

## Safety
- One thank-you per person per session, only to people marked Attended = Yes, never to no-shows unless the owner asks.
- Opt-out line in every thank-you. Opt-out = Yes means no thank-you.
- No health or progress claims ("you'll be flexible in no time"), no invented discounts.

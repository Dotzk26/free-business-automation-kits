# SIGN-UP FORM TEMPLATE (Google Forms)

The owner builds this form in **their own** Google account at forms.google.com. Claude guides them one question at a time; the owner types and clicks. About 10 minutes. Claude never signs in, edits the form or changes its sharing.

Pick one version:
- **Version A: adults** (the person signs up for themselves).
- **Version B: under 18** (a parent or guardian signs up a child). Use it for any class with people under 18. If a class mixes adults and teens, use Version B for the teens.

Replace every [bracket] with the owner's own words from the business brief. Keep it short: every extra question means fewer sign-ups.

---

## Version A: adults

**Form title:** Sign up: [business name] classes
**Description:**
> Pick a class below and we'll email you a confirmation with the time, the place and what to bring. If the class is full, you'll go on the waitlist and we'll email you if a seat opens. [Payment line in the owner's words, for example "You'll pay at the door" or "Payment is through our booking page: [link]".]
> We only use your details for this booking[, and for news about future classes if you tick the box below]. Questions? Email [contact email].

**Questions:**
1. **Which class?** (Multiple choice, required)
   Options, one per session, using the Session ID from the roster:
   - POT-01 · Wheel throwing taster · Sat 5 Dec, 10 AM
   - POT-02 · Weekend glaze workshop · Sat 12 and Sun 13 Dec
   - [add one option per upcoming session]
   (Fictional examples. When the owner adds a session to the roster, they add an option here too.)
2. **First name** (Short answer, required)
3. **Last name or initial** (Short answer, required)
4. **Email** (Short answer, required, with response validation: "Text", "Email address")
5. **How many places?** (Dropdown: 1, 2, 3, 4; optional; leave it out if every booking is for one person)
6. **Names of the other people coming** (Short answer, optional; shown only if more than 1 place, or just optional)
7. **Anything we should know before the class?** (Paragraph, optional)
   Helper text: "For example access needs. [Business name] reads this personally."
   (Claude never copies this answer into the roster or emails. It marks "see form" and the owner reads it.)
8. **Tell me about new classes** (Checkbox, optional): "Yes, email me when new classes are announced. I can say stop anytime."
9. [Optional, only if the owner has one] **I've read the class policy** (Checkbox, required): "I've read the [cancellation / safety] policy: [link]". The owner writes and links their own policy; Claude doesn't write legal wording.

---

## Version B: under 18 (a parent or guardian fills it in)

**Form title:** Sign up a child: [business name] classes
**Description:**
> A parent or guardian, please fill this in. We email the confirmation, reminders and any changes to you, not to your child. [Payment line in the owner's words.]
> We only use these details for this booking[, and for news about future classes if you tick the box below]. Questions? Email [contact email].

**Questions:**
1. **Which class?** (Multiple choice, required), one option per session, for example:
   - KID-01 · Scratch games, ages 8 to 11 · 4 Saturdays from 5 Dec
   - KID-02 · Winter break coding camp, ages 10 to 13 · Mon 28 to Wed 30 Dec
   (Fictional examples.)
2. **Child's first name** (Short answer, required)
3. **Child's last name or initial** (Short answer, required)
4. **Is your child in the age range for this class?** (Multiple choice, required: Yes / No, please contact me)
   (Ask for the age range, not the birth date. Claude never stores a birth date.)
5. **Your first name (parent or guardian)** (Short answer, required)
6. **Your email** (Short answer, required, email validation). All emails go here.
7. **Your phone, for the day of the class** (Short answer, optional). Claude does not copy this into the roster; it stays in the form for the owner.
8. **Allergies, medical or support needs we should know about** (Paragraph, optional)
   Helper text: "Only [business name] reads this."
   (Claude never copies, summarises or emails this. The roster note says "see form" and the owner reads it.)
9. **Who will pick your child up?** (Short answer, optional, only if the owner needs it). Stays in the form for the owner.
10. **Tell me about new classes** (Checkbox, optional): "Yes, email me about future classes for my child. I can say stop anytime."
11. [Owner's own consent or policy question, in their own words, if their country or venue needs one. Claude doesn't write it.]

---

## Settings the owner turns on (Claude shows where; the owner clicks)
- **Responses tab, the 3-dot menu: "Get email notifications for new responses".** This is how sign-ups reach Claude through Gmail.
- **Settings, Responses: "Collect email addresses"** can stay off (question 4 or 6 already asks). If the owner's Google Workspace offers "Verified" email collection, it's fine to use it instead.
- **Settings, Responses: "Limit to 1 response"** stays OFF (it would make people sign in with Google).
- **Optional: "Link to Sheets"** to keep a responses sheet. Claude reads it only if a tool in this session can read Google Sheets; otherwise the notification emails are enough.
- **Presentation: confirmation message:** "Thanks! We'll email you a confirmation soon (or a waitlist note if the class is full)." Don't promise a seat here: the roster decides.

## After the form is built
1. The owner sends one test response, marked "TEST" in the name. Claude finds the notification email, checks it can read every field, and never logs the test.
2. Claude saves the form's notification sender and subject in RULES.md ("Sources").
3. The owner shares the form link wherever they like (website, bio link, posters). That's their choice; Claude never posts it.

## Feedback form (optional, for the thank-you email)
A 3-question Google Form the owner can build in 3 minutes, linked in the thank-you:
1. How was the class? (Linear scale 1 to 5)
2. What did you enjoy, and what could be better? (Paragraph)
3. Which class would you like next? (Checkboxes: the owner's class list, plus "Other")
Or skip it: the thank-you can simply say "Just reply to this email and tell me how it went."

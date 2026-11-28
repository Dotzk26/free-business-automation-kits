# SIGN-UP SOURCES: where sign-ups come from, and the safe route for each

Claude reads this in setup Stage 2 and whenever the owner adds a source. Every source ends in the same place: one row on the Signups tab, in sign-up order, and (if there's an email) one draft for the owner's OK.

## Summary
| Source | Route | What Claude reads |
|---|---|---|
| **The kit's Google Form** (`SIGNUP_FORM_TEMPLATE.md`) or the owner's own form | **Automatic.** The form emails a notification for each response to the owner's Gmail (the owner turns this on in the form's settings). Or, if a tool in this session can read the linked responses sheet, Claude reads new rows there | Name, email, class and date chosen, under 18 (and parent name), "tell me about new classes" answer, the time of the response |
| **Booking or ticket tool emails** (class booking apps, event ticket sites, a website booking plugin) | **Automatic logging** from the confirmation or "new booking" email in Gmail | Name, email if shown, class, date, number of tickets, paid or not as the email says |
| **Payment tool receipts** (if people pay first and that's the sign-up) | **Automatic logging** from the receipt email, only if the owner says receipts mean sign-ups | Name, email, what they paid for. Never amounts or card details in the roster |
| **An exported list** (from a booking tool or the owner's own spreadsheet) | The owner drops the file into `my-business/signups/`. Claude backs it up to `originals/` and reads the copy | The same fields; asks about unclear columns |
| **A pasted or typed list** | The owner pastes names to Claude ("Saturday taster: Ana ana@..., Ben ben@...") | First name, email, class |
| **Messenger, Instagram, WhatsApp, SMS, phone calls, walk-ins** | **Paste route** (below) | What the owner pastes or types |

## The Google Form route (recommended if the owner has no booking tool)
1. The owner builds the form from `SIGNUP_FORM_TEMPLATE.md` in their own Google account (about 10 minutes, Claude guides each step; the owner clicks).
2. In the form's Responses settings the owner turns on **email notifications for new responses**, so each sign-up lands in Gmail. Optional: link the form to a responses sheet.
3. The form's class question lists the upcoming sessions by Session ID and name ("POT-01 Wheel throwing taster, Sat 5 Dec, 10 AM"). When the owner adds dates, they add them to the form too (Claude reminds them).
4. Claude never edits the form, its questions or its sharing. If a session is full, the form can stay open: extra sign-ups go to the waitlist automatically. The owner can close a date in the form if they prefer.

## Booking and ticket tool emails
- In setup, find 2 real confirmation emails together. Note in RULES.md: the sender address, the subject pattern, and where the name, email, class, date and ticket count appear.
- **Several tickets in one booking** ("2 tickets, Saturday taster"): one row per person if the names are given; otherwise one row per ticket with the buyer's name and "+1" in Notes, and the REVIEW asks the owner for the other names.
- If the tool's email hides the customer's email ("reply in the app"), log the sign-up with no email: Next step "No email: owner", and the owner sends details through the tool.
- **The tool may also send its own confirmations and reminders.** Ask: "Does your booking tool already email people a confirmation or reminders?" If yes, switch off Claude's matching emails for that source in RULES.md so nobody gets two. Claude still keeps the roster, the waitlist, the thank-you and the summary.
- Cancellations: the tool's "booking cancelled" email marks the row Cancelled. Refunds stay in the tool.
- Claude never logs into the tool, on a schedule or otherwise. If the owner wants a full list, they export it.

## The paste route (Messenger, Instagram, WhatsApp, SMS, calls, walk-ins)
Meta's Terms of Service say you may not access or collect data from Meta Products using automated means without Meta's prior permission, even on your own account. So this kit **does not** have Claude read or reply in Messenger, Instagram, WhatsApp or Meta Business Suite through the browser, on a schedule or otherwise.
1. The owner pastes or types the sign-up to Claude (on the computer or from the Claude phone app): "new sign-up from Instagram: Grace wants the hand-building evening, grace@...". Calls and walk-ins: one line is enough.
2. Claude logs it (first name, email if given, session, source "Instagram (pasted)"), works out Seat or Waitlist, and drafts the confirmation: in Gmail if there's an email, or in the chat for the owner to paste into the app if there isn't.
3. The owner sends it, then says "sent" (or the REVIEW number) so the roster shows Confirmation sent.
4. Cancellations by message or call: the owner says "Ben cancelled Saturday". Claude marks the row Cancelled and, if a seat opened, drafts the seat offer to the next person.
5. Some apps only let a business reply within a set window after the person's last message. If a reminder would fall outside it, mark "outside the app's reply window: owner decides".

## What counts as a sign-up
- A form response, a booking or ticket confirmation, a receipt (only if the owner said receipts are sign-ups), or the owner's own words.
- **Not** a sign-up: "do you have space?", "how much is it?" (questions: the owner answers, or the Lead Follow-Up Kit), newsletters, suppliers, spam, the owner's own test entries.
- **Duplicates:** the same email for the same session twice: keep the first, note the second ("duplicate form entry"), no second email.
- **The same person in 2 sessions:** 2 rows (one per session). That's fine.

## Never
- Scrape, export or "find" contacts from any site, group, directory or social network.
- Email anyone who didn't sign up (no "people who liked our page", no other students' friends).
- Put more than one attendee in one email, or show one attendee's details to another.
- Use an email address for anything other than that person's own sign-up and the classes they attended.

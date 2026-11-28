# SOURCES: where appointments come from, and how each client is reached

Claude reads this in setup Stage 2 and whenever the owner adds a calendar, staff member or booking tool. Every source ends in the same place: one row per appointment in the sheet, reminder drafts at the right time, the owner's approval. Only clients with a real appointment.

## Part 1: where appointments come from

| Source | Route | Notes |
|---|---|---|
| Google Calendar (one or more calendars) | **Automatic.** The Calendar connector lists events at each run | Best source. Works well when each event has the client's first name and their email as a guest or in the description |
| A booking tool that syncs into Google Calendar | **Automatic** through the calendar | Check the synced events include the client's email; if not, use the tool's confirmation emails too |
| A booking tool that emails the owner each booking, change and cancellation | **Automatic** from Gmail | Claude reads booking, reschedule and cancellation emails from the tool's sender and keeps the sheet in step. Claude never logs into the tool on a schedule |
| A booking tool export (CSV or Excel) | **Semi-automatic.** The owner exports bookings into `my-business/exports/` (or a Drive folder) each day or week | Claude reads the newest file only, maps its columns once in setup, and never edits the export |
| Paper diary, phone bookings, walk-ins | **Paste route** | The owner adds them to Google Calendar, or tells Claude in one line: "booked: Tom, beard trim, Thu 5 PM, tom@example.com" |
| Bookings made in Messenger, Instagram or WhatsApp | **Paste route** | Same as above. Claude never reads those apps |

**One appointment, one row.** If the same booking shows up in the calendar and in a confirmation email, match them (same client, same day and time) and keep one row. When sources disagree (the email says cancelled, the calendar still shows it), mark the row "Check" in the REVIEW and ask the owner. Never guess.

## Part 2: how each client is reached

| Client contact | Who sends the reminder | Notes |
|---|---|---|
| Client has an email address | **Gmail draft**: the owner taps Send (Level 2) or Claude sends after OK (Level 3) | The default route |
| The booking tool already sends email reminders | **The tool**, unless the owner turned them off | Claude skips its own reminder for those bookings so clients don't get two (RULES.md, "Reminder split") |
| The booking tool sends SMS or text reminders | **The tool only** | Claude never sends texts. If the owner wants texts, they come from the booking tool, if it offers them |
| Client only uses Messenger, Instagram or WhatsApp | **Paste route**: Claude drafts, the owner sends in the app | See below |
| No contact on file | Nobody | Listed in the morning summary as "no contact: you may want to call". Claude never looks up contacts |

## Why Messenger, Instagram and WhatsApp use the paste route
Meta's Terms of Service say you may not access or collect data from Meta Products using automated means without Meta's prior permission, even while logged in to your own account, and Instagram's Terms of Use say the same about collecting information in an automated way. WhatsApp's terms also limit automated or bulk messaging outside its official business tools. So this kit **never** has Claude read or send in Messenger, Instagram, WhatsApp or Meta Business Suite through the browser, on a schedule or otherwise. Your accounts are worth more than a shortcut.

If Meta offers an official connector for its inboxes in the future (if available on your account, through Meta's own tools), the owner can ask Claude to review whether it fits. Until then: the paste route.

## The paste route (Messenger, Instagram, WhatsApp, texts from the owner's own phone)
1. In the REVIEW, the reminder for a paste client is marked "paste and send in [app]". The text is ready to copy.
2. The owner copies it and sends it in the app from their phone. Then says "sent 4" (the REVIEW number) so the sheet shows the reminder as sent.
3. When the client answers in the app ("yes, see you!", "can we move it?"), the owner pastes or summarises it: "Ana confirmed", "Ben wants Thursday instead". Claude updates the sheet and drafts the next step.
4. Some apps only let a business reply within a set window after the client's last message. If a reminder would fall outside that window, mark it "outside the app's reply window: owner decides" and don't push it.

## Gmail details
- **What counts as a reply about an appointment:** an email from a client in the reminder thread, or from the client's address mentioning the appointment. "Yes", "confirmed", "see you then" mean Confirmed. "Can we move", "running late", "can't make it", "cancel" go to A5. Anything unclear goes to the REVIEW as "Check".
- **Booking tool emails:** the sender address and subject patterns for bookings, changes and cancellations are saved in RULES.md in setup.
- **Never** send to anyone except the client who holds the appointment (or the contact the owner set for that client, such as a parent for a young student). Never add CC or BCC the owner didn't ask for.

## Booking links
If the owner uses a booking page, reschedule offers can include the link instead of (or as well as) 2 or 3 times from Google Calendar. The link and wording are in the brief. Claude doesn't log into the booking tool. When the tool emails a new booking or change, Claude reads it to update the sheet.

## Browser use (Claude in Chrome)
Rarely needed. Only for a booking tool's web page when the owner asks in the moment, signed in themselves, and only to read one booking or download one export the owner points to. Never Meta apps. Never on a schedule, never to send messages, never to change settings or bookings. If a site's terms ban automated access, don't. Close every tab Claude opened.

## Never
- Send SMS or texts, or use any texting service.
- Read or send in Messenger, Instagram, WhatsApp or Meta Business Suite by automation.
- Look up, scrape or "find" a client's contact details anywhere.
- Message anyone who doesn't hold an appointment (no promos, no newsletters, no "we miss you" blasts).
- Send the same message to many clients at once in one email.

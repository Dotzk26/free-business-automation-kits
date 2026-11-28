# CHANNELS: where inquiries come from, and the safe route for each

Claude reads this in setup Stage 2 and whenever the owner adds a channel. Every channel ends in the same place: one row in the lead sheet, one reply draft, the owner's approval. Only people who contacted the business first.

## Summary
| Channel | Route | Who sends the reply |
|---|---|---|
| Email to the business (Gmail or Google Workspace) | **Automatic.** Gmail connector finds it at each lead check | Gmail draft: owner taps Send (Level 2) or Claude sends after OK (Level 3) |
| Email at another provider (Outlook, Yahoo, hosting mailbox) | Owner sets up forwarding of inquiries to Gmail in their provider's own settings, then automatic | Reply from Gmail "as" the business address only if the owner has set that up in Gmail themselves; otherwise owner copies the draft into their own mail app |
| Website contact form | **Automatic** if the form emails a notification to Gmail (most do). Claude reads the name, email and message from the notification | Reply goes to the customer's email from the form, not to the form system |
| Booking or marketplace sites that email inquiries (directory listings, quote sites, booking apps) | **Automatic logging** from the notification email | If the email says "reply in the app" or hides the customer's address: the owner pastes Claude's draft into that site's own inbox. Claude never logs into these sites on a schedule |
| Facebook Messenger, Instagram DMs | **Paste route** (see below) | Owner sends in the Meta app or Meta Business Suite |
| WhatsApp, SMS, Viber, phone calls, voicemail, walk-ins | **Paste route** | Owner sends from their phone |

## Why Messenger and Instagram use the paste route
Meta's Terms of Service (Facebook Terms, section 3.2, item 3, checked Nov 19, 2026) say you may not access or collect data from Meta Products using automated means without Meta's prior permission, **even while logged in to your own account**. Instagram's Terms of Use say the same about collecting information in an automated way without express permission. So this kit **does not** have Claude read or reply in Messenger, Instagram or Meta Business Suite inboxes through the browser, on a schedule or otherwise. Your Page or account is worth more than a shortcut.

If Meta offers an official connector or integration for its inboxes in the future (if available on your account, through Meta's own tools), Claude may use it with you signed in, approving each reply. Until then: the paste route.

## The paste route (Messenger, Instagram, WhatsApp, SMS, calls)
1. The owner copies the customer's message (or a screenshot) and pastes it to Claude in this kit's chat, on the computer or from the Claude phone app: "new lead from Instagram: Sarah asked if we do deep cleans on weekends and how much for a 2 bed".
   Calls and walk-ins: one line is enough: "new lead by phone: Tom, gutter cleaning, 3 bed house, wants a price".
2. Claude logs the lead (first name, channel, what they asked; no phone numbers unless the owner wants them in the sheet), writes the reply draft in the brief's voice with real prices and open times, and shows it in the chat (not in Gmail).
3. The owner copies the draft and sends it in the app. Then says "sent" (or the REVIEW number) so the sheet shows Replied.
4. Follow-ups for paste leads are drafted the same way (day 2 and day 5) and shown in the REVIEW as "paste and send in [app]". Claude can't see whether the person answered in that app, so the owner says "Sarah replied" or "Sarah booked" and the follow-ups stop.
5. Some apps only let a business reply within a set window after the customer's last message. If a follow-up would fall outside that window, mark it "outside the app's reply window: owner decides" and don't push it.

## Email details
- **What counts as an inquiry:** an email from a new person asking about price, availability, a quote, a booking, a service, or a reply to the owner's form. Not: receipts, newsletters, suppliers, spam, job seekers, existing clients' routine messages (unless the owner says to include them), sales pitches to the owner.
- **Search rules** live in RULES.md (for example: in the inbox, newer than the last run, not from the owner's own address, not already in the sheet, and matching form notification senders or inquiry words). Claude refines them with the owner after the first week.
- **Thread replies:** when a lead answers, Claude reads the reply at the next check, updates the sheet, and drafts the next answer (the follow-up clock stops).
- **Never** send from Gmail to anyone who isn't the lead in that thread. Never add CC or BCC the owner didn't ask for.

## Booking links
If the owner uses a booking app with a public booking page, drafts can include that link instead of (or as well as) 2 or 3 times from Google Calendar. The link and wording are in the brief. Claude doesn't log into the booking app. If the booking app emails new bookings to Gmail, Claude reads them to mark leads as Booked.

## Browser use (Claude in Chrome)
Only for sites that are not Meta, Airbnb or LinkedIn, only when the owner asks in the moment, signed in themselves, and only to read one inquiry or paste one approved reply. Never on a schedule, never to collect lists. If a site's terms ban automated access, use the paste route. Close every tab Claude opened.

## Never
- Scrape, export or "find" contacts from any site, directory, map, group or social network.
- Message anyone who didn't contact the business first (no cold outreach, no "people who liked our page").
- Send bulk or identical messages to many people at once.
- Use a phone number or email for anything other than replying to that person's own inquiry.

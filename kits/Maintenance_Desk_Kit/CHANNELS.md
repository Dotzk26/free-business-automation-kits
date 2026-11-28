# CHANNELS: where repair requests come from, and the safe route for each

Claude reads this in setup Stage 2 and whenever the owner adds a channel. Every channel ends in the same place: one row in the maintenance sheet, the emergency check, an acknowledgment draft, a job request draft, and the owner's approval.

## Summary
| Channel | Route | Who sends the reply |
|---|---|---|
| Email to the owner (Gmail or Google Workspace) | **Automatic.** Gmail connector finds it at each desk check | Gmail draft: owner taps Send (Level 2) or Claude sends after OK (Level 3) |
| Email at another provider (Outlook, Yahoo, hosting mailbox) | Owner sets up forwarding of repair emails to Gmail in their provider's own settings, then automatic | From Gmail, or the owner copies the draft into their own mail app |
| The kit's Google Form (repair request form) | **Automatic** with the small "email me each response" script (`templates/request-form-template.md`, Option A), or Claude reads the form's response sheet if a tool in this session can read Google Sheets (Option B) | Reply goes to the email the person typed in the form |
| Airbnb, Booking.com, VRBO and other rental platforms | **Paste route only** (see below). Claude never opens these sites | Owner pastes the reply into the platform's own inbox |
| WhatsApp, Messenger, Viber, texts (SMS) | **Paste route** | Owner sends from their phone |
| Phone calls, voicemail, in person, the owner's own inspection | **Paste route** (one line is enough) | Owner calls or texts back |
| Staff and cleaners reporting problems | Email (automatic), the form (automatic), or paste | As above |
| Property management software, contractor portals | Log only from emails they send to Gmail | Owner replies inside that tool |

## Why rental platforms use the paste route
Airbnb's Terms of Service do not allow bots, crawlers, scrapers or other automated means to access or collect data from the Airbnb platform, and Booking.com and other platforms have similar rules. Meta's terms (Facebook, Messenger, Instagram, WhatsApp) say the same about automated access without permission. So this kit **never** has Claude open, read, log in to or reply in these apps through a browser, on a schedule or otherwise, even with the owner signed in. Your listings and accounts are worth more than a shortcut.

If a platform emails you a notification about a new guest message, Claude does not treat that email as the request. At most, the REVIEW says: "You have a guest message notification from [platform] for [listing]. If it's a repair, paste the message here."

## The paste route
1. The owner copies the message (or takes a screenshot) and pastes it to Claude in this kit's chat, on the computer or from the Claude phone app: "repair from Airbnb, Beach Flat: guest says the shower is only cold".
   Calls, voicemail and the owner's own checks: one line is enough: "repair by phone: Tom, 2B, heater making a loud noise".
2. Claude first runs the emergency check (`EMERGENCIES.md`). If it might be an emergency, the owner is told at once.
3. Claude logs the job (first name, property and unit, channel, issue; no phone numbers unless the owner wants them), drafts the acknowledgment in the brief's voice and, if a contractor is clear, the job request, and shows both in the chat (not in Gmail).
4. The owner copies the acknowledgment and sends it in the app, then says "sent" (or the REVIEW number) so the sheet shows Acknowledged.
5. Claude can't see replies inside those apps, so the owner tells Claude what happened ("guest says it's fixed", "Jay is coming Thursday").
6. Some platforms limit what you can share in messages (for example contact details or links before a booking is confirmed). Drafts for platform guests never include phone numbers, emails or links unless the owner adds them.

## The Google Form
The kit gives the owner the exact form text (`templates/request-form-template.md`): property and unit, name, email, the problem, where it is, since when, how urgent it feels, best times for access, photos, and the emergency line at the top. The owner creates the form in their own Google account (Claude guides each click; Claude doesn't create it unless a tool in this session can, and then only after the owner says yes).

How form requests reach Claude:
- **Option A (recommended): "email me each response".** A small script, pasted by the owner into the form's own script editor, emails every new response (all the answers) to the owner's Gmail with the subject "Repair request (form)". The owner pastes it and clicks Allow themselves. Then form requests are found at each desk check like any email.
- **Option B: read the response sheet.** If a tool in this session can read Google Sheets, Claude reads the form's linked response sheet (read only) at each check. Test it in setup.
- **Option C: paste.** Google Forms' own "email notifications for new responses" only says that a response arrived; the owner opens it and pastes it to Claude.

The form says plainly: "This form is checked during business hours. For emergencies (gas, fire, smoke, flooding, sparks, someone hurt) call [local emergency number] first."

## Email details
- **What counts as a repair request:** a message from a tenant, guest, staff member, cleaner, neighbor or the owner about something broken, leaking, not working, unsafe, dirty beyond normal, pests, locks, appliances, heating or cooling, internet or TV if the owner includes it, or a follow-up on an earlier request. Not: rent payments, booking questions, invoices (but see M8: invoices can fill a cost after the owner confirms), marketing, contractor sales pitches.
- **Replies from contractors** ("I can come Thursday", "parts ordered", "done, invoice attached") are matched to the open job by thread, sender and unit, and update its status (M8).
- **Search rules** live in RULES.md (for example: in the inbox, newer than the last run, from tenants, guests or staff, or subject "Repair request (form)", or words like leak, broken, not working, repair, fix, mould, pest, heater, aircon, lock; plus replies from contractors on the Contacts list). Claude refines them with the owner after the first week.
- **Never** send from Gmail to anyone who isn't the tenant, guest or approved contractor for that job. Never add CC or BCC the owner didn't ask for.

## Browser use (Claude in Chrome)
Not needed for this kit. Never on Airbnb, Booking.com, VRBO, Facebook, Messenger, Instagram or WhatsApp. For any other site, only when the owner asks in the moment, signed in themselves, and only to read one item; never on a schedule. Close every tab Claude opened.

## Never
- Scrape, export or "find" contacts, contractors or reviews from any site, map or directory.
- Message anyone who isn't part of the job (no "nearby contractors", no other tenants, no neighbors unless the owner writes the message).
- Send bulk or identical messages to many people at once. (Building-wide notices, like "water off on Tuesday", are written by the owner; Claude can draft one for the owner to send themselves.)

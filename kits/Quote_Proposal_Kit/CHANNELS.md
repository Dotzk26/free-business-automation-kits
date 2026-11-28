# CHANNELS: where quote requests come from, and the safe route for each

Claude reads this in setup Stage 2 and whenever the owner adds a channel. Every channel ends in the same place: one row in the quote tracker, one quote draft built from the price book, the owner's approval. Only people who asked for a quote.

## Summary
| Channel | Route | Who sends the quote |
|---|---|---|
| Email to the business (Gmail or Google Workspace) | **Automatic.** Gmail connector finds it at each quote check | Gmail draft with the quote: owner taps Send (Level 2) or Claude sends after OK (Level 3) |
| Email at another provider (Outlook, Yahoo, hosting mailbox) | Owner sets up forwarding of requests to Gmail in their provider's own settings, then automatic | From Gmail "as" the business address only if the owner set that up in Gmail themselves; otherwise owner copies the email into their own mail app |
| Website quote or contact form | **Automatic** if the form emails a notification to Gmail (most do). Claude reads the name, email, job details and any answers from the notification | Quote goes to the client's email from the form, not to the form system |
| Quote and marketplace sites that email requests (trade directories, event and wedding directories, freelance platforms) | **Automatic logging** from the notification email | If the site says "reply in the app" or hides the client's address: the owner pastes the quote text or uploads the file in that site. Claude never logs into these sites on a schedule. Some platforms ban taking clients off the platform; follow their rules |
| Facebook Messenger, Instagram DMs | **Paste route** (see below) | Owner sends in the Meta app or Meta Business Suite |
| WhatsApp, SMS, phone calls, voicemail | **Paste route** | Owner sends from their phone |
| Site visits, walk-throughs, discovery calls | **Notes route**: the owner pastes or dictates notes, or drops photos and a transcript into `my-business/quotes/inbox/` | Owner sends (email draft if the client gave an email) |

## Why Messenger and Instagram use the paste route
Meta's Terms of Service (Facebook Terms, section 3.2, item 3, checked Nov 19, 2026) say you may not access or collect data from Meta Products using automated means without Meta's prior permission, **even while logged in to your own account**. Instagram's Terms of Use say the same about collecting information in an automated way without express permission. So this kit **does not** have Claude read or reply in Messenger, Instagram or Meta Business Suite inboxes through the browser, on a schedule or otherwise.

If Meta offers an official connector or integration for its inboxes in the future (if available on your account, through Meta's own tools), Claude may use it with you signed in, approving each message. Until then: the paste route.

## The paste route (Messenger, Instagram, WhatsApp, SMS, calls)
1. The owner copies the client's message (or a screenshot) and pastes it to Claude in this kit's chat, on the computer or from the Claude phone app: "new quote from Instagram: Priya wants a price for wedding photos, 8 hours, 14 June 2027, in Bath".
   Calls: one line is enough: "new quote by phone: Tom, deck repair about 20 m2, wants a price this week".
2. Claude logs the request (first name, channel, job in a few words; no phone numbers unless the owner wants them), runs Q3 and Q4 the same way as an email request, and shows the quote and a short message in the chat (not in Gmail). The quote file is saved in the quote folder.
3. The owner sends the file or message in the app, then says "sent Q-0014" so the tracker shows Sent.
4. The check-in is drafted the same way and shown in the REVIEW as "paste and send in [app]". Claude can't see whether the client answered in that app, so the owner says "Priya accepted" or "Priya said no" and the check-in stops.
5. Some apps only let a business reply within a set window after the client's last message. If the check-in would fall outside that window, mark it "outside the app's reply window: owner decides".

## The notes route (site visits and calls)
- The owner types or dictates notes in any order ("kitchen, 3.6 m run of base units, keep the sink where it is, client wants quartz, ask about the electrics"). Claude turns them into line items in Q3, matches them to the price book, and asks for anything missing **before** drafting.
- Photos: put them in `my-business/quotes/inbox/` (or a locally synced Drive folder). Claude may describe what it sees to help the owner, but never measures from a photo or prices from a guess. Sizes and quantities come from the owner.

## Email details
- **What counts as a quote request:** an email from a person or business asking for a price, quote, estimate, proposal, package details, availability with a price, or a reply to the owner's quote form. Not: receipts, newsletters, suppliers' quotes to the owner, spam, job seekers, sales pitches, existing clients' routine messages (unless the owner says to include them).
- **Search rules** live in RULES.md. Claude refines them with the owner after the first week.
- **Thread replies:** when a client answers a quote ("can you drop the tiling?", "yes let's go", "we went with someone else"), Claude reads it at the next check, updates the tracker, and drafts the next step (a v2 quote, a thank-you, or nothing). The check-in clock stops.
- **Never** send from Gmail to anyone who isn't the client in that thread. Never add CC or BCC the owner didn't ask for.

## Attachments
- If the Gmail tool here can attach files to drafts (if available), Claude attaches the approved quote file to the draft.
- If not, the email draft says "Your quote is attached" and the REVIEW says "**Attach Q-0014.pdf before sending**", with the file path. The owner attaches it in Gmail. Or the quote can go in the email body as text if the owner prefers.
- Claude never shares a Drive file or changes its sharing settings to make a link.

## "Viewed" status
Gmail doesn't tell anyone when an email or attachment was opened. The tracker's **Viewed** column is filled only when it is really known: the client replied, the client said they read it, the owner says so, or a proposal or e-sign tool the owner already uses emails a "viewed" notification to Gmail. Otherwise it stays "not known". Claude never adds tracking pixels or tracking links.

## Browser use (Claude in Chrome)
Rarely needed. Only for sites that are not Meta, Airbnb or LinkedIn, only when the owner asks in the moment, signed in themselves, and only to read one request or paste one approved quote. Never on a schedule, never to collect lists. Close every tab Claude opened.

## Never
- Scrape, export or "find" contacts from any site, directory, map, group or social network.
- Send a proposal to anyone who didn't ask for one.
- Send bulk or identical quotes to many people at once.
- Use a phone number or email for anything other than that person's own request.

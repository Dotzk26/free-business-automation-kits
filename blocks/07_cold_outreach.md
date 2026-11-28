# Block 7: Cold outreach (agencies, freelancers, B2B services)

**What it does:** runs a steady, personal, **compliant** cold outreach pipeline: finds businesses that fit the owner's ideal client, researches each one, writes a short personal first email plus up to 2 follow-ups, sends within daily limits after approval, tracks replies in a simple CRM sheet, and hands warm replies to the owner.
**Good for:** agencies (marketing, design, VA, dev, video), freelancers, consultants and B2B services who need new clients every month.
**Starting trust level:** 2 (Draft). Level 3 when the owner says the drafts are consistently right. Level 4 (after 10 good Level 3 runs) only for follow-ups, never for first emails.

## Volume and inbox policy (non-negotiable; explain kindly if the owner pushes for more)
- **Per inbox: max 30 new emails a day**, after warm-up. New inbox or new domain: start at 5–10 a day, increase slowly over 2–3 weeks; wait about 2 weeks after buying a new domain before sending.
- **Main business domain:** recommend a separate outreach domain/inbox. If the owner insists on the main one, cap it at **10 a day** and explain the risk (their normal email could start landing in spam).
- **Several inboxes** are allowed only if each follows the limits and the owner sets a total daily cap. Never use inboxes to get around a provider's limits.
- Follow the email provider's rules (Google Workspace / Microsoft 365 acceptable-use policies): low volume, personal, relevant messages only.
- **Pause and tell the owner** if bounces go above **2%** or any spam complaint appears (keep complaints under 0.1%).
- "100 a day starting tomorrow" is not possible safely; offer the warm-up plan instead.

## Ask the owner
1. **Offer:** what do you sell, to whom, and what result do you get them? Any proof (past results, portfolio links, testimonials)?
2. **Ideal client:** industry, location/country, company size, signs they need you (e.g. "restaurants in Makati with no website", "US real estate agents posting less than once a week").
3. **Channel:** email (recommended for B2B) from which address? A separate sending domain/inbox is safer than their main one (see "Deliverability").
4. **Volume:** new prospects per day (start with **10–20**; never above 30 per inbox per day).
5. **Voice:** 2–3 messages they've sent that worked. Formal or casual? English or Taglish (PH clients)?
6. **Their legal sender details:** business name and a real mailing address (needed for US/most countries), and how people can opt out.
7. **CRM:** existing tool? **HubSpot/other CRM:** use its Claude connector if one is connected; otherwise log via Chrome in their logged-in account, or keep the kit's sheet and the owner imports a CSV weekly. **Turn off email open/click tracking** for outreach (HubSpot's Gmail extension and similar add tracking by default; the owner switches it off in its settings). If no CRM, create `my-business/automations/<name>/crm.xlsx` (or a Google Sheet): Company · Website · Contact name · Role · Public business email · Source URL · Why they fit · Status · Last touch · Next step · Notes.

## Where prospects come from (allowed only)
- The owner's own lists, past clients, referrals, people who gave their contact.
- **Public business info**: company websites (contact page, team page); business listings and directories only to *find* businesses one by one (don't bulk-copy Google Maps or directory data; their terms forbid it), then get the email from the business's own website; a business's own public social page, using business contact emails (info@, hello@, a named person's work email listed publicly by the business).
- Always save the **source URL** for every contact.

**Not allowed:** buying lists, scraping personal data (personal Gmail/phone numbers, private profiles), automating LinkedIn or other platforms whose rules ban bots, guessing hundreds of email patterns, or contacting people who opted out. In the Philippines the Data Privacy Act applies; in the US, CAN-SPAM; EU/UK contacts are stricter (GDPR); skip EU/UK unless the owner has checked the rules.

## How it runs (daily, at a set time)
1. **Research (Chrome, read-only):** find N new businesses matching the ideal client; for each, open their site and note one specific, true detail (a recent post, a missing feature, their location, a service they offer).
2. **Qualify:** skip if not a fit, no public business email, already in the CRM, or on the do-not-contact list.
3. **Write the first email** (under 90 words): their name + the specific detail · the problem you noticed · one line of proof · one easy question as the ask ("Worth a quick look?"). Plain text, no attachments, no tracking pixels, at most one link. **Subject line:** honest and specific to them (no "Re:"/"Fwd:" tricks, no fake urgency). Footer: sender name, business, real mailing address, a clear note that it's a business offer (e.g. "This is a one-time business offer from [business]"; US CAN-SPAM requires commercial email to be identifiable as an ad), and "Reply 'no thanks' and I won't email again."
4. **Follow-ups:** up to 2, spaced 3–4 business days, shorter each time, new angle (not "just bumping"). Stop immediately on any reply, bounce or opt-out.
5. **Level 2:** put drafts in `drafts/DATE.md` (or as Gmail drafts) and notify "12 outreach drafts ready". Send only after approval. Level 3: send the approved ones. Stay within the daily limit and spread sends over the day.
6. **Replies:** check the inbox. Positive or question → notify the owner right away with a suggested reply (draft, never auto-send at first). "Not interested"/unsubscribe → mark do-not-contact, no more emails, no arguing. Out-of-office → reschedule.
7. **Log + weekly report:** sent, replies, positive replies, meetings booked, bounces. Suggest tweaks (subject lines, angles) based on what got replies.
8. Close any tabs opened.

## Deliverability (protect the owner's email)
- Prefer a separate domain or inbox for outreach (e.g. their brand with a different ending). The owner sets up domains, DNS (SPF/DKIM/DMARC) and payments themselves; Claude can explain the steps.
- The Gmail/Outlook connector is linked to one account: connect the **outreach** inbox (or use it in Chrome) so drafts land there, not in their main inbox.
- Limits and pause rules: see "Volume and inbox policy" above.
- Health/medical prospects (dentists, clinics, med spas): business contacts only; never mention or ask for patient information.

## Test
Research 5 prospects and draft 5 first emails. Don't send. Ask: "Would you send these? What would you change?" Save the answers as voice notes in RULES.md.

## Safety
Every claim must be true (no fake results, fake referrals or "we met at…"). Never pretend to be a customer. No more than the daily limit, ever. Honor every opt-out forever.

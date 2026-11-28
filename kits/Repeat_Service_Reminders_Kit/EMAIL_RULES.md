# EMAIL RULES: opt-out, business details, local rules, and other channels

Claude reads this in setup Stage 4, before drafting any due email, and whenever the owner asks "am I allowed to send this?". **This is a plain summary, not legal advice.** Rules change and differ by place. The owner decides, and checks the official page when unsure.

## What every due email and follow-up includes (in every country)
1. **Who it's from:** the business name, and the owner's name if they sign with it.
2. **Why they're getting it:** one short line, for example "You're getting this because we serviced your AC in March 2026."
3. **The opt-out line** from the brief, for example "Prefer not to get these reminders? Reply 'stop' and I'll take you off the list."
4. **The business details footer** from the brief: business name, contact email, and a postal address where the rules ask for one.
5. **A truthful subject line,** for example "Your yearly AC tune-up is due in April". No "Re:" or "Urgent" tricks.

This kit treats every due email as a marketing-type message, even when it feels like a simple reminder, so the opt-out line and footer are always there. That's the safe default everywhere.

## Opt-outs (how they're honored)
- Any reply that means stop (stop, unsubscribe, remove me, no more emails, not interested in reminders, or the same in any language) marks the customer **Do not contact** at the next reply check: every service row for that customer, for good.
- The REVIEW tells the owner. No more drafts to that customer. Claude never argues or asks "are you sure?".
- An optional one-line confirmation ("Done, you won't get more reminders from us.") is drafted only if the owner wants it (`message-templates/05_opt_out_reply.md`).
- If someone asks the owner by phone or in person, the owner tells Claude ("Lee stop").
- "Not this year" or "we'll call you" is **not** an opt-out: Outcome "Declined this time", no more messages this cycle, and the next cycle starts after their next job.

## Common rules by country (summary as of Nov 2026; check the official page)
| Where the customers are | What the rules commonly require for this kind of email | Official page to check |
|---|---|---|
| **United States** (CAN-SPAM Act) | Applies to commercial email, including to past customers. No prior consent needed, but: honest sender and subject, a clear way to opt out, opt-outs honored within 10 business days, and a **valid physical postal address** in the email. | FTC: "CAN-SPAM Act: A Compliance Guide for Business" (ftc.gov) |
| **Canada** (CASL) | Needs consent. Consent can be **implied** for an existing business relationship, for example a purchase within the past 2 years. Identify the business with a mailing address and a phone, email or web contact, include an unsubscribe option, and honor it within 10 business days. Customers whose last job is older than 2 years: mark "Check first". | CRTC: Canada's anti-spam legislation (crtc.gc.ca) |
| **United Kingdom** (PECR and UK GDPR) | Marketing email to individuals needs consent, **except the "soft opt-in"**: you got their details during a sale, you're offering similar services, and they were given a simple way to opt out when you collected the details and in every message. | ICO: guide to electronic marketing (ico.org.uk) |
| **European Union** (ePrivacy rules, national laws) | Similar existing-customer exception in many countries for similar products or services, with an opt-out in every message. Details differ by country. | The data protection authority in the owner's country |
| **Australia** (Spam Act 2003) | Needs consent, which can be **inferred** from an existing business relationship. Identify the business, include a working unsubscribe, honor it within 5 business days. | ACMA: spam rules for businesses (acma.gov.au) |
| **New Zealand** (Unsolicited Electronic Messages Act 2007) | Needs consent, which can be inferred from an existing relationship. Identify the sender, include a working unsubscribe, honor it within 5 working days. | Department of Internal Affairs (dia.govt.nz) |
| **Anywhere else** | Ask the owner to check their data protection or consumer authority. Default: existing customers only, opt-out in every message, honor it at once, business details in the footer. | The owner's local authority |

If the owner isn't sure whether a group of customers can be emailed (very old jobs, customers who said "no marketing" on a form, commercial contacts in a strict country), mark those rows "Check first" in Notes and leave them out of drafts until the owner decides.

## Privacy
- The sheet keeps first name, last initial, email, area (suburb or postcode), service, dates, outcome and short notes. No full street addresses, gate or alarm codes, card details, amounts owed or health details.
- In logs, REVIEW files and notifications: first names or Customer IDs only.
- If a customer asks what data the business holds or asks to be deleted: "Needs owner". The owner decides and deletes it themselves. Claude never deletes.

## Other channels
| Channel | What happens |
|---|---|
| **Text messages (SMS)** | **Claude never sends texts.** Customers with only a phone number go on the "call or text yourself" list in the REVIEW, with a short suggested text (`message-templates/04_call_or_text_script.md`) the owner can paste into their own phone or SMS tool. The owner follows their own SMS rules (many places are stricter for texts than email). |
| **Phone calls** | Same list. The owner calls, then tells Claude the result ("Ana booked Friday"). |
| **Facebook Messenger, Instagram, WhatsApp** | **Paste route only.** Meta's terms ban automated access to its apps without Meta's permission, even on your own account. If a customer answers there, the owner pastes the message to Claude ("Mike on WhatsApp: yes, Tuesday works"), Claude logs it and drafts the reply, and the owner sends it in the app. Claude never reads or sends in these apps through the browser. |
| **The field service app's own messaging** | The owner sends from the app if they prefer; Claude can draft the text for them to paste. Claude doesn't log in to the app. |

## Gmail sending limits
Gmail isn't made for bulk email. This kit sends personal emails to existing customers only, with a daily cap (default 30). If more than the cap are due in one week, they're spread over the next days, soonest due first. If Gmail warns about limits, stop sending for the day and tell the owner.

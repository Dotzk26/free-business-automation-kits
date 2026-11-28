# EMAIL RULES: booking emails, the opt-out line, local rules, minors and other channels

Claude reads this in setup Stage 4, before drafting the first thank-you, and whenever the owner asks "am I allowed to send this?". **This is a plain summary, not legal advice.** Rules change and differ by place. The owner decides, and checks the official page when unsure.

## Two kinds of email in this kit
| Kind | Emails | What they include |
|---|---|---|
| **Booking emails** (about a class the person signed up for) | Confirmation, waitlist note, 2-day reminder, 1-day reminder, seat offer, class change or cancel | Who it's from, the class, date, time, place, what to bring, how to cancel, the business details footer. No promotion of other classes. |
| **Promotional content** (also mentions classes they haven't booked) | The after-class thank-you with the "next class" invite; the bonus low sign-up alert | Everything above **plus** "why you're getting this" and the **opt-out line**. Sent only to people who attended (thank-you) or said yes to news (bonus). |

This kit treats the thank-you as a promotional email, even though it's mostly a thank-you, so the opt-out line and footer are always there. That's the safe default everywhere. If the owner prefers, the thank-you can leave out the next class invite and stay a plain thank-you.

## What every promotional email includes (in every country)
1. **Who it's from:** the business name, and the owner's name if they sign with it.
2. **Why they're getting it:** one short line, for example "You're getting this because you came to the hand-building evening on 27 November."
3. **The opt-out line** from the brief, for example "Prefer not to hear about future classes? Reply 'stop' and I won't email you about them."
4. **The business details footer** from the brief: business name, contact email, and a postal address where the rules ask for one.
5. **A truthful subject line,** for example "Thanks for coming on Thursday (and what's next)". No "Re:" or "Urgent" tricks.

## Opt-outs (how they're honored)
- Any reply that means stop (stop, unsubscribe, remove me, no more emails, or the same in any language) sets **Opt-out = Yes** on every row for that person (same email) at the next check.
- The REVIEW tells the owner. No more drafts to that person. Claude never argues or asks "are you sure?".
- If they're still booked for an upcoming class: "Needs owner". The owner decides how they get the class details (most people still want the address and time for a class they booked; the owner can ask them or tell them in person).
- An optional one-line confirmation ("Done, you won't get class news from us.") is drafted only if the owner wants it (`message-templates/08_opt_out_reply.md`).
- "Can't make it this time" is **not** an opt-out: it's a cancellation for that session.

## Common rules by country (summary as of Nov 2026; check the official page)
These rules are about promotional (marketing) email. Booking emails about a class someone signed up for are normal service emails in most places, but they still must be honest and come from the business.
| Where the attendees are | What the rules commonly require for promotional email | Official page to check |
|---|---|---|
| **United States** (CAN-SPAM Act) | Applies to commercial email, including to past customers. No prior consent needed, but: honest sender and subject, a clear way to opt out, opt-outs honored within 10 business days, and a **valid physical postal address** in the email. | FTC: "CAN-SPAM Act: A Compliance Guide for Business" (ftc.gov) |
| **Canada** (CASL) | Needs consent. Consent can be **implied** for an existing business relationship, for example a purchase within the past 2 years. Identify the business with a mailing address and a phone, email or web contact, include an unsubscribe option, and honor it within 10 business days. | CRTC: Canada's anti-spam legislation (crtc.gc.ca) |
| **United Kingdom** (PECR and UK GDPR) | Marketing email to individuals needs consent, **except the "soft opt-in"**: you got their details during a sale (a booking counts when they're buying a class), you're offering similar services, and they were given a simple way to opt out when you collected the details and in every message. The form's "tell me about new classes" box and the opt-out line cover this. | ICO: guide to electronic marketing (ico.org.uk) |
| **European Union** (ePrivacy rules, national laws) | Similar existing-customer exception in many countries for similar products or services, with an opt-out in every message. Details differ by country. | The data protection authority in the owner's country |
| **Australia** (Spam Act 2003) | Needs consent, which can be **inferred** from an existing business relationship. Identify the business, include a working unsubscribe, honor it within 5 business days. | ACMA: spam rules for businesses (acma.gov.au) |
| **New Zealand** (Unsolicited Electronic Messages Act 2007) | Needs consent, which can be inferred from an existing relationship. Identify the sender, include a working unsubscribe, honor it within 5 working days. | Department of Internal Affairs (dia.govt.nz) |
| **Anywhere else** | Ask the owner to check their data protection or consumer authority. Default: only people who signed up, opt-out in every promotional message, honor it at once, business details in the footer. | The owner's local authority |

**Free classes:** if nobody paid, some "existing customer" exceptions may not apply. Default for free classes: the thank-you is a plain thank-you with the feedback link, and the next class invite goes only to people who ticked "tell me about new classes". The owner can change this after checking their rules.

## Minors
- Every email about a child goes to the parent or guardian's email from the form. Never to the child.
- Drafts use the child's first name ("Mila's place is confirmed") and the parent's first name in the greeting ("Hi Rosa,").
- No health, allergy, support or pick-up details in any email. If the parent wrote them in the form: the owner reads them; the REVIEW says "see form".
- The thank-you after a kids' class goes to the parent, and its next class invite follows the same opt-out rules.
- Some countries have extra rules for children's data (for example, consent age rules under data protection laws). The owner checks theirs; this kit keeps the minimum data needed in any case.

## Payments
- Emails never ask for card or bank details and never include a payment link the owner didn't put in the brief.
- "Paid, thank you" appears only when the owner's tool (its confirmation email) or the owner says so. Otherwise the confirmation uses the owner's own payment wording from the brief ("Payment at the door, card or cash", "Please pay through the booking page").
- Refunds and credits: the owner decides and does them in their own tool. Claude can draft "Your refund is on its way" only after the owner says it's done.

## Privacy
- The roster keeps first name, last initial, email, Under 18, parent first name, session, source, payment note, dates, attendance and short notes. No home addresses, phone numbers, card details, amounts owed, health details or ID numbers.
- In logs, REVIEW files and notifications: first names or Sign-up numbers only.
- One person per email. No CC, no visible group lists.
- If someone asks what data the business holds or asks to be deleted: "Needs owner". The owner decides and deletes it themselves. Claude never deletes.

## Other channels
| Channel | What happens |
|---|---|
| **Text messages (SMS)** | **Claude never sends texts.** People with only a phone number go on the "message yourself" list in the REVIEW, with a short suggested text the owner can paste into their own phone. |
| **Phone calls** | Same list. The owner calls, then tells Claude the result ("Rhys knows the time"). |
| **Facebook Messenger, Instagram, WhatsApp** | **Paste route only** (`SIGNUP_SOURCES.md`). Claude never reads or sends in these apps through the browser. |
| **The booking tool's own messages** | The owner sends from the tool if replies must go there; Claude drafts the text to paste. |

## Gmail sending limits
Gmail isn't made for bulk email. This kit sends personal emails to people who signed up, one at a time, with a daily cap (default 40). If more are due in one day, booking emails for the soonest classes go first; thank-yous can wait a day. If Gmail warns about limits, stop sending for the day and tell the owner.

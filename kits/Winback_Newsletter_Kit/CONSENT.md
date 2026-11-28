# CONSENT: who may be emailed, unsubscribes, and the basics to check

**This is not legal advice.** Email and privacy rules differ by country, and sometimes by state. The notes below are short reminders of well-known basics so the owner knows what to look up. The owner is responsible for following the rules where they and their customers are. When in doubt, Claude uses the stricter choice: only people with a recorded yes, and unsubscribes honored at once.

## The kit's own rules (stricter than many laws, always on)
1. **Who may be emailed:** people who opted in to the owner's emails, or existing customers where the owner's local rules allow emailing them and they haven't opted out. The owner decides which applies and Claude records it, with the date, in `my-business/RULES.md`.
2. **Never emailed:** bought, rented, swapped or scraped lists; contacts found online; marketplace buyers the marketplace forbids using for marketing (SOURCES.md); people who only gave their details for something else (a delivery, a one-off quote) where local rules need consent; anyone on the do-not-email list.
3. **Every email has an unsubscribe:** the newsletter app's unsubscribe link (Route A), or a "reply unsubscribe" line (Route B). Plus the business name and postal address.
4. **Opt-outs are honored immediately:** the moment Claude sees or hears that someone unsubscribed, asked to stop, complained, or bounced, they go on `my-business/customers/do-not-email.csv`. Many laws give a few days; this kit doesn't wait. The do-not-email list is checked before every segment file, every draft and every Gmail send.
5. **Honest emails:** a real sender name, a subject line that matches the email, real offers only, no fake urgency, no hidden text.
6. **Keep records:** where each person's consent came from (the export's consent column, a sign-up form, the owner's records), kept in the working file's "Consent source" column.
7. **Minimum data:** only the columns in `templates/customer-columns.md`. No phone numbers, birthdays, addresses or sensitive notes.

## Basics to check by place (reminders, not legal advice)
- **United States, CAN-SPAM Act:** commercial emails need accurate sender details and honest subject lines, a valid physical postal address, a clear way to opt out, and opt-outs honored within 10 business days. It doesn't require opt-in before emailing, but this kit still only emails customers and opted-in people. Some states have extra privacy laws. Source to read: the US FTC's "CAN-SPAM Act: A Compliance Guide for Business".
- **European Union and United Kingdom (GDPR plus the ePrivacy rules; in the UK, UK GDPR and PECR):** marketing emails to individuals generally need consent. Many places allow a "soft opt-in" for existing customers: their details were collected during a sale, the emails are about similar products or services, and they were given a simple way to opt out when their details were collected and in every email. Rules vary between countries. Keep records of consent; people can ask what data you hold and ask you to delete it. Sources to read: your national data protection authority (in the UK, the ICO's guidance on electronic mail marketing).
- **Philippines, Data Privacy Act of 2012 (Republic Act 10173):** processing personal data needs a lawful basis, such as the person's consent, and must be fair, for a stated purpose, and proportional. People have rights, including to be informed, to object and to have data erased. Source to read: the National Privacy Commission (privacy.gov.ph).
- **Canada (CASL):** generally needs express or implied consent (implied consent can come from a recent purchase, for a limited time), identification of the sender, and an unsubscribe that works. Source: the CRTC's CASL guidance.
- **Australia (Spam Act 2003):** needs consent (express or inferred), clear sender identification, and a working unsubscribe. Source: the ACMA's guidance on spam rules.
- **Anywhere else:** ask the owner to check their local email marketing and data privacy rules. Until they do, use only people with a recorded yes.

Claude shows the owner the part that applies to their country in setup Stage 2, says "please check your local rules, this is not legal advice", and records the owner's decision.

## When someone opts out (any route, any language)
Signs of an opt-out: "unsubscribe", "stop", "remove me", "don't email me", "no more emails", an unsubscribe in the newsletter app, a spam complaint, or the owner saying so.
1. Add them to `do-not-email.csv` at once (email, date, how they opted out). Never remove anyone from this list unless the owner says that person opted back in themselves, and note how.
2. Mark them "Do not email" in the working file.
3. Take them out of any draft, segment file or Gmail batch still waiting.
4. **Gmail route:** the owner can send a short confirmation if they want ("Done, you're off the list. Sorry for the bother.") using email-templates/FOOTERS_and_unsubscribe.md. No more marketing after that.
5. **Email app route:** the app handles its own unsubscribes. Each month the owner exports the app's unsubscribes and bounces so Claude adds them to the do-not-email list (W2), because the app doesn't tell Claude by itself.
6. Log it (email partly hidden, for example `t***@example.com`, plus date).

## Data requests
If a customer asks what data the business holds, or asks to be deleted, Claude tells the owner in the REVIEW as "Needs you" and adds them to do-not-email. The owner decides what to delete; Claude never deletes customer records itself.

## Old lists
If the list hasn't been emailed in a long time (for example more than a year), many people will have changed address or forgotten the business. Claude suggests starting with the "still want to hear from us?" email (email-templates/STILL_INTERESTED_email.md) to opted-in people first, and only keeping those who stay subscribed or reply. That protects the owner's sender reputation.

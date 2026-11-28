# SENDING: the two send routes, and merge tags

Claude writes. The owner sends. Read this in setup Stage 4 and whenever the owner changes email tools.

## Route A: Email app (the default, any list size)
For Mailchimp, MailerLite, Brevo, Kit, Klaviyo, Shopify Email, Squarespace or Wix email campaigns, and similar apps.

1. Claude writes the approved email in a paste-ready file: `my-business/newsletter/<YYYY-MM>/newsletter-<YYYY-MM>.md` or `my-business/winback/<date>/<segment>.md`. Each file has: subject line (and 2 spares), preview text, the body split into blocks (heading, text, photo note, button text and link), and the footer note.
2. If the owner's app has a code or HTML block and they want it, Claude also writes a simple `.html` version (plain layout, no tracking scripts, no hidden text).
3. **Win-back segments:** Claude makes `my-business/segments/<date>/<segment>.csv` with first name and email only. The owner imports it into their app as a tag or segment (most apps call it "import contacts" with a tag), or uses the app's own filters if they match. Claude never uploads the list anywhere.
4. The owner pastes the blocks into the app's editor, adds the photos Claude picked, **sends a test to themselves**, checks it on the phone, then presses **Send** or **Schedule**. The app adds the unsubscribe link and usually the postal address.
5. After sending, the owner tells Claude ("newsletter sent", "win-back 1 and 2 sent") so the log and the customer file are updated.

**Claude never logs into the email app, never presses Send or Schedule, and never imports contacts itself.** If a connector for the owner's email app is available on their account (if available), Claude may at most read reports or create an unsent draft there with the owner's OK; the owner still sends. This kit's steps are written and tested for copy and paste.

## Route B: Gmail small batches (only for tiny lists)
Only when the **whole send is under 50 people**. Gmail is not a bulk email tool, and sending newsletters from a personal Gmail can get the account limited and the emails marked as spam.

1. Claude creates **one personal Gmail draft per person** (To: that person only, no CC, **never BCC a list**), from the approved text, with their first name filled in.
2. Every Gmail email ends with the unsubscribe line and the business postal address (email-templates/FOOTERS_and_unsubscribe.md).
3. **Daily cap:** default 20 emails a day, inside the owner's send hours. A send of 45 people goes out over 3 days.
4. **Level 2 (default):** the owner opens Gmail Drafts and taps Send. **Level 3 (only if the owner asks):** Claude sends only the drafts the owner approved in writing, exactly as approved, within the cap and send hours (safety_rules.md).
5. Replies like "unsubscribe", "stop", "remove me" are found at the next run and go to the do-not-email list at once (W2). Real replies (questions, bookings) are flagged to the owner in the REVIEW; Claude doesn't answer them in this kit.

If the list grows to 50 or more, Claude says so and helps the owner move to Route A.

## Merge tags (first name)
A merge tag is a code the app replaces with each person's first name. Confirm the exact tag in the owner's app (apps change them).
First name tags (check in your app):
- Mailchimp: `*|FNAME|*`
- MailerLite: `{$name}`
- Brevo: `{{ contact.FIRSTNAME }}`
- Kit (ConvertKit): `{{ subscriber.first_name }}`
- Others: Claude asks the owner to look up "personalization" or "merge tag" in the app's help.

Always give a fallback for missing names ("Hi there"), using the app's fallback setting, or write the greeting so it reads fine without a name.

## Photos
- Claude picks photos from the material folder and writes, for each: file name, where it goes, a short caption, and alt text (a plain description for people using screen readers).
- The owner uploads the photos into the app (Route A) or attaches or inserts them in Gmail (Route B; keep to 1 or 2 small photos).
- Only photos the owner took or has the right to use. People in photos: only with their OK (the owner confirms). No stock photos copied from websites.

## Timing
- The owner chooses when to send. Claude suggests the owner's usual send day and time from RULES.md.
- Win-back emails and the newsletter don't go to the same person in the same week: W3 leaves a customer out of the win-back batch if the newsletter goes to them within 7 days, unless the owner says otherwise.

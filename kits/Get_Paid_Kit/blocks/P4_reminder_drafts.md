# Block P4: Reminder drafts

**What it does:** writes each reminder on today's list in the owner's voice, using the right tone template (friendly, standard or final notice), with the exact invoice facts and one easy next step.
**Good for:** owners who hate writing "just following up" emails and put them off for weeks.
**Starting trust level:** 2 (Draft). Drafts go into the REVIEW file. Nothing is sent here.

## Ask the owner (mostly done in the brief)
1. Reminder language (and any client who needs another language).
2. Tone: show `templates/reminders/1_friendly.md`, `2_standard.md`, `3_final_notice.md`; which feels like you? Any words to add or avoid?
3. 1 or 2 past reminder emails you liked.
4. Attach the invoice again? (default: reply in the same email thread as the original invoice, so it's right there; if the connector can't reply in a thread, a new email with the invoice number in the subject)
5. Payment link or payment instructions (pasted by the owner into the brief), or "details are on the invoice".
6. Sign-off: name, business, phone (optional).

## How it runs
1. Read the business brief, RULES.md (tone notes, approved examples) and today's `due-list.md`.
2. For each item, start from the tone template for its step and fill it with:
   - billing contact's first name (or "Hi there" if unknown), client company;
   - invoice number, amount and currency **exactly as in the sheet**, issue date, due date;
   - for overdue items: how many days, said plainly once ("it was due on 12 November");
   - the payment route from the brief (link or "details on the invoice");
   - one easy next step (a question that's simple to answer);
   - the "if you've already paid, thank you, please ignore this" line;
   - the owner's sign-off.
3. **Subject lines:** short and factual. Friendly: "Invoice INV-104 due on Friday". Standard: "Invoice INV-104: now 7 days past due". Final: "Invoice INV-104: final reminder". No "URGENT", no capitals, no emoji.
4. **Final notice:** only firm-but-kind wording from `3_final_notice.md`. It may say the owner will "follow up personally" or "give you a call" only if the brief says so. Late fees or a stated consequence only if written in the brief and in the contract, word for word. Add the internal flag "Final notice: needs a second OK".
5. **Check every draft** against safety_rules.md, "The never-say list" and "what every reminder must have". If any check fails, rewrite. Read the amount and invoice number back against the sheet one more time.
6. **Length:** friendly 50 to 90 words, standard 60 to 110, final 80 to 140.
7. Save each draft as `my-business/getpaid/<date>/drafts/<n>-<invoice>.md` (to, subject, body, thread link) for P5.

## Test
At setup, write one draft in each tone for real invoices (marked PRACTICE if not due). Ask: "Would you send this? What would you change?" Save the owner's edits as approved examples in RULES.md.

## Safety
- Real facts only from the sheet and the invoice. No invented deadlines, fees, discounts or consequences.
- No threats, no shaming, no copying other people in. One recipient: the billing email in the sheet.
- Never ask the client for card or bank details. Never include bank account numbers.
- Every final notice includes, in the owner's REVIEW (not the email): "Before you approve: check local rules and your contract."

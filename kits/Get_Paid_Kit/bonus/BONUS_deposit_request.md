# BONUS: Deposit request at booking

**What the owner gets:** when a client confirms a job, project or order, Claude drafts a short, friendly deposit request with the right amount from the owner's own deposit rule, and adds it to the invoices sheet so the deposit is tracked like any invoice. Less work started before money arrives, and no awkward "can you pay the deposit?" emails to write.
**How it works:** a confirmation is spotted (or the owner says "Sam confirmed the logo project"), Claude drafts the deposit email, the owner approves it in the REVIEW, and the deposit row joins the sheet. It's the same "draft, approve, then send" flow as the reminders.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved deposit requests) only when the owner asks. Never Level 4.

## Why it doesn't duplicate the main kit
The main kit reminds clients about invoices the owner already sent. This bonus prepares the **first** request, at booking, before any invoice exists, from the owner's deposit rule. Once the owner sends the deposit invoice, the normal ladder (P3 to P6) takes over.

## When to offer it
- After the first full week, or when the owner mentions deposits, "started work and never got paid", no-shows, or event and project bookings.

## Set it up
Create `my-business/automations/deposit-request/` with `RULES.md` (same layout as `templates/getpaid-RULES.md`, keeping only what applies: deposit rule, what counts as a confirmation, OK hours, voice, never-say list, change log), `log.md` and `TASK.md` (written like `templates/daily-run-task.md`; it can run inside the daily check instead of a separate task). Test, then schedule with the owner's approval, as in SETUP Stage 6.

## Ask the owner
1. **Your deposit rule:** a percentage (e.g. 50%), a fixed amount, or per service? Minimum job size for a deposit? (Claude uses only this rule; it never invents a deposit.)
2. **What counts as a confirmation?** ("Yes, let's go" reply to a quote, a signed proposal email, a booking form email, or the owner saying so.)
3. **How do you take deposits?** The owner's own deposit invoice (they make it in their tool) or a payment link the owner pasted into the brief. Claude never creates invoices in invoicing tools or payment links.
4. **When is the deposit due?** (e.g. within 3 days, or before the start date)
5. **What happens with the booking date if the deposit is late?** Only what the owner's own terms say, word for word, and only if the owner wants it mentioned. Default: nothing.
6. Show me a deposit request you sent before that felt right.

## How it runs
1. Once a day (inside the daily check), read new replies to quotes or proposals and owner messages. List possible confirmations as **"Possible booking: please confirm"** flags. Never treat a maybe ("sounds good, let me check") as a yes.
2. When the owner confirms a booking: work out the deposit from the rule (show the maths: "50% of USD 3,200.00 = USD 1,600.00"), and draft the request: thanks for booking, what's booked, the deposit amount and due date, how to pay (the owner's deposit invoice or link), and one easy question.
3. Put the draft in the REVIEW. After approval, P6 sends it (or puts it in Gmail Drafts at Level 2).
4. Add a row to the invoices sheet: type "Deposit", status **Check** until the owner confirms the deposit invoice was issued, then **Open** with its due date. From there the normal ladder applies (the owner can set "friendly only" for deposits).
5. When the owner says the deposit is paid, mark it Paid and add a note "Deposit paid" to the project row.

## Test
Draft deposit requests for 2 real recent bookings (don't send). Check the maths and the voice with the owner and fix RULES.md.

## Safety
- Amounts only from the owner's written deposit rule and the confirmed job value. Show the calculation every time.
- Never create invoices or payment links, never log in to invoicing or payment tools, never ask for card or bank details.
- No pressure: no "your slot will be given away" unless that exact wording is in the owner's terms and the owner approves it that day. Check local rules and your contract.
- Only clients who asked for a quote or booked. No cold emails.

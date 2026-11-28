# Block P7: Paid, replies and stop requests

**What it does:** watches for anything that should change or stop a reminder: the owner saying an invoice is paid, a client replying ("paid yesterday", "the invoice is wrong", "please stop"), out-of-office replies and payment notification emails. It pauses the right reminders and tells the owner.
**Good for:** never sending a reminder to someone who already paid or asked to stop.
**Starting trust level:** 1 (Report). It reads, updates statuses in the owner's sheet and notifies. It never answers clients.

## Ask the owner
1. How will you tell me an invoice is paid? (tell Claude "INV-104 paid", or change Status in the sheet, or both)
2. Do payment notifications land in your Gmail? (from your payment app or invoicing tool) If yes, which sender? Claude uses them as a hint only.
3. Who handles a dispute or a payment plan request? (always the owner, by default)

## How it runs
1. **Owner updates:** read new owner messages and sheet edits since the last run. Apply "paid", "part paid", "on hold", "write off", "cancel" exactly as the owner says.
2. **Client replies:** search Gmail for replies in invoice and reminder threads, and new emails from billing contacts, since the last run. Sort each one:
   | Reply | Action |
   |---|---|
   | "Paid", "payment sent", remittance advice | Status Payment reported, pause reminders for that invoice, flag: "Please confirm INV-104 is paid." |
   | "Stop", "unsubscribe", "don't contact me", in any language | Status Stop for **all** that client's invoices, pause all their reminders, flag to the owner. Never contact them again for reminders. |
   | Question, dispute, "wrong amount", "can we pay in parts?", "who is this?" | Status On hold, pause, flag with a one-line summary. Claude doesn't answer. |
   | Promise ("we'll pay on the 30th") | Pause until that date + 2 days, note it, flag it. |
   | Out of office | Pause until the return date in the auto-reply. |
   | New contact ("send it to accounts@...") | Flag it; change the email only when the owner confirms. If the request also changes payment details: **possible fraud**, flag it in red and change nothing. |
   | Angry or upset | Pause, flag it first in the REVIEW and in a notification. |
3. **Payment notifications** (if set up): match by invoice number or exact amount + client. Set Payment reported and ask the owner. Never mark Paid on a notification alone.
4. Update the sheet and the Reminders log; write a "Replies" section for the REVIEW (P5).

## Test
At setup, show the owner how a "paid" message changes the sheet, and walk through one fictional reply of each kind from the table.

## Safety
- Claude never replies to clients in this block. The owner decides what to say; if they want a reply drafted, it goes through the REVIEW like any other email.
- "Stop" always wins. The owner can talk to that client personally; the kit never reminds them again.
- No arguing, no negotiating, no payment plans, no promises on the owner's behalf.

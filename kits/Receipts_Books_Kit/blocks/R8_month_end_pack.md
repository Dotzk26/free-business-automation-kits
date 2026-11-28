# Block R8: Month-end pack

**What it does:** at the start of each month, prepares a tidy pack for last month that the owner can check and send to their accountant: a summary, the month's rows, the list of receipts with links, and anything still open.
**Good for:** no more month-end panic, and an accountant who gets the same clean format every month.
**Starting trust level:** 2 (Draft). Claude builds the pack and a draft email. **The owner checks it and sends it.** Level 3 (Claude sends the approved pack from the owner's Gmail after the owner replies "OK send" for that month) only if the owner asks for it.

## Ask the owner
1. Do you have an accountant or bookkeeper? What do they like to receive? (Ask them if unsure: a spreadsheet, a PDF summary, a folder of receipts, or all three. Most like the spreadsheet plus a receipts folder link.)
2. Which day should the pack be ready? (Default: the 3rd of each month, so late receipts from the last days of the month are in.)
3. How does it get to the accountant? (A: you send it yourself, the default. B: Claude drafts the email in your Gmail, if the Gmail connector is set up, and you press Send. C: Level 3, Claude sends after your "OK send".) Accountant's name and email go in the brief only if the owner wants B or C.
4. Should the pack include receipts as files (a copy of last month's `Receipts Done/<YYYY-MM>/` folder) or only links? (Links keep everything in one place; a shared folder is the owner's choice and the owner shares it themselves.)

## How it runs
1. **Last call:** 2 days before pack day, mention in the summary: "Month-end pack on the 3rd. Any receipts from October still in your wallet? Snap them now."
2. On pack day, run the nightly steps first (so all receipts are in), then build `Books/Month-end/<YYYY-MM>/`:
   - `Summary-<YYYY-MM>.md` (and `.pdf` if a PDF tool is available): from `templates/MONTH_END_PACK-template.md`: income and expenses by category, totals, difference, counts, checked by owner vs not, open Please check items, possible duplicates left out, and the line "Prepared from the owner's records. Not reviewed by an accountant. Your accountant decides categories and deductions."
   - `Transactions-<YYYY-MM>.xlsx` and `.csv`: last month's rows only (all columns, including status and links), copied from the sheet. The main sheet is not changed.
   - `Receipts-index-<YYYY-MM>.csv`: entry ID, date, vendor, amount, receipt link or path.
   - `Open-items-<YYYY-MM>.md`: Please check items and possible duplicates still open, so the accountant knows what's pending.
   - `Email-draft-<YYYY-MM>.txt`: a short, polite draft to the accountant in the owner's voice, listing what's attached and what's still open.
3. **Ask the owner to check** (summary notification): "October pack is ready: in 4,120 / out 2,860, 3 items still open. Check it, then send it to [accountant] yourself, or reply 'draft it' and I'll put it in your Gmail drafts." (example numbers)
4. If the owner replies **"draft it"** and the Gmail connector can create drafts (if available): create the draft with the pack files or the folder link, and tell the owner it's waiting in Drafts. The owner sends it.
5. **Level 3 only:** after the owner's written "OK send" for that month, send that draft once, and log it. Never send without that month's OK.
6. Log what was prepared, sent or skipped in `my-business/books/log.md`.

## Test
Build a pack for the test batch (marked "TEST"). Open it with the owner. Ask "Would your accountant understand this?" If they can, ask the accountant once what they'd change, and save it in RULES.md.

## Safety
- The pack is a summary of the owner's records, not a tax return, financial statement or advice. Never call it one.
- Never share Drive folders, change sharing settings or send anything to anyone without the owner's OK for that month. The owner shares folders themselves.
- Remove card digits, account numbers and personal ID numbers if any slipped into notes.

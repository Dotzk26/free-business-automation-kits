# Block P2: The invoices sheet

**What it does:** builds and keeps the owner's one invoices sheet (Google Sheets or Excel, see SHEET_SETUP.md): adds new rows from P1, updates statuses and reminder dates, and keeps the Summary tab right.
**Good for:** knowing at a glance who owes what, on the phone or the computer.
**Starting trust level:** 1 (Report). It only edits the owner's own sheet, after a backup.

## Ask the owner
1. Google Sheets or Excel? Where should it live? (SHEET_SETUP.md, options A to D)
2. Do you already have a sheet you like? (Then we add columns to it, never reorder yours.)
3. Date format and main currency?
4. Do you want paid invoices to stay in the same tab, or move to a "Paid" tab at month end?

## How it runs
1. **Back up** before any change that adds columns or tabs: copy the file to `my-business/backups/Invoices-<date>.xlsx` (keep the last 30).
2. **Excel lock check:** if `~$Invoices.xlsx` exists next to the file, the owner has it open. Don't save; note it and try at the next run (or ask them to close it).
3. **Add rows** from P1 as status **Check**. Never overwrite a row the owner checked; if new data differs (amount, due date), add a note and flag it in the REVIEW.
4. **Update statuses** every run from today's date and the ladder (P3 does the date logic): Open, Due soon, Due today, Overdue. Never change Paid, On hold, Stop, Written off or Cancelled on your own.
5. **Write what the owner says:** "INV-104 paid" sets Paid so far to the amount and Status to Paid; "paid 500 of INV-104" adds to Paid so far and sets Part paid. Read back the new balance.
6. **Keep formulas:** Balance and Days overdue are formulas; the Summary tab is formulas. Don't paste values over them.
7. Save, then re-open the file and check the rows you changed are there.

## Test
Build with 3 real rows, open it on the phone together, mark one paid, and check the Summary tab.

## Safety
- The sheet is the owner's. Never delete rows; never remove the owner's columns, notes or formulas.
- Amounts only from invoices or the owner's own words. Never guess an amount or a payment.
- No bank or card numbers in the sheet, ever. If a source file has them, leave them out.

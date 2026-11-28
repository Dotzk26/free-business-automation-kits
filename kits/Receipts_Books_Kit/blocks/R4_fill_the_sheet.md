# Block R4: Fill the sheet

**What it does:** adds one row per receipt (and per income entry from R6) to the owner's Income and Expenses sheet, with a link to the receipt file, without ever touching the owner's own rows or formulas.
**Good for:** a sheet that is always up to date and that the accountant can trace back to each receipt.
**Starting trust level:** 1 (Report). It writes only to the owner's own sheet, adding rows.

## The sheet
Made in SETUP Stage 4 from `templates/Income_and_Expenses_TEMPLATE.xlsx`. Tabs:
- **Start here**: business name, home currency, year, the "your accountant decides" line.
- **Transactions**: one row per receipt or income entry. Columns:
  `Entry ID | Date | Type | Vendor or customer | What for | Category | Amount | Tax shown on receipt | Paid by / received in | Receipt link | Source | Status | Reason or notes | Original amount and currency | Checked by owner | Added on`
- **Monthly Summary**: formulas only. Income and expenses per category per month, totals, net, and the checks block (entries, checked by owner, not checked yet, Please check, possible duplicates).
- **Categories**: the owner's category list (name, Income or Expense, what goes here) and the "paid by / received in" list. The dropdowns and the summary read from here.

## Where the sheet lives (pick in setup)
- **A. Excel file in the synced Drive folder** (default, works for everyone): `Receipts and Books/Books/Income_and_Expenses_<year>.xlsx`. Claude edits it on the computer with Python (`openpyxl`, in the kit's own venv, installed with the owner's OK). It syncs to Drive. The owner opens it on the phone in Google Sheets or Excel. Google Sheets can open and edit Excel files directly (Office editing, if available on their account); the formulas are written to work in both.
- **B. Native Google Sheet**, only if this session's Google Drive connector can add rows to a Sheet (if available; check in Stage 4 with one test row). If it can't, use A.

## How it runs
1. **Backup first:** copy the sheet to `Books/Backups/Income_and_Expenses_<year>_<YYYY-MM-DD>.xlsx` once per run (Route A). Keep backups; never delete the owner's files.
2. **Is the file free?** If a lock file (`~$...xlsx`) sits next to it, or it changed in the last 10 minutes, the owner may be editing it: wait 10 minutes and check once more; if still busy, write tonight's rows to `my-business/books/pending-rows.csv` and add them at the next run. Say so in the summary.
3. **Find the next empty row:** the first row in Transactions where column A (Entry ID) is empty. Never write into a row that has anything in it. (With openpyxl, don't use `append()`: the template's pre-formatted rows make it add rows far below the data. Write cell by cell into that first empty row.)
4. **Write one row per item:**
   - Entry ID: `E-<year>-<4 digits>` for expenses, `I-<year>-<4 digits>` for income, counting up from the highest existing ID.
   - Date as a real date (not text), Amount as a number (not text), in the home currency.
   - Receipt link: the Google Drive link to the file **after** it is moved to `Receipts Done/<YYYY-MM>/` (Drive keeps the same link after a move). Get the link with the Drive connector's search (if available). If no link is available, write the Drive path as text, e.g. `Receipts Done/2026-11/IMG_2041.jpg`, which anyone with access can find in Drive.
   - Source: Photo, PDF scan, Email, Export, Typed, or No receipt.
   - Status: OK, Please check, or Possible duplicate (from R5). Reason in plain words for anything not OK.
   - Checked by owner: leave blank. Only the owner types "Yes" (or tells Claude "rows E-2026-0041 to 0050 are checked", and Claude writes "Yes" for exactly those).
   - Added on: today's date.
5. **Keep everything else untouched:** formulas, formatting, the owner's edits, their extra columns (add new ones only at the far right, with the owner's OK). If the owner corrected a row Claude wrote, never change it back; learn from it (vendor rule).
6. **Update the processed list** (`my-business/books/processed.csv`), then let R1 move the file.
7. **Check:** re-open the sheet, confirm the new rows are there and the Monthly Summary still has formulas (not values), and that the row count went up by exactly the number of items.

## Test
Write the 3 test receipts. Open the sheet with the owner (phone and computer), show the rows, the links and the Monthly Summary totals. Ask "Does this look right to you?"

## Safety
- Add rows only. Never delete, sort, filter-and-delete, or rewrite rows, even "to tidy up". If the owner wants a cleanup, show what would change and wait for a yes.
- Never paste card numbers, account numbers or personal ID numbers into the sheet.
- One writer at a time: never write while the owner is editing.

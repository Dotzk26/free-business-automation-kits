# Block D3: Deadlines sheet

**What it does:** keeps one sheet with every deadline: what it is, when it expires, the notice period, the **act-by date** (expiry minus notice), days left, status, cost per year, who handles it, and where the source document is. It opens on the phone.
**Good for:** seeing in 10 seconds what's coming up, instead of searching four inboxes.
**Starting trust level:** 1 (Report). It only writes to the owner's own sheet.

## Ask the owner
1. Excel in your Drive folder, a native Google Sheet (if a tool can edit it), or Excel on this computer? (SETUP Stage 4.)
2. Do you already keep a list? (Back it up first, then add its items.)
3. Reminder days? (Default 60, 30 and 7; they also set the status bands.)

## The sheet (`templates/Deadlines_TEMPLATE.xlsx`, columns in `templates/deadlines-sheet-columns.md`)
Tabs: **Start** (business name, currency, vendor email language, Today, reminder days) · **Deadlines** (one row per item) · **Summary** (counts by status, costs per year, the next 15 deadlines) · **Please check** · **Reminders log** · **Lists** (dropdowns).
Formulas work out Act by, Days left, Status and Cost per year in Excel and Google Sheets.

## How it runs
1. **Always through the tool:** `my-business/guard/deadlines_tool.py` with the kit's Python. openpyxl reads formulas, not their results, so `status` works the numbers out with the same rules as the sheet. Never type over formula columns (grey headers).
2. **Add** new items with `add` (it picks the first empty row, gives the next ID, refuses duplicates and owner-only fields).
3. **Update** with `update`. A changed expiry date clears "Verified by owner" until the owner checks the new date. "Verified by owner", "Handled this term" and "Owner's plan" need `--owner-words` with the owner's exact words.
4. **Respect the owner's edits:** keep whatever they typed. Never reorder, rewrite or delete rows. An item that no longer applies stays, with "Handled this term: Yes" and a note (the owner can delete it themselves).
5. If the file is open in Excel, the tool refuses to write: ask the owner to close it, or try at the next run (HELP.md, "Sheet is locked").
6. The tool keeps one dated backup per day in a `backups` folder next to the sheet.

## Statuses (worked out, never typed)
Overdue (act-by date passed) · Act now (7 days or less) · Due soon (30 or less) · Coming up (60 or less) · OK · Check date (owner hasn't verified) · Missing date · Handled.
"Overdue" means the act-by date has passed, not always that the item has expired: for example the notice window to cancel a contract may have closed while the contract runs on. Say which in plain words.

## Test
Add the first items in Stage 5. Ask the owner to open the sheet on the phone and change one note; check Claude reads it back at the next run.

## Safety
- Last 4 of reference numbers only; no ID, card or bank numbers; no staff personal data beyond first names.
- Never share the sheet or change its sharing settings.
- Costs are copied from documents for the owner's information only. Claude never pays, compares prices or recommends a provider.

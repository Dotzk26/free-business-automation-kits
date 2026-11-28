# Block D2: Donor sheet

**What it does:** keeps one simple donor sheet: every gift in GIFTS, every donor in DONORS, and a SUMMARY. Formulas work out thank-you due dates and status, whether a receipt letter is needed, each donor's totals, first and last gift, and who is new, active or lapsed. The owner can open it on the phone.
**Good for:** knowing at a glance who still needs a thank-you, which receipts are waiting, and who hasn't given in a while, without paying for donor software.
**Starting trust level:** 1 (Report). It only writes to the organization's own sheet.

## Ask the owner (done in SETUP Stage 5)
1. Excel in the organization's Drive folder (recommended), Google Sheets (if a tool can edit cells), or Excel on this computer?
2. Do you already keep a donor list? (Back it up first, then map its columns.)
3. Settings for the START sheet: currency, approvers, thank-you days, receipt threshold, lapsed months.

## The sheet (see `templates/donor-sheet-columns.md` and `templates/Donor_Sheet_TEMPLATE.xlsx`)
- **GIFTS:** Gift # · Date received · Donor ID · Donor name (formula) · Amount · Gift type · Source · Fund or campaign · Reference (last 6) · Thank-you due (formula) · Thank-you sent · Thank-you status (formula) · Receipt letter (formula) · Receipt # · Receipt sent · Receipt status (formula) · Year (formula) · Notes
- **DONORS:** Donor ID · First name · Last name or organization · Email · Greeting · Contact OK · Receipt by · Postal address (only if receipts by post) · Gifts, First gift, Last gift, Total given, Given in statement year, Status (formulas) · Lapsed note sent · Lapsed note (formula) · Notes
- **SUMMARY:** this month's gifts and total, last month, new donors, thank-yous overdue and due, receipt letters to do, active, lapsed, do not contact, statement year total, and the statement year by month.

## How it runs
1. **Open the sheet** at the path in RULES.md. Excel route: with an openpyxl script in `my-org/.venv` (create `my-org/donors/sheet_tool.py` once, in setup, that can add a gift row, add or update a donor row by Donor ID, fill a date cell by Gift #, and read rows). Write only to the teal (input) columns; never type over formula columns. If the file is locked, wait 5 minutes and try once more, then note it (HELP.md, "Donor sheet is locked").
2. **Donors first:** for each new gift, find the donor by email, then by name (and RULES.md "Name matches"). New donor: add a DONORS row with the next ID (for example D001), first and last name, email, greeting from the brief's default ("Dear [first name]" or "Hi [first name]"), Contact OK "Yes" unless the record says otherwise, Receipt by "Email" (or "Post" if no email and an address is given).
3. **Add the gift** as the next GIFTS row with the next Gift #. Never add a gift twice; never reuse a Gift #.
4. **Update** after each block: D6 fills "Thank-you sent" and "Receipt sent" (the date the email appeared in Sent, or the date the owner says a letter was posted), and "Receipt #" when D4 uses a number; D8 fills "Lapsed note sent"; opt-outs set "Contact OK" to No the same day.
5. **Read back the formulas** (Excel route: a recalculation isn't done by openpyxl, so read statuses with the same rules in Python or after the owner opens and saves the file; the formulas are in `templates/donor-sheet-columns.md`). Never write a status by hand into a formula column.
6. **Respect the owner's edits:** if the owner changed a cell by hand, keep it. Add rows and update cells; never rewrite, sort or reorder the whole sheet, never delete rows.
7. Keep a dated backup copy once a month (`donors-backup-YYYY-MM-DD.xlsx`).

## Test
Import the gifts from setup Stage 2. Ask the owner to open the sheet on the phone. Check SUMMARY against what they know ("about 40 gifts last month?"). Change one "Thank-you sent" date by hand and check Claude reads it back at the next run.

## Safety
- Minimum data only (safety_rules.md, "Privacy"). No card or bank numbers, no ID or tax numbers, no full transaction IDs, no phone numbers unless asked.
- Never share the sheet or change its sharing settings.

# Block N3: Fill the KPI sheet

**What it does:** writes the week's numbers from N2 into one row of the owner's KPI sheet, so the Dashboard, the charts and the Months tab update by themselves (they are formulas).
**Good for:** one file that shows every week side by side, on the computer and the phone, that the owner owns.
**Starting trust level:** 1 (Report). It writes only to the owner's own sheet.

## The sheet
Made in SETUP Stage 1 from `templates/Weekly_KPI_TEMPLATE.xlsx`. Tabs (details in `templates/kpi-sheet-columns.md`):
- **Start**: business name, currency, year, the "up or down" threshold, custom number names, and an "at a glance" block (weeks filled, latest week, weeks checked, weeks with sales missing).
- **Weeks**: one row per week from row 5. Claude fills the white columns; grey columns are formulas (week end, net sales, average sale, bookings per inquiry, ad spend as % of sales, sales per staff hour); "Checked by owner" is the owner's.
- **Dashboard**: this week, last week, change, change %, the 4-week average and Up / Down / About the same for every number, plus 2 charts of the last 12 weeks.
- **Months**: totals by month (a week counts in the month it starts in), weeks missing sales, net sales, average sale, sales vs the previous month, and a chart.

## Where the sheet lives (picked in setup)
- **A. Excel file in the synced Drive or OneDrive folder** (default): `Weekly Numbers/Weekly_Numbers.xlsx`. Claude writes it with Python (openpyxl, in the kit's venv, installed with the owner's OK). The owner opens it on the phone in Google Sheets, Drive or Excel.
- **B. On this computer only**: `my-business/numbers/Weekly_Numbers.xlsx`.
- **C. The owner's own existing sheet**: Claude adds a matching row there with the mapping in RULES.md (only if the owner chose this in setup).

## How it runs
1. **Backup first:** copy the sheet to `Backups/Weekly_Numbers_<YYYY-MM-DD>.xlsx`. Keep backups; never delete them.
2. **Is the file free?** If a lock file (`~$...xlsx`) sits next to it, or it changed in the last 10 minutes, the owner may be editing it: wait 10 minutes and check once more; if still busy, see HELP.md, "KPI sheet is locked".
3. **Find the row:** if a row with this Monday's date already exists in column A (a redo), use that row. Otherwise the first row from row 5 where column A is empty. Never write into another week's row. (With openpyxl, don't use `append()`: the template's pre-formatted rows make it add rows far below the data. Write cell by cell.)
4. **Write only the white input columns:** A Week start (a real date, the Monday), C Sales, D Orders, E Refunds, F Ad spend, G Inquiries, H Bookings, I New customers, J Staff hours, K and L custom numbers, R Sources and gaps, T Added on (today). Numbers as numbers, dates as dates, never text.
5. **Blank means not available:** leave the cell empty (don't type 0, "n/a" or "-"). Write 0 only when the source shows zero or the owner confirmed it.
6. **Sources and gaps (R):** short and plain: "Ads: not available (no export). Sales: POS + online. Inquiries: 11 Gmail + 3 typed."
7. **Never touch:** grey formula columns, "Checked by owner" (S), the Dashboard, Months, Start (except what the owner asks), formatting, charts, other rows, the owner's own extra columns.
8. **Redo of a week:** keep the old values in the log, write the new ones, and list each change in the report ("Sales for Nov 9 changed from 6,840 to 7,020 after the late export").
9. **Check:** re-open the file; confirm the row has the right Monday, the formulas in columns B and M to Q still start with "=", the Dashboard's "Week to show" still points to `=Start!B14` (or the owner's own date), and the number of filled weeks went up by one (or stayed the same for a redo).
10. **Read back the results** for N4: the formula results are calculated when the file is opened in Excel or Google Sheets, not by openpyxl. So N4 works the comparisons out itself from the Weeks rows with the same rules as the formulas (this week, last week, change, 4-week average of the weeks before), and they must agree.

## Test
Backfill 2 to 4 weeks in setup. Open the sheet with the owner (computer and phone): Weeks, Dashboard, charts, Months. Ask "Does this match your apps?"

## Safety
- Add or update this week's row only. Never delete, sort or rewrite rows, even "to tidy up". If the owner wants a cleanup, show what would change and wait for a yes.
- No customer details, no card or account numbers, no staff pay in the sheet.
- One writer at a time: never write while the owner is editing.

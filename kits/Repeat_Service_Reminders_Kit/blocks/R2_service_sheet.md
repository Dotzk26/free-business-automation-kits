# Block R2: Service sheet

**What it does:** keeps one simple sheet of every customer and service: the last service date, how often that service is due, the next due date, the days left, and where each customer stands (Remind now, Reminded, Booked, Declined, Do not contact and so on). The due date and status are formulas, so the sheet stays right even when Claude isn't running.
**Good for:** owners who can't easily see "who is due next month?" in their software.
**Starting trust level:** 1 (Report). It only writes to the owner's own sheet.

## Ask the owner
1. Where should the sheet live so you can open it on your phone? (SETUP Stage 5.)
2. How often is each service due, in months? (The Services tab.)
3. Any customer who needs a different interval? (For example a restaurant with pest treatment every month: Interval override on that row.)
4. When should the first email go: how many weeks before the due date? (Default 4 weeks; customers due within 2 weeks are flagged as late.)

## The sheet (see `templates/service-sheet-columns.md`)
Built from `templates/Service_Due_TEMPLATE.xlsx`. Tabs: **Start** (business name, today, reminder days, follow-up days), **Services** (service types and intervals), **Customers** (one row per customer and service), **Summary** (counts by status, due by month for the next 6 months, the next 25 due), **Outcomes** (what happened after each reminder), **Lists** (dropdown values).

**Statuses (formula):** Remind now · Due very soon · Overdue · Lapsed · Later · Reminded · Follow-up due · Followed up · No reply · Booked · Declined · Do not contact · Closed · No email · Missing info

## How it runs
1. **Open the sheet** at the path in RULES.md with openpyxl from `my-business/.venv` (create `my-business/service-due/sheet_tool.py` once, in setup, that can add a row, update cells by Customer ID and service, read rows with their calculated status, and append to the Outcomes tab). openpyxl doesn't calculate formulas, so `sheet_tool.py` works out the same values in Python (the rules in `templates/service-sheet-columns.md`) when it needs a status, and leaves the formulas in the file for Excel and Google Sheets to show. If the file is locked, wait 5 minutes and try once more, then note it (HELP.md, "Sheet is locked").
2. **Add** new customer and service rows from R1. Never add the same customer and service twice (match Customer ID and service type; for new customers match email).
3. **Update** after each block: R1 newer job date (then clear Outcome, Reminder sent, Follow-up sent, Next booked), R7 Reminder sent or Follow-up sent date, R8 Next booked date, Outcome, Opt-out.
4. **Opt-out:** set Opt-out = Yes on **every** row with that Customer ID.
5. **Respect the owner's edits:** if the owner changed a cell by hand, keep it. Add rows and update cells; never rewrite, sort or reorder the Customers tab, never delete rows, never type over formula columns (grey headers).
6. Keep a dated backup copy once a week (`Service_Due-backup-YYYY-MM-DD.xlsx`) in `my-business/service-due/backups/`.

## Test
After the setup import, open the sheet with the owner. Check the Summary counts look right, then spot-check 3 customers: last date, interval, next due. Change one Outcome by hand on the phone and check Claude reads it back at the next run.

## Safety
- First name, last initial, email, area and short notes only. No full message copies, full addresses, access codes, card data or amounts.
- Never share the sheet with anyone or change its sharing settings.

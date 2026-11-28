# Block C5: Chase tracker and dashboard

**What it does:** keeps the tracker right: one row per client job, one row per document, and a Dashboard that shows who is complete, who is missing what, whose reminder is due, and who is overdue.
**Good for:** answering "who are we still waiting on?" in 10 seconds, on the phone.
**Starting trust level:** 1 (Report). It writes only to the owner's own tracker, always through `chaser_tool.py`.

## Ask the owner
1. Excel file in your Drive folder, Excel on this computer, or Google Sheets (if a tool can edit cells)?
2. Reminder gap and maximum (Start tab defaults: every 5 days, max 4).

## How it runs
1. **Tabs** (from `templates/Chaser_TEMPLATE.xlsx`, see `templates/tracker-columns.md`): Start, Dashboard, Clients, Items, To confirm, Reminders log, Lists.
2. **Formulas do the counting** in Excel and Google Sheets: items needed, received, to confirm, missing, % received, days to deadline, next reminder date, reminder due, status. `chaser_tool.py status` works out the same values in Python (openpyxl can't calculate formulas), so Claude always uses the tool's numbers.
3. **Client status** (first match wins): Paused · No checklist · Complete · Confirm files · Not requested · Overdue · Owner to call · Reminder due · Waiting.
4. **Writes:** only through `chaser_tool.py` (add-client, add-items, update-item, update-client, confirm, log-reminder). It refuses formula cells, makes a dated backup before each write, masks long numbers, and stops if Excel has the file open (HELP.md, "Tracker is locked").
5. Never delete rows. A finished client stays (status Complete); a new round is a new row.

## Test
In setup, add 3 real clients and their items, then open the Dashboard together: "Does this match what you know?"

## Safety
- Minimum data only: names or references, emails, services, document names, statuses, dates, file names. Never contents, amounts, ID or account numbers.
- Never type over formula columns or the owner's own notes.

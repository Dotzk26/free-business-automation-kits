# Block P8: Job Sheet

**What it does:** keeps one simple workbook of every job, every update and every client decision, so the owner (and later anyone checking a dispute) can see what the client was told and when.
**Good for:** "did we tell them about the delay?" answered in 10 seconds.
**Starting trust level:** 1 (Report). It only writes to the owner's own sheet.

## The workbook (`templates/Job_Sheet_TEMPLATE.xlsx`, copied in setup Stage 5)
- **Start here:** business name, year for the Monthly tab, days between updates (7 for weekly), update day.
- **Jobs:** Job ID · Client · Job type · Site area (suburb only) · Client email or "paste" · Update language · Start date · Target finish (owner's date) · Update rhythm · Job status · Job card file · then formulas: Last update sent · Updates sent · Next update due · Days since last update · Open client decisions · Notes.
- **Updates:** Update # · Date drafted · Job ID · Type · Period covered · Photos used · Schedule status · Client decisions asked · Status (Draft, Waiting for OK, Approved, Sent, Skipped) · Sent by · Sent on · Channel · PDF file · Notes.
- **Decisions:** Decision # · Job ID · What the client must decide · Asked on · Needed by (owner's date) · Status (Open, Answered, No longer needed) · Answer · formulas: Days open · Overdue?
- **Monthly:** formulas only: updates sent per month (weekly, milestone, monthly summaries), photos sent, updates marked Behind, client decisions asked; plus "Right now" counts (active jobs, updates waiting for OK, open and overdue decisions, jobs with an update due).

Teal headers are formulas: never type over them. If a formula row runs out (more than 300 rows), copy the last formula row down.

## How it runs
1. **Open the sheet** at the path in RULES.md with openpyxl from the venv (create `my-business/sheet_tool.py` once, in setup, that can add a row, update a row by ID, and read rows by status, writing **values only** into the dark blue header columns, never the teal formula columns). If the file is open and locked in Excel, wait 5 minutes and try once more, then note it (HELP.md, "Job Sheet is locked").
2. **After P5:** add an Updates row (Status "Waiting for OK", Photos used, Schedule status, Decisions asked, PDF file). Add each new client decision to Decisions (Status "Open", Asked on = update date, Needed by only if the owner gave one).
3. **After P7:** set Status "Sent", Sent by, Sent on, Channel. Skipped updates: Status "Skipped" with the owner's reason in Notes.
4. **Owner messages:** "Lee picked the white tiles" sets that decision to Answered with the answer; "J-102 on hold" sets Job status.
5. **Respect the owner's edits:** keep anything the owner changed by hand. Add rows and update cells; never rewrite or reorder the sheet, never delete rows.
6. Keep a dated backup copy once a month (`Job_Sheet-backup-YYYY-MM-DD.xlsx`, in `my-business/backups/`).

## Test
Add the jobs from setup Stage 4 and the setup update. Ask the owner to open the sheet on the phone, change one decision to Answered by hand, and check Claude reads it back at the next run.

## Safety
- Client first name or company, job ID, suburb, short notes only. No full addresses, no phone numbers unless asked, no codes, no card or bank details, no ID numbers.
- Costs only if the owner asked for a cost column and gave the figures.

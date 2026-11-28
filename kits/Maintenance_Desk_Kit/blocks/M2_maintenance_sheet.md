# Block M2: Maintenance sheet

**What it does:** keeps one maintenance sheet with every repair job: unit, issue, photos link, urgency, status, who it's assigned to, dates and cost. The owner can open it on the phone and see what's open, what's stale and what each unit cost this month.
**Good for:** owners who lose track of "did anyone ever fix the 2B heater?" without paying for property management software.
**Starting trust level:** 1 (Report). It only writes to the owner's own sheet.

## Ask the owner
1. Excel in your Google Drive folder, Excel on this computer, or Google Sheets (if a tool can edit it)? (SETUP Stage 4.)
2. Do you already keep a list of repairs? (Back it up first, then map its columns.)
3. Are the default follow-up days right for you? (Start tab: Emergency 1, Urgent 1, Normal 3, Low 7.)
4. Should the sheet show phone numbers? (Default no.)

## The sheet (see `templates/maintenance-sheet-columns.md`)
Tabs: **Start** (settings) · **Requests** (one row per job) · **Units** · **Cost per unit** · **Preventive** · **Contacts** · **Summary** · **Lists**.
Requests columns: Job ID · Date in · Property · Unit · Reported by (first name) · Role · Channel · Issue · Category · Photos link · Urgency · Status · Assigned to · Job request sent · Scheduled for · Done date · Cost · Paid by · Receipt or invoice · Last update · Days open (formula) · Days since update (formula) · Follow-up (formula) · Notes.

**Statuses:** New · Acknowledged · Job sent · Scheduled · In progress · Waiting on parts · Needs owner · Done · Closed · Cancelled
**Urgency:** Emergency · Urgent · Normal · Low

## How it runs
1. **Use the tool, not hand edits.** Excel route: run `my-business/desk/maintenance_tool.py` with `my-business/.venv` (commands: `open`, `add`, `update`, `preventive`, `update-task`, `contacts`, `month`, `ics`). The tool refuses to write while Excel has the file open, never types over formula columns, never deletes rows, and keeps one dated backup per day in a `backups` folder next to the sheet. If the file is locked, wait 5 minutes and try once more, then note it in the REVIEW (HELP.md, "Sheet is locked").
2. **Add** each new request from M1 as a new row (`add`): Status "New", Urgency from M3 and the brief's rules, Category from the Lists tab. Never add a job twice.
3. **Urgency rules:** "Emergency" only from M3 (possible emergency). "Urgent" for what the brief lists as urgent (for example no hot water, no heating or cooling, a lock that won't close, a fridge that stopped, a leak that isn't an emergency, a guest arriving soon). "Low" for cosmetic or nice-to-have items. Everything else "Normal". Urgency depends only on the problem and the brief, never on who reported it.
4. **Update** rows after each block (`update`; the tool also sets Last update to today): M4 "Acknowledged", M7 "Job sent" (and Job request sent date), M8 "Scheduled" with the date the contractor confirmed, "In progress", "Waiting on parts", "Done" with the Done date, "Closed" after the owner or tenant confirms. Owner messages ("J-0036 done", "cancel 0038") update the row.
5. **Cost:** only from an invoice, receipt or the owner's words. If M8 finds an invoice email, it suggests the amount in the REVIEW ("J-0034: invoice KH-118 says 210. OK to add?"); Claude types it only after the owner's OK. Never estimate.
6. **Respect the owner's edits:** if the owner changed a status or note by hand, keep it. Never rewrite or reorder the sheet, never delete rows.

## Test
Add the requests found in setup Stage 1. Ask the owner to open the sheet on the phone. Change one status by hand on the phone and check Claude reads it back correctly at the next run (`open`).

## Safety
- First names, units, short issues, links and dates only. No full message copies, no health details, no codes, no card or bank data, no ID numbers.
- Never share the sheet with anyone or change its sharing settings.
- No notes about who a tenant or guest is (fair housing, safety_rules.md); notes are about the job.

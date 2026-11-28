# Block L2: Lead sheet

**What it does:** keeps one simple list of every lead: who, from where, what they asked, where it stands, and what happens next. The owner can open it on the phone and see at a glance who is waiting.
**Good for:** owners who lose track of "who did I promise a quote to?" without paying for a CRM.
**Starting trust level:** 1 (Report). It only writes to the owner's own sheet.

## Ask the owner
1. Google Sheets or Excel? Where should it live so you can open it on your phone? (SETUP Stage 4.)
2. Do you already keep a list? (Back it up first, then map its columns.)
3. Which statuses make sense for you? (Start with the default list below; rename if they want.)
4. Should the sheet show phone numbers? (Default no; email only.)

## Columns (see `templates/lead-sheet-columns.md`)
Lead # · Date in · First name · Email or "paste" · Channel · Asked about · Status · Last contact · Next step · Next date · Follow-ups sent · Notes

**Statuses:** New · Draft ready · Replied · Follow-up 1 sent · Follow-up 2 sent · Replied by lead · Booked · Won · Lost · Gone quiet · Do not contact · Needs owner

## How it runs
1. **Open the sheet** at the path in RULES.md. Google Sheets route: through the tool that can edit cells (if available). Excel route: with the openpyxl script in `my-business/.venv` (create `my-business/leads/sheet_tool.py` once, in setup, that can add a row, update a row by Lead #, and read rows by status). If the file is open and locked in Excel, wait 5 minutes and try once more, then note it (HELP.md, "Lead sheet is locked").
2. **Add** each new lead from L1 as a new row, Status "New". Never add a lead twice (match email + thread, or for paste leads first name + channel + date).
3. **Update** rows after each block: L3 "Draft ready", L6 "Replied" (or "Follow-up N sent"), L1 "Replied by lead", L7 "Gone quiet", owner messages ("3 booked", "Maria said no") to Booked, Won, Lost or Do not contact.
4. **Next step and date:** every open lead has one (for example "follow-up 1" on a date, "owner to send quote", "waiting for lead").
5. **Respect the owner's edits:** if the owner changed a status or note by hand, keep it. Add rows and update cells; never rewrite or reorder the whole sheet, never delete rows.
6. Keep a dated backup copy once a week (`leads-backup-YYYY-MM-DD.xlsx` or a copy of the Google Sheet if the tools allow it).

## Test
Add the leads found in setup Stage 1. Ask the owner to open the sheet on the phone. Change one status by hand on the phone and check Claude reads it back correctly at the next run.

## Safety
- First names, emails and short notes only. No full message copies, no health details, no card or bank data, no ID numbers.
- Never share the sheet with anyone or change its sharing settings.

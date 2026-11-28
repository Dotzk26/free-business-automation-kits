# Block A2: Appointment sheet and no-show log

**What it does:** keeps one simple workbook with two tabs. **Appointments**: every upcoming and recent appointment, which reminders went out, who confirmed, who asked to move, and how it ended. **No-show log**: every no-show and late cancel, whether a rebook was drafted, and whether they rebooked. The owner can open it on the phone.
**Good for:** knowing at a glance who confirmed for tomorrow, and seeing patterns in no-shows without paying for extra software.
**Starting trust level:** 1 (Report). It only writes to the owner's own sheet.

## Ask the owner
1. Google Sheets or Excel? Where should it live so you can open it on your phone? (SETUP Stage 4.)
2. Do you already keep a client or no-show list? (Back it up first, then map its columns.)
3. Which statuses make sense for you? (Start with the default list below.)
4. Phone numbers in the sheet? (Default no; email only.)

## Columns (see `templates/appointment-sheet-columns.md`)
**Appointments:** Appt # · Date · Time · First name · Contact (email / "paste" / "tool") · Service label · Staff · Source · Reminder route (Claude / tool / paste) · 48h · 24h · Confirmed · Status · Next step · Notes
**No-show log:** Log # · Date · Appt # · First name · Type (No-show / Late cancel) · Notice given · Count in last 90 days · Rebook drafted · Rebooked (date) · Notes

**Statuses:** Booked · Reminder 1 sent · Confirmed · Reminder 2 sent · Reschedule offered · Change requested · Rescheduled · Cancelled · Late cancel · No-show · Attended · Not marked · Check · Needs owner

## How it runs
1. **Open the workbook** at the path in RULES.md. Google Sheets route: through the tool that can edit cells (if available). Excel route: with the openpyxl script in `my-business/.venv` (create `my-business/appointments/sheet_tool.py` once, in setup, that can add a row, update a row by Appt #, read rows by date or status, and add a No-show log row). If the file is locked in Excel, wait 5 minutes and try once more, then note it (HELP.md).
2. **Add** each new appointment from A1 as a row, Status "Booked". Never add one twice.
3. **Update** after each block: A1 changes and cancellations ("Rescheduled" with the new time in Next step, "Cancelled", or "Late cancel" if inside the late window in RULES.md); A7 "Reminder 1 sent" / "Reminder 2 sent" and the 48h / 24h dates; A5 "Confirmed", "Change requested", "Reschedule offered"; A8 "Attended", "No-show", "Not marked".
4. **No-show log:** for every No-show or Late cancel, add a log row and count that client's entries in the last 90 days. If the count reaches the limit in RULES.md (default 2), set the appointment row's Next step to "Needs owner: repeat no-show". The owner decides what happens; Claude never applies a policy or a fee.
5. **Respect the owner's edits:** if the owner changed a status or note by hand, keep it. Add rows and update cells; never rewrite or reorder the whole sheet, never delete rows.
6. Keep a dated backup copy once a week.

## Test
Add the next 7 days found in setup. Ask the owner to open the sheet on the phone. Change one status by hand on the phone and check Claude reads it back correctly at the next run.

## Safety
- First names, emails, neutral service labels and short notes only. No health details, no full message copies, no card or bank data, no phone numbers unless the owner asks.
- No-show reasons are not recorded unless the owner wants a non-health reason noted.
- Never share the sheet with anyone or change its sharing settings.

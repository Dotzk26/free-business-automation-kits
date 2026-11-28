# BONUS: Busy times vs staff hours

**What the owner gets:** a simple weekly grid of when the business is busy (sales or bookings by day and by hour, from the exports they already have) next to when staff hours were worked. It shows the quiet stretches with full staffing and the rushes with few people, as facts. One extra tab in the KPI sheet.
**How it works:** reads the time of each sale or booking (from the sales export's time column, or Calendar event start times) and the staff hours sheet's shifts (start and end times, if available), and builds a day-by-hour table for the week plus a 4-week average.
**Starting trust level:** 1 (Report). Read-only. Never Level 2 or higher.

## When to offer it
- After the first 2 weekly reports, or when the owner asks about rosters, "are we overstaffed on Tuesdays?", "when is our rush?", or long queues.
- Needs a time of day in the sales export or calendar, and shift start and end times in the hours sheet. If the hours sheet only has daily totals, the grid is by day only; say so.

## The rules that matter
- **Facts, not staffing advice.** "Tuesday 2 PM to 4 PM: 6% of the week's sales, 3 people on shift" is a fact. Whether to change a roster is the owner's decision. Never suggest cutting hours, letting people go or changing pay.
- **No names.** The grid shows people on shift as a count, never who. No pay rates, wages or overtime money.
- Employment and rest-break rules are the owner's responsibility; Claude never comments on whether a roster is legal.
- With fewer than 4 weeks of data, say "early days" and don't call anything a pattern.

## Set it up
Create `my-business/automations/busy-times/` with `RULES.md` (time columns, time zone, opening hours, slot size: 1 hour default, sources, change log), `log.md`, and `TASK.md` (a step added to the weekly TASK, after N3). Add a tab called **Busy times** to the KPI sheet (backup first): one grid per week, rows = opening hours in slots, columns = days, each cell "sales share % / bookings / people on shift", plus a 4-week average grid. Test, then confirm the updated schedule with the owner, as in SETUP Stage 6.

## Ask the owner
1. Busy by sales, by bookings, or both?
2. Slot size: 1 hour (default) or 30 minutes?
3. Opening hours per day (so closed hours don't show as quiet)?
4. Where are shift times (the hours sheet, a rota, the POS timesheet)? Which columns are start and end?

## How it runs
1. Read the week's sales times (and booking start times if chosen) with the read tool; count sales value and number per slot. Totals only.
2. Read shift start and end times; count people on shift per slot.
3. Write the week's grid and update the 4-week average grid.
4. Add 2 lines to the report: the busiest slots and how many were on shift; the quietest open slots and how many were on shift. Facts only, plus "your call" if the owner wants a question to think about ("Thursday mornings were quiet for 4 weeks with 3 on shift").
5. Log it.

## Test
Build the grid for the last backfilled week. Ask "Does this match how the week felt?"

## Safety
- Read-only. Never edits rosters, timesheets or the POS.
- Counts only; no staff names, no pay. No legal or HR advice.

# Block M9: Preventive maintenance reminders

**What it does:** keeps the owner's regular jobs (filters, smoke and carbon monoxide alarm tests, aircon cleaning, gutters, water heater, pest control, deep cleans) in the Preventive tab, puts reminders on Google Calendar after the owner approves them, and once a day lists what's overdue or due soon, with a job request drafted for tasks done by a contractor or cleaner.
**Good for:** the jobs nobody remembers until something breaks.
**Starting trust level:** 1 for the daily list; 2 for job requests (approved like every message); calendar events are created only after the owner approves the list ("OK reminders").

## Ask the owner (setup Stage 6)
1. Which regular jobs do you do, or want to start? For each: which property and unit (or All), every how many months, when it was last done, who does it.
2. How often: from your own habit, the maker's manual, your contractor's advice or your local rules. Claude doesn't set safety intervals.
3. Which calendar, and how many days before should the reminder be? (default 7 days before; 1st of the month for monthly tests)
4. For contractor tasks: should I draft the job request when the reminder comes up? (default yes, for your OK)

## How it runs
1. **Once a day** (the first desk check of the day): run `maintenance_tool.py preventive`. Statuses: Overdue · Due soon (within the Start tab window, default 14 days) · OK · Set last done · Set how often.
2. **Due soon or overdue:** one REVIEW line per task. Tasks done by a contractor or cleaner on the Contacts list: draft the job request (M5 pattern 3, "Regular task: [task]"). Tasks the owner or staff do: just the reminder line.
3. **Done:** when the owner, staff or a contractor says a task is done ("filters done at the flat"), update Last done with `update-task` (the tool works out the next due date) and propose the next calendar reminder.
4. **Calendar reminders:** keep the next occurrence of each task on the calendar. Show the list first ("I'd add: 2026-12-03 Test smoke alarms, all units; 2027-01-12 Replace heating filters, 14 Alder Court"). Only after the owner's OK: create the events (title "Maintenance: [task], [property] [unit]", a short note with the Task ID, on the chosen calendar, as all-day events or at the owner's chosen time). Note it in the "Calendar reminder" column and in the log. No Calendar tool that can create events: write a `.ics` file with `maintenance_tool.py ics` and tell the owner how to import it (HELP.md).
5. **"Set last done" and "Set how often"** tasks: ask the owner once a week in the REVIEW, one task at a time; never guess.

## Test
In setup, create the reminders for 2 or 3 tasks after the owner's OK and open the calendar together on the phone.

## Safety
- Never edit or delete calendar events the owner made. Change only events this kit created, and only with the owner's OK.
- Never invite other people to events (no guests added) unless the owner asks for that exact event.
- No safety advice: the reminder says what the owner wrote, not how to do the task.

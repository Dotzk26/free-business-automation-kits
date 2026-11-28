# Block P6: Staff task list (daily or weekly)

**What it does:** on a schedule (for example every evening for the next day, or Sunday for the week), drafts a clear task list for staff from the recurring duties, the owner's notes and the calendar. The owner approves it and sends it to the team themselves.
**Good for:** staff starting the shift knowing exactly what to do, without the owner typing it every night.
**Starting trust level:** 2 (Draft). Claude never sends the list to staff.

## Ask the owner
1. Daily or weekly? For which roles or locations?
2. When should the draft be ready? (default: 7 PM the evening before, inside computer-on hours)
3. What changes day to day? (bookings, deliveries, events, cleaning jobs, stock counts, staff off). Where can I read it? (the owner's notes file `my-business/inbox/tomorrow.md`, Google Calendar if connected, a Drive doc they keep)
4. Format: by role, by person (first names), or by time of day? Short enough to read on a phone?
5. How do you send it? (group chat, printed, shared folder; INPUTS_AND_SHARING.md)

## How it runs
1. Read: the recurring duties per role and day from the team profile; `my-business/inbox/tomorrow.md` (the owner's notes, any time: "tomorrow: delivery 10 AM, Mia off, deep clean the walk-in"); calendar events for the day if connected; the index for SOP links.
2. Build the list from `templates/staff-task-list-template.md`:
   - date and shift,
   - by role or first name, as the owner chose: tasks in order, each with the SOP number where one exists ("Close the kitchen (SOP-03)"),
   - "Today's special notes" from the owner's notes and calendar (deliveries, bookings, events),
   - one reminder line the owner chose (for example the safety point of the week).
3. Save to `Task lists/<date>-task-list` and add it to the REVIEW (P4) as "Task list for [date]". Also write a **copy-ready short version** (plain text, under about 900 characters) inside the REVIEW so the owner can paste it into the group chat.
4. Clear the notes the owner wrote for that date in `tomorrow.md` by moving them to `my-business/inbox/used/<date>.md` (never delete).
5. Notify the owner: "Tomorrow's task list is ready. Reply OK, or tell me what to change."
6. On "OK": mark it approved; at Level 3, copy it to `Staff copies/`. At Level 2, the owner posts or prints it.

## Test
Draft tomorrow's list by hand in setup. Ask: "Would your team know what to do from this?"

## Safety
- Never sends the list, never posts in group chats, never messages staff.
- Assigns by role or first name as the owner decides; never judges who is better at what.
- No codes, personal details or anything on the "never write" list. If a staff member is off sick, the list says "off" only, never why.
- No time tracking or attendance records in the list.

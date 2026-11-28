# BONUS: Daily task list for staff and cleaners

**What the owner gets:** every morning, one short, plain task list per staff member or cleaner, built from the maintenance sheet: jobs assigned to them, preventive tasks due, things to check at today's turnovers ("Loft: replace aircon remote, photo when done"), and anything the owner added. The owner approves it, then sends it (or Claude sends it at Level 3 after the OK). Staff know what needs fixing without the owner typing it out.
**How it works:** reads open jobs (`maintenance_tool.py open`) and preventive tasks (`preventive`) for each person on the Contacts list marked as staff or cleaner, plus the owner's own notes for the day ("Mia: turnovers at the Flat and the Studio today"), and drafts one list per person.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends the approved lists by email) only when the owner asks. WhatsApp and text lists are always sent by the owner. Never Level 4.

## When to offer it
- After the first full week, or when the owner mentions staff, cleaners, turnovers, "I keep texting the same instructions", or a handyman who visits several properties.

## The rules that matter
- Only people on the Contacts list, only about work. Same tone for everyone.
- Turnover times and guest arrivals come only from what the owner tells Claude or pastes (for example a checkout list). Claude never opens Airbnb, Booking.com or another platform's calendar or inbox.
- **No codes, ever:** no door, lockbox, alarm or gate codes and no Wi-Fi passwords in any list. The owner shares access personally.
- No safety instructions of Claude's own. If the owner has written steps (for example their cleaning checklist), Claude copies them as written.
- Staff tracking stays light: what's done and when, never monitoring or rating people. No notes about staff beyond the job.

## Set it up
Create `my-business/automations/staff-tasks/` with `RULES.md` (who gets a list, how to reach them, what time, which properties, the owner's own checklists to include, send hours, voice, change log), `log.md`, and `TASK.md` (written like `templates/desk-run-task.md`, run once each morning before the first desk check, or as its first step). Test, then schedule with the owner's approval, as in SETUP Stage 7.

## Ask the owner
1. Who should get a daily list? (Names from the Contacts tab.)
2. What time, and by which channel for each person?
3. What should a list include? (Assigned open jobs, preventive tasks due this week, today's turnovers the owner pastes, the owner's own notes.)
4. Do you have your own checklists (turnover, opening, closing) to include as written?
5. Days off: which days should nobody get a list?

## How it runs
1. Each morning, collect for each person: open jobs where Assigned to = them (Job ID, property and unit, issue, scheduled time if any), preventive tasks due soon or overdue where Who does it = them, the owner's notes for today.
2. Draft one short list per person (pattern below). Email: a Gmail draft. WhatsApp or text: in the REVIEW, "paste and send".
3. Add them to the REVIEW as "Staff list" items. Send only what the owner approves (M7 rules).
4. When staff reply "done" (email) or the owner says so ("Mia did the filters"), update the job or task (`update`, `update-task`), like any other update.

**Pattern:**
> Good morning [first name], today's list:
> 1. [Property, unit]: [job or task] ([Job ID or Task ID]) [time if scheduled]
> 2. ...
> Please reply "done 1" (or send a photo) when each one is finished. [Owner's note, if any.] Thanks, [sign-off]

## Test
Draft tomorrow's list for one person, don't send. Check the wording with the owner and save it in RULES.md.

## Safety
- Approved lists only. No codes. No platform access. Only the owner's contacts.
- The list describes work, not people. No ratings, no hours monitoring.

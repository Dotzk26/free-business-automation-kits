# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no reminders today", "no morning summary", "it missed an appointment", "wrong time in the reminder", "a client got two reminders", "it reminded someone who cancelled", "the prep notes are wrong", "error", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which client, appointment number or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/appointments/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the business brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, or a contact, money or privacy rule was broken | A message sent without approval, a reminder with the wrong day or time, a message to the wrong client, a reminder after "no reminders", a fee or money mentioned, health details in a message, a burst of duplicates | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No morning runs, Gmail or Calendar connector gone, exports not read, sheet can't be opened, no drafts created | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | Missed an appointment, a cancelled booking still reminded (draft only), wrong prep note, double rows, client got the tool's reminder and a Claude draft, reschedule times that don't fit | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Morning summary too long, too many notifications, wants 72h instead of 48h, wants a different tone | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will be sent.
4. List what was sent (log, Gmail Sent, REVIEW files). **The owner decides** whether to send a correction or apology; draft it for their approval if they want (for a wrong time: a short "Sorry, the correct time is..." message). Mark anyone who was contacted wrongly as "No reminders" unless the owner says otherwise.
5. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk; computer on at the morning run time.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Calendar connector? Scheduled-tasks tool? Notification tool? Sheet editing route works?
- Sources: the next 3 days in the calendar match the sheet; booking tool emails from the last 3 days are all in the sheet; newest export is less than [export interval] old.
- Reminder split: no appointment has both a tool reminder and a Claude reminder planned.
- Sheet: reachable, not locked, no duplicate Appt #, no past appointment still "Booked" without an attendance mark for more than 2 days.
- Drafts: approved drafts not sent; reminders still waiting for approval less than 24 hours before the appointment.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The weekly check (TASK-3) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors, Gmail or Calendar) and start a new chat.
- Close the appointment sheet in Excel if it's open (so Claude can write to it).
- Export the latest bookings again into the export folder.
- Sign in again where asked (they type passwords and codes, never you).
- Plug in / open the laptop / turn off sleep in work hours.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/appointments/log.md`. No run: computer off or asleep at the run time, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, sheet locked, export missing, a permission prompt nobody answered, a usage limit.
3. **Could it reach the source?** Read the calendar by hand; search the booking emails; open the newest export.
4. **Was the input different?** A new calendar or staff member, a booking tool that changed its email format or export columns, an event with no client email, a time zone change (daylight saving), a client who replied from a different address.
5. **Is the logic wrong?** Compare one bad result with RULES.md and the brief: reminder split, timing, confirmation deadline, service label or prep note, work hours or buffer for reschedule times, late-cancel window.
6. **Is the output landing in the right place?** Draft to the right client, right thread, right time zone; sheet row on the right appointment.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief or a TASK file (a new booking email pattern, new export columns, a prep note, the reminder split, timing), update the scheduled task with the new text, add a line to the change log.
- Redo one draft; fix one sheet row; add a missed appointment by hand.
- Move the morning run to a time the computer is on; run the reply check once a day for usage limits.
- Re-run setup steps for one part (SETUP Stage 1 for connectors, Stage 2 for a source, Stage 4 for the sheet).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Rebuild the sheet** from the calendar, the booking emails and the log (keep the old file renamed `appointments-old-<date>`, never delete).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits, connectors or the Chrome extension not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail, Google Calendar or Google account problems** (sending limits, account locked, calendar sync): Google's help center.
- **The booking tool** (stopped emailing confirmations, export changed, its own reminders or texts): that tool's help center.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Legal or privacy questions** (health privacy, data requests, no-show fee rules, messaging laws): a lawyer or the relevant authority.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, client names, emails, message text, health details and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No reminders today" | task didn't run / no appointments in the window / connector gone | log.md; L2 step 1; HELP.md, "Task didn't run" |
| No morning summary on the phone | notification tool / computer off at run time | HELP.md, "No phone notifications" |
| An appointment was missed | different calendar / no client email / booking email pattern changed / paste booking not told | HELP.md, "An appointment was missed" |
| Client got two reminders | reminder split / booking tool reminders back on | S1 if Claude's was sent; HELP.md, "Client got two reminders" |
| Reminder drafted for a cancelled appointment | cancellation email not matched / calendar not updated | HELP.md, "Cancelled but still reminded" |
| Wrong time in a reminder | time zone, daylight saving, export time column | S1 if sent; HELP.md, "Wrong time in a reminder" |
| Health detail in a draft | event title or booking note copied | S1 if sent; HELP.md, "Health detail showed up in a draft" |
| Reschedule times don't fit | work hours, buffer, staff calendar | HELP.md, "Reschedule times don't fit" |
| Sheet didn't update | file locked / sheet route | HELP.md, "Appointment sheet is locked" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | runs too frequent | Reply check once a day, or Max plan |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

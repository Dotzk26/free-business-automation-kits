# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

**If the owner reports an emergency at the property (not a problem with the kit),** this file is the wrong place: follow `EMERGENCIES.md` at once.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no drafts today", "it missed a request", "error", "the message sounds wrong", "it sent the wrong thing", "wrong contractor", "wrong unit", "the sheet is wrong", "my calendar has strange events", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which Job ID or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/desk/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the property brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, a contact, privacy or fair housing rule was broken, or a possible emergency was missed | A message sent without approval, a job request to the wrong contractor or someone not on the list, a door or lockbox code in a message, a promise or legal statement sent, a reply to the wrong tenant, duplicates, a possible emergency logged with no owner alert | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No desk checks running, Gmail or Calendar connector gone, sheet can't be opened, no drafts created | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | Missed a request, logged a rent email as a repair, wrong unit, wrong urgency, odd tone, wrong follow-up timing, duplicate rows, costs in the wrong month | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many notifications, messages too long, wants different categories, wants checks every 2 hours | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will be sent.
4. List what was sent (log, Gmail Sent, REVIEW files). **The owner decides** whether to send a correction or apology; draft it for their approval if they want. If a code was shared by mistake, say plainly that the owner may want to change that code now (they do it; you never touch locks, apps or codes).
5. If a possible emergency was missed, tell the owner first and plainly, with the message's time, so they can act.
6. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Calendar connector (can it create events)? Scheduled-tasks tool? Notification tool? Python and `maintenance_tool.py` run (`open` on the sheet)?
- Gmail: search rules find last week's known requests; any repair emails in the inbox not in the sheet (a quick cross-check of the last 3 days); form emails still arriving (if route A).
- Sheet: reachable, not locked, no duplicate Job ID, every open job has a status, no "Not matched to a unit" rows left unexplained.
- Drafts: approved drafts not sent; drafts older than 3 days still waiting.
- Preventive: reminders on the calendar for tasks due in the next 30 days.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The first desk check of each day and the monthly summary run a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors, Gmail or Calendar) and start a new chat.
- Close the maintenance sheet in Excel if it's open (so Claude can write to it).
- Sign in again where asked (they type passwords and codes, never you).
- Plug in / open the laptop / turn off sleep in work hours.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/desk/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, sheet locked, a permission prompt nobody answered, a usage limit.
3. **Could it reach the source?** Run the Gmail search by hand; run `maintenance_tool.py open`; read the calendar.
4. **Was the input different?** A tenant who wrote from a new address, a form email with a different subject, a contractor who replied from their phone's email, a request in another language, a request pasted but not saved to paste-inbox.md.
5. **Is the logic wrong?** Compare one bad result with RULES.md and the brief: missing search rule, wrong default contact, unit spelled differently from the Units tab, wrong urgency rule, wrong follow-up days.
6. **Is the output landing in the right place?** Draft in the right thread, sheet row on the right job, calendar event on the right calendar, right time zone.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief or a TASK file (a new search rule, a new contractor, new urgency rules, new follow-up days), update the scheduled task with the new text, add a line to the change log.
- Redo one draft; fix one sheet row with `update`; add a missed job by hand with `add`.
- Fix a unit spelling (Units tab and the job rows, with the owner's OK).
- Reschedule the desk check into computer-on hours; check every 2 hours for usage limits.
- Re-run setup steps for one part (SETUP Stage 1 for connectors, Stage 2 for the form, Stage 4 for the sheet, Stage 6 for reminders).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Restore the sheet** from a dated backup in the `backups` folder next to it (keep the current file renamed `Maintenance-old-<date>.xlsx`, never delete).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits or connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail, Google Calendar, Google Forms, Apps Script or Google account problems**: Google's help center.
- **A rental platform, property management tool or contractor's system**: that company's help center.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Safety, building, legal or tenancy questions** (is it safe, who pays, notice to enter, deposits, fair housing): emergency services for danger, a qualified contractor for safety, and a lawyer or the local housing authority for legal questions.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, names, emails, addresses, message text and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No drafts today" | task didn't run / no new requests / connector gone | log.md; L2 step 1; HELP.md, "Task didn't run" |
| A request was missed | search rules / form emails stopped / paste not saved | HELP.md, "A request was missed" |
| A possible emergency got no alert | emergency check / notification tool | S1; HELP.md, "No phone notifications"; check M3 ran in the log |
| Rent or booking email logged as a repair | search rules too loose | L3: add the sender to "never repair requests" |
| Wrong contractor drafted | Who does what table / Contacts tab | L3: fix the default; S1 if sent |
| Wrong unit or "Not matched to a unit" | spelling differs from the Units tab | L3: fix the spelling with the owner |
| Follow-up drafted too early or too late | Start tab follow-up days / Last update not set | HELP.md, "Follow-ups at the wrong time" |
| Sheet didn't update | file locked / tool path | HELP.md, "Sheet is locked" |
| No calendar reminders | Calendar tool can't create events / not approved | HELP.md, "Calendar events can't be created" |
| Form requests stopped | script trigger removed or authorization expired | HELP.md, "Form responses aren't reaching Gmail" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | checks too frequent | Every 2 hours, or Max plan |

## Rules for support
- `EMERGENCIES.md` and `safety_rules.md` still apply. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

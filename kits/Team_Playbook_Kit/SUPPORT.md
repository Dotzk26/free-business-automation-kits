# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no task list today", "the SOP is wrong", "a staff member saw a draft", "wrong version in the staff folder", "it wrote a code in the SOP", "error", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the harm first.** Ask (or check): is a wrong document, a draft or private information in front of staff right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which SOP, plan, list or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing reached your staff").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md ("Writing notes" or "Never write") or the team profile.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong or private reached staff or others, or a safety step is wrong in an approved document | A draft or unapproved file in `Staff copies/`; a code, pay or personal detail in a shared file; a wrong safety step in an approved SOP; applicant data in a staff folder | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No task lists drafted, scheduled task gone, playbook folder can't be reached, index won't open | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | Task list missing a duty, wrong SOP linked, wrong version number, still-true check skipped an SOP, wrong language | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | SOPs too long, too many notifications, wants weekly not daily, wants a different format | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. **Tell the owner what to remove** and where: "Please move [file] out of Staff copies now" (at Level 3, Claude moves it to `Archive/` itself; never deletes). If a wrong or private text went into a group chat, the owner deletes or corrects it in the app; draft a correction for their OK if they want one.
4. For a **wrong safety step:** mark the SOP "Withdrawn, under review" in the index, draft a short correction the owner can send ("Please don't use SOP-03 until tomorrow; ask [manager]"), and fix it with the owner from their safety source.
5. After the cause is fixed, sharing restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: scheduled-tasks tool? Notification tool? Drive connector (if used)? Calendar connector (if used)? Word route: `.venv` and `doc_tool.py` work?
- Playbook: folder reachable; index opens; every Approved row has a file; no Draft files in `Staff copies/`; no codes or personal details in Approved files (quick search for "code", "PIN", "password", digits that look like codes).
- Reviews: drafts waiting more than 14 days; SOPs past their next review; open "[owner to confirm]" in safety steps.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The monthly check (TASK-2) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors) and start a new chat.
- Close the index or an SOP in Word or Excel if it's open (so Claude can write to it).
- Check Google Drive for desktop is running and signed in (its icon in the taskbar or menu bar).
- Sign in again where asked (they type passwords and codes, never you).
- Plug in / open the laptop / turn off sleep at task time.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: Drive folder offline, a file open in Word or Excel, a permission prompt nobody answered, a usage limit.
3. **Could it reach the sources?** Open the team profile, `tomorrow.md`, the index, the calendar (if used).
4. **Was the input different?** Notes written in the wrong file or for the wrong date, a renamed SOP, a new role not in the profile, a moved Drive folder.
5. **Is the logic wrong?** Compare one bad result with RULES.md and the team profile: missing recurring duty, wrong day, wrong review cycle, unclear writing note.
6. **Is the output landing in the right place?** Right folder, right file name and version, right date and time zone.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the team profile or a TASK file (a new duty, a new writing note, a new time), update the scheduled task with the new text, add a line to the change log.
- Redo one SOP, list or plan; fix one index row; restore a version from `Archive/`.
- Reschedule a task into computer-on hours; switch the task list to weekly for usage limits.
- Re-run setup steps for one part (SETUP Stage 1 for the playbook home, Stage 2 for inputs and sharing, Stage 6 for scheduling).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sharing to Level 2.
- **Rebuild the index** from the files in the playbook folder (keep the old one renamed `Playbook Index-old-<date>`, never delete).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` and the playbook.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep. The playbook folder stays as it is.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits or connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Google Drive, Google Drive for desktop, Calendar or Google account problems**: Google's help center.
- **Word or Excel problems**: Microsoft's help center.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Legal, HR, hiring law or safety law questions**: a local adviser, lawyer or the relevant authority.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, staff names, applicant details and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No task list today" | task didn't run / computer off | log.md; L2 step 1; HELP.md, "Task didn't run" |
| A duty is missing from the list | team profile recurring duties / notes in the wrong file | L3: add the duty; HELP.md, "My notes didn't show up" |
| A draft ended up where staff can see it | sharing level / wrong folder | S1; then HELP.md, "Staff saw a draft" |
| A code or private detail in a document | never-write list not applied | S1 if shared; add to "Never write"; L3 |
| SOP sounds wrong or too long | writing notes | L3: add owner corrections to RULES.md |
| Wrong safety step | source not used | S1 if approved; fix from the owner's safety source |
| Index won't update | file open in Excel / Drive offline | HELP.md, "Index or SOP is locked" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | runs too frequent | weekly task list, or Max plan |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move to `Archive/` or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

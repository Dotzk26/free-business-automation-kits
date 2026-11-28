# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no folder for Rosa", "it didn't notice the signed quote", "error", "the welcome sounds wrong", "it sent the wrong thing", "wrong link", "wrong kickoff time", "she already sent that", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which client or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/onboarding/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the onboarding brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, or a privacy or contact rule was broken | An email or invite sent without approval, a wrong link or wrong terms sentence sent, a reminder for items the client already sent (sent), an email to the wrong client, a folder shared with the wrong person, sensitive details in an email or the tracker, a burst of duplicates | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No checks running, Gmail, Calendar or Drive connector gone, tracker can't be opened, no folders or drafts created | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | Missed a signed quote, started a client who didn't say yes, folder in the wrong place or wrong name, item not marked received, wrong kickoff times, check-in on the wrong day | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Welcome too long, too many notifications, wants different subfolders, wants checks twice a day | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will be sent.
4. List what was sent (log, Gmail Sent, Messages log in the tracker, REVIEW files). **The owner decides** whether to send a correction or apology; draft it for their approval if they want. If a folder was shared wrongly, show the owner how to remove that person in Drive's Share window (they click).
5. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Calendar connector? Drive connector (and can it still create folders, if that's the route)? Scheduled-tasks tool? Notification tool? Tracker route works (`onboard_tool.py status`)?
- Gmail: the yes-sender rules still find last month's known yeses; any signed or accepted emails in the last 3 days not in the tracker.
- Drive: the parent folder and the folder template still exist; every active client has a folder link.
- Tracker: reachable, not locked, no duplicate Client ID, no intake item without a client.
- Drafts: approved drafts not sent; drafts older than 3 days still waiting.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths and form links still work.
The weekly check (TASK-2) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors, Gmail, Calendar or Drive) and start a new chat.
- Close the tracker in Excel if it's open (so Claude can write to it).
- Sign in again where asked (they type passwords and codes, never you).
- Plug in / open the laptop / turn off sleep in work hours.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/onboarding/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, tracker locked, Drive folder missing, a permission prompt nobody answered, a usage limit.
3. **Could it reach the source?** Run the Gmail search by hand; read the calendar; list the Drive parent folder; open the tracker.
4. **Was the input different?** A new e-sign or quote tool sender, a client who replied from a different address, form notifications switched off, a client who uploaded to the wrong folder, an answer in another language.
5. **Is the logic wrong?** Compare one bad result with RULES.md and the brief: missing yes-sender, missing intake item, wrong reminder gap, wrong check-in base date, unclear voice note.
6. **Is the output landing in the right place?** Draft in the right thread, folder under the right parent with the right name, tracker row on the right client, right time zone for kickoff times.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief, an intake checklist or a TASK file (a new yes-sender, a new checklist item, new work hours, slower reminders), update the scheduled task with the new text, add a line to the change log.
- Redo one draft; fix one tracker row with `onboard_tool.py`; add a missed client by hand; make a missing folder (with the owner's OK).
- Reschedule the check into computer-on hours; check less often for usage limits.
- Re-run setup steps for one part (SETUP Stage 1 for connectors, Stage 4 for the folder template or intake, Stage 5 for the tracker).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Rebuild the tracker** from the log and the client folders (keep the old file renamed `onboarding-tracker-old-<date>`, never delete).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits, connectors or the Chrome extension not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail, Google Calendar, Drive, Forms or Google account problems** (sending limits, storage full, account locked): Google's help center.
- **An e-sign, quote, invoicing or booking tool changed or stopped sending emails**: that tool's help center.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Contracts, legal or privacy questions**: a lawyer or the relevant authority.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, client names, emails, message text and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No folder for Rosa" | yes not seen / folder route / Drive tool | HELP.md, "No client folder was made" |
| A signed quote was missed | yes-sender rules / different mailbox | HELP.md, "A yes was missed" |
| Started a client who didn't say yes | sender rule too loose | L3: move that sender to "ask first"; owner skips the item |
| Welcome sounds wrong | brief voice notes | L3: add the owner's approved welcome to RULES.md |
| Wrong link or terms sentence in a draft | brief outdated / not followed | S1 if sent; update the brief; L3 |
| Wrong kickoff times | calendar, work hours, buffer, time zone | HELP.md, "Wrong kickoff times" |
| Reminder for something already sent | item not matched | S1 if sent; HELP.md, "Client already sent it but got a reminder" |
| Check-in on the wrong day | start or kickoff date missing or wrong | HELP.md, "Check-in date looks wrong" |
| Tracker didn't update | file locked / tool path | HELP.md, "Tracker is locked" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Stopped at a login or code page | site logged out | L1 sign in again |
| Usage limit messages | checks too frequent | Twice a day, or Max plan |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

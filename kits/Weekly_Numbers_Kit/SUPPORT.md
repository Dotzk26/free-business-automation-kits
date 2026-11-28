# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no report this Monday", "the sales number looks off", "it says not available but I dropped the file", "the chart is empty", "error", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): did anything go to someone it shouldn't, or did private details land in a report or sheet? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? Which week? Which number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, your data is safe").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** re-run the fixed part once (for example "do last week again") and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/numbers/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the numbers brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something went out or got exposed, or a money rule was broken | A report emailed to someone (Claude never sends; check whether a draft was sent by mistake), customer names or card digits in a report or sheet, the sheet shared publicly, Claude acting inside a money app | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No Monday run, sheet can't be opened, every number blank, connectors gone | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but a result is wrong | Sales total doesn't match the app, a week counted twice, refunds counted as sales, inquiries count too high, wrong week dates, chart shows zeros | Diagnose the logic (L2), fix rules (L3), redo the week |
| **S4 Annoyance** | Works, but could be better | Report too long, wants different numbers first, wants Tuesday instead of Monday, notification too early | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused.
4. Show what happened (log, the file or draft, who could see it). **The owner decides** what to do next (for example remove a sharing link themselves, or tell the person). Claude never deletes; if private details are in a report file, Claude moves that file to `my-business/support/quarantine/` and writes a clean copy, with the owner's OK.
5. After the cause is fixed, the owner turns tasks back on one at a time. Sharing drafts (Level 2) go back to Level 1 until the owner asks again.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open at run time; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector (if used)? Calendar connector (if used)? Scheduled-tasks tool? Notification tool? Python venv and openpyxl work?
- Folder: `Inbox/`, `Done/`, `Reports/`, `Backups/` exist; nothing stuck in `Inbox/` older than 8 days; last backup date.
- Sheet: reachable, not locked, formulas still formulas (spot check Weeks column B and the Dashboard), no duplicate week rows, no week missing between the first and the latest.
- Sources: each source in RULES.md produced a number last week, or has a reason.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The weekly run (N7) does a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Drop the missing export in `Inbox/`, then say "do last week again".
- Close the KPI sheet in Excel if it's open (so Claude can write to it).
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors, Gmail or Calendar) and start a new chat.
- Sign in again where asked (they type passwords and codes, never you).
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/numbers/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: sheet locked, connector disconnected, a huge export, a usage limit.
3. **Were the inputs there?** Files in `Inbox/` with last week's dates? Email report arrived? Connector answering?
4. **Was the input different?** The app changed its export columns, a new currency, a different date format (day/month vs month/day), a longer date range, a "Total" row, a new refund type.
5. **Is the logic wrong?** Compare the bad number with RULES.md: wrong column, wrong sale definition, wrong week boundaries or time zone, Gmail rule too loose, calendar rule counting personal events.
6. **Is the output landing in the right place?** Right row (the right Monday), right column, right sheet file (not an old copy).
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md (column mapping, sale definition, search rule, calendar rule), update the TASK file and the scheduled task, add a line to the change log.
- Redo one week (backup first, then update that week's row in place).
- Fix one cell the owner points to; write the reason in "Sources and gaps".
- Move the run time to when the computer is really on.
- Re-run setup steps for one part (SETUP Stage 1 for the folder and sheet, Stage 2 for a source).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log.
- **Restore the sheet** from `Backups/` (keep the broken one renamed `Weekly_Numbers-broken-<date>.xlsx`, never delete).
- **Rebuild the sheet** from the template and the weekly logs and kept exports in `Done/` (old file renamed, never deleted).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits, connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail, Google Calendar, Google Drive or Google account problems**: Google's help center.
- **A sales, shop, booking or ads app changed or broke its export**: that app's help center.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Money questions** (is this profit, what to do about a drop, tax): their accountant.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, customer details, amounts the owner doesn't want shared and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No report this Monday" | task didn't run / computer off / usage limit | log.md; L2 step 1; HELP.md, "Task didn't run" |
| "Not available" but the file was dropped | wrong folder / file dropped after the run / name pattern | HELP.md, "Export not found"; "do last week again" |
| Sales doesn't match the app | column, refunds, fees, tax, week boundaries, time zone | HELP.md, "Sales total doesn't match my app" |
| A week counted twice or missing | duplicate exports / wrong Monday | HELP.md, "Week counted twice" |
| Inquiries count looks too high | Gmail rule too loose | L3: tighten the search rule with the owner |
| Bookings count looks wrong | wrong calendar / personal events / cancelled events | HELP.md, "Bookings count is wrong" |
| Chart shows zeros or nothing | formulas typed over / Google Sheets view | HELP.md, "Charts look empty" |
| Sheet didn't update | file locked / wrong copy | HELP.md, "KPI sheet is locked" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | huge exports / many sources | HELP.md, "Usage limit messages" |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no logging in to money apps "to get the number").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never fill a missing number to make a report look complete.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

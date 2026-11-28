# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no drafts today", "it didn't catch a lead", "error", "the reply sounds wrong", "it sent the wrong thing", "wrong price", "wrong time offered", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which lead or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/leads/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the business brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, or a contact or privacy rule was broken | A message sent without approval, a wrong price or promise sent, a follow-up after "stop", a message to someone who never contacted the business, a reply to the wrong person, a burst of duplicates, private details in a message | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No lead checks running, Gmail or Calendar connector gone, sheet can't be opened, no drafts created | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | Missed an inquiry, logged a newsletter as a lead, odd tone, wrong times offered, duplicate rows, follow-up drafted too early | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many notifications, replies too long, wants different statuses, wants checks every 2 hours | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will be sent.
4. List what was sent (log, Gmail Sent, REVIEW files). **The owner decides** whether to send a correction or apology; draft it for their approval if they want. Mark anyone who was contacted wrongly as Do not contact unless the owner says otherwise.
5. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Calendar connector? Scheduled-tasks tool? Notification tool? Sheet editing route works?
- Gmail: search rules find last week's known leads; any inquiries in the inbox not in the sheet (a quick cross-check of the last 3 days).
- Sheet: reachable, not locked, no duplicate Lead #, every open lead has a next step.
- Drafts: approved drafts not sent; drafts older than 3 days still waiting.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The weekly check (TASK-2) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors, Gmail or Calendar) and start a new chat.
- Close the lead sheet in Excel if it's open (so Claude can write to it).
- Sign in again where asked (they type passwords and codes, never you).
- Plug in / open the laptop / turn off sleep in work hours.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/leads/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, sheet locked, a permission prompt nobody answered, a usage limit.
3. **Could it reach the source?** Run the Gmail search by hand; read the calendar; open the sheet.
4. **Was the input different?** A new form sender, a booking site that changed its email format, a lead who wrote from a different address, a reply in another language, an inquiry sent to a different mailbox.
5. **Is the logic wrong?** Compare one bad result with RULES.md and the brief: missing search rule, missing FAQ answer, wrong work hours or buffer, wrong follow-up days, unclear voice note.
6. **Is the output landing in the right place?** Draft in the right thread, sheet row on the right lead, right time zone for offered times.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief or a TASK file (a new search rule, a new FAQ answer, new work hours, slower follow-ups), update the scheduled task with the new text, add a line to the change log.
- Redo one draft; fix one sheet row; add a missed lead by hand.
- Reschedule the lead check into computer-on hours; check every 2 hours for usage limits.
- Re-run setup steps for one part (SETUP Stage 1 for connectors, Stage 2 for a channel, Stage 4 for the sheet).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Rebuild the sheet** from the log (keep the old file renamed `leads-old-<date>`, never delete).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits, connectors or the Chrome extension not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail, Google Calendar or Google account problems** (sending limits, account locked, forwarding not working): Google's help center.
- **A booking site or form tool changed or stopped sending emails**: that tool's help center.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Legal or privacy questions** (email laws, data requests, health privacy): a lawyer or the relevant authority.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, lead names, emails, message text and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No drafts today" | task didn't run / no new leads / connector gone | log.md; L2 step 1; HELP.md, "Task didn't run" |
| A lead was missed | search rules / different mailbox / paste lead not pasted | HELP.md, "A lead was missed"; L3 search rule fix |
| A newsletter or supplier logged as a lead | search rules too loose | L3: add the sender to "never leads" |
| Reply sounds wrong | brief voice notes | L3: add 2 owner-approved replies to RULES.md |
| Wrong price in a draft | price list outdated / not followed | S1 if sent; update the price list; L3 |
| Wrong times offered | calendar choice, work hours, buffer, time zone | HELP.md, "Wrong times offered" |
| Follow-up after the lead replied | reply not matched to the lead | S1 if sent; HELP.md, "Lead replied but still got a follow-up" |
| Sheet didn't update | file locked / sheet route | HELP.md, "Lead sheet is locked" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Stopped at a login or code page | site logged out | L1 sign in again |
| Usage limit messages | checks too frequent | Every 2 hours, or Max plan |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

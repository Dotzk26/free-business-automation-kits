# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no REVIEW today", "error", "it reminded someone who already paid", "wrong amount", "a reminder went to the wrong client", "the sheet didn't update", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which invoice or client? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/getpaid/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the brief, or suggest a habit (e.g. "tell me 'paid' the same day").

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong reached a client, or a rule about money, threats, privacy or stop requests was broken | A reminder sent without approval, sent to the wrong client, wrong amount or invoice number sent, a reminder to someone who asked to stop, a burst of duplicate emails, a fee that wasn't in the brief, anything that sounds like a threat, client details sent to another client | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No REVIEW for days, daily check didn't run, Gmail connector not working, sheet can't be opened or saved | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | Invoices missed or duplicated in the sheet, wrong due dates, reminder planned for a paid invoice (caught before sending), tone off, wrong time zone | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many flags, wants softer wording, different summary day, notification too long | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Make sure no draft is waiting to be sent by a task: note any Gmail drafts the kit created today (don't delete them; tell the owner where they are).
3. Tell the owner in one line what was paused and that nothing else will be sent.
4. List exactly what was sent (Reminders log, Gmail Sent, log.md): to whom, when, what. **The owner decides** whether to follow up with that client and what to say. Claude may draft an apology or correction only if the owner asks, and it goes through the REVIEW like any other email. Never send a correction on your own.
5. After the cause is fixed, sending restarts at **Level 2** (Gmail drafts, the owner sends), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector working (a test search of Sent mail)? Drive connector or synced Drive folder? Scheduled-tasks tool? Notification tool?
- Sheet: file or link reachable; not locked by Excel; last save time; Balance and Summary formulas intact; rows on Check, Payment reported or On hold for more than 7 days.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
- Logs: last REVIEW date; any approval that was found but not acted on; any send that failed.
The weekly summary (TASK-3) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect the Gmail or Drive connector (Settings, Connectors) and start a new chat. The owner signs in themselves.
- Close the invoices sheet in Excel so Claude can save it.
- Open Google Drive for desktop and check it says "up to date".
- Plug in / open the laptop / turn off sleep at task times.
- Turn a paused task back on. Update the Claude app.
- Tell Claude which invoices were paid since the last run.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/getpaid/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line. Typical: Gmail connector disconnected, sheet locked, a sign-in page, a permission prompt nobody answered.
3. **Could it reach the source?** Run the Gmail search from RULES.md by hand; open the sheet; list the Exports folder.
4. **Was the input different?** A new invoice email format, invoices sent from a different address, a PDF that's a scan, a new export layout, a different currency or date format.
5. **Is the logic wrong?** Compare one bad result with RULES.md and the brief: wrong ladder days, missing client rule, wrong time zone, a status not updated because the owner didn't say "paid".
6. **Did it go to the right place?** Right recipient, right thread, right sending address, right time window.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief or a TASK file (Gmail search words, ladder days, OK hours, client rules), update the scheduled task with the new text, add a line to the change log.
- Fix rows in the sheet with the owner (after a backup): duplicates marked, wrong due dates corrected from the invoice, statuses set.
- Re-map the columns of a changed export.
- Reschedule tasks into computer-on hours.
- Re-run setup steps for one part (SETUP Stage 1 for Gmail and Drive, SHEET_SETUP.md for the sheet, Stage 4 for the brief).
- Install or repair Python or `openpyxl` (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Restore the sheet** from `my-business/backups/` (rename the current one to `Invoices-broken-<date>.xlsx`, never delete).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits or connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail or Google Drive problems** (account locked, sending limits, storage full): Google's help center.
- **Invoicing tool exports** (can't find the export, wrong data in it): that tool's help center.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **A client dispute, late fees, interest, collections or anything legal**: check local rules and your contract, and speak to an accountant or lawyer where you are. The kit won't advise on these.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, client names, email addresses, amounts and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No REVIEW today" | nothing due (normal) / task didn't run / stopped early | log.md; L2 step 1; HELP.md, "Task didn't run" |
| Reminder planned for a paid invoice | owner didn't mark it paid / payment not reported | S1 if sent; mark Paid; HELP.md, "Reminded someone who already paid" |
| New invoices not picked up | different subject words / different address / PDF only | HELP.md, "Gmail connector isn't finding invoices" |
| Duplicate rows | invoice number format changed / export re-imported | L3: mark duplicates; tighten matching in RULES.md |
| Wrong due date | missing on the invoice / terms estimated | fix from the invoice; note client terms in the brief |
| Sheet didn't save | open in Excel / Drive sync paused | HELP.md, "The sheet won't save" |
| Reminder sent at the wrong time | time zone / OK hours | L2 step 6; HELP.md, "Wrong send time" |
| Client says "stop" but got another email | P7 missed the reply | S1; HELP.md, "A stop request was missed" |
| Tone too strong or too soft | brief voice notes | L3: add 2 owner-approved reminders to RULES.md |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Stopped at a login or code page | connector logged out | L1 reconnect (owner signs in) |
| Email asks to change bank details | possible fraud | Flag only; owner checks with the client by phone |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

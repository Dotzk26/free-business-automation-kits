# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "it didn't run", "may mali", "di gumana", "error", "why didn't I get my report", "it sent the wrong thing", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent, posted or changed wrongly right now? If yes → **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which automation? Any error text or screenshot? (Screenshots help; they can paste or drop them in `my-business/support/`.)
3. **Set the severity** (S1–S4 below) and say it in plain words ("This is a small issue, your data is safe").
4. **Work up the support levels** (L0 → L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in the automation's log.md / change log.
7. **Prevent:** if it could happen again, add a line to the automation's RULES.md or suggest a habit (e.g. keep the laptop open at 9 AM).

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something is going to people or money is involved, or data could be lost | Wrong/duplicate messages sent to customers, posts published by mistake, a task touching a page it shouldn't, files being overwritten | **Emergency stop** (below), then investigate |
| **S2 Broken** | An automation isn't working at all | Task didn't run, every run fails, can't sign in, connector gone | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong or incomplete | Wrong totals, missed messages, bad categories, drafts in the wrong tone | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many notifications, report too long, slow computer, wants a different time | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app → Scheduled → each task → turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will run.
4. Find what was sent/changed (logs, sent folder, page history) and list it for the owner. **The owner decides** whether to apologize, correct or undo; Claude can draft the correction for approval.
5. After the cause is fixed, the affected automation restarts **one trust level lower**, and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple ✅/⚠️ list:
- Computer: free memory/disk vs. computer profile; Claude app open; sleep settings (ask).
- Claude: plan/usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: scheduled-tasks tool present? Browser tools present? Each needed connector present? Notification tool present?
- Each automation: scheduled task exists and is **enabled**; last run date vs. expected; last log entry OK or failed; TASK file has no leftover placeholders; RULES.md paths still exist (files/folders/sheets).
- Drop folders: anything stuck (old unprocessed files)?
- Backups: do trackers have a backup copy?
The weekly check-in runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
Try the matching one, then re-test:
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Open Chrome with the right profile; make sure the Claude extension is on and signed in.
- Sign in again to the site that logged out (they type passwords/codes, never you).
- Reconnect a connector (Settings → Connectors) and start a new chat.
- Plug in / open the laptop / turn off sleep at task times.
- Close heavy apps if memory is low.
- Turn a paused task back on.
- Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, checking in this order (stop when you find it):
1. **Did it run?** Scheduled task list / run history; the automation's log.md. No run → computer off/asleep, app closed, task disabled, usage limit, permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Look at the run's last log line. Typical: sign-in page/code (stopped on purpose), missing tool (connector/browser not loaded in that run), a file/folder moved or renamed, memory too low, a permission prompt nobody answered.
3. **Could it reach the source?** Test the source by hand: open the page, list the folder, do a harmless connector read. Websites change layout; exports change column names.
4. **Was the input different?** New file type, blurry photo, different currency, new chat format, empty day.
5. **Is the logic wrong?** Compare one wrong result with RULES.md: missing rule, unclear category, wrong threshold, wrong time window, duplicate check not working.
6. **Is the output landing in the right place?** Right sheet/tab, right folder, right channel; not blocked by file in use (Excel open), not over a sheet's limits.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md / TASK file(s) (clearer rule, new category, new path, new time window), update the scheduled task with the new text, add a line to the change log.
- Reschedule into computer-on hours; split a heavy task; lower frequency for usage limits.
- Re-create a missing folder, restore a moved file path, fix a broken tracker formula (after backing up).
- Re-run setup steps for one component (e.g. SETUP Stage 3 for a connector, the bonus setup for the editor).
- Install/repair a helper tool (with a yes; official sources only).
- Re-process a missed period (catch-up run), skipping anything already done.
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** an automation to an earlier RULES/TASK version from its change log, or to report-only mode (Level 1).
- **Rebuild one automation** from its RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works), fresh log section.
- **Restore a tracker** from its backup copy; then re-run catch-up to refill.
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Some problems aren't fixable from here. Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits, connectors or the Chrome extension not working at all** → Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **A website or app (Shopee, Meta, Google, bank) changed or blocked access** → that platform's help; meanwhile switch to an export/drop folder.
- **Their computer** (won't install, crashes, disk full) → a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Legal, tax, payroll or platform-rule questions** → accountant/lawyer/the platform.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer/OS, Claude app version (ask), which tools are present, which automation and its last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, customer names/contacts, money details and anything private before showing it.

## Common symptoms → where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "I didn't get my report" | ran but notification skipped / tool missing / didn't run | Check log.md; HELP.md → "No phone notifications"; L2 step 1 |
| Task didn't run at all | computer asleep/off, app closed, disabled, limits | L1, then HELP.md → "Task didn't run" |
| "Permission denied" when scheduling | safety check | HELP.md → "Scheduling was blocked" |
| Stopped at a login/code page | site logged out | L1 sign in again; consider export |
| Duplicates in tracker | duplicate check / changed file names | L3: tighten the match (date + amount + reference); remove duplicates after backup |
| Missed items | time window / catch-up / source changed | L2 steps 3–5 |
| Wrong numbers | reading/logic | L2 step 5; ask for one example; L3 rule fix |
| Drafts sound wrong | voice notes | L3: add 2 owner-approved examples to RULES.md |
| Chrome actions fail | extension/profile/page changed | HELP.md → "Chrome extension not connecting"; L2 step 3 |
| Connector tools missing | not connected or not loaded in this chat | New chat; reconnect (L1) |
| Computer slow | heavy job / too many tabs | safety_rules computer profile; reschedule (L3) |
| Usage limit messages | too many/too frequent tasks | Lower frequency, combine tasks, or Max plan |
| "Undo what it did" | depends | S1 if sent to people; otherwise L4 rollback/restore |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

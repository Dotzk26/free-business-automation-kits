# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no summary today", "the amount is wrong", "it's counted twice", "my receipts aren't showing", "error", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent, shared or changed wrongly right now? Is the sheet being overwritten? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which receipt, row or month? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue; your sheet is safe").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/books/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the brief, or suggest a habit (e.g. snap receipts the same day).

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something went out or a rule about money, privacy or the owner's data was broken | A pack or email sent without that month's OK, a folder shared, card digits written into the sheet, rows deleted or overwritten, a payment page opened | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No rows added for days, nightly run didn't run, receipts can't be opened, the sheet won't open, Drive not syncing | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | Wrong amounts, wrong dates (day/month swapped), wrong category, wrong payer, duplicates counted, totals don't match | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Summary too long, too many Please check items, wants another category, different time | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will run.
4. List what happened (log, Sent folder if the Gmail connector shows it, sheet backups). **The owner decides** what to do (e.g. tell the accountant to ignore an email, stop sharing a folder). Show them where to click. If rows were damaged, restore from the latest backup in `Books/Backups/` only with their yes (rename the damaged file `...-damaged-<date>.xlsx`, never delete it).
5. If card digits or personal numbers got into a file, remove them from that file with the owner's OK and check the backups too (tell the owner which backup files contain them so they can delete those themselves).
6. After the cause is fixed, R8 restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: on at task times; Claude app open; sleep settings (ask).
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: scheduled-tasks tool? Your file-reading tool opens a receipt image from the synced folder? Drive connector? Gmail connector (if used)? Notification tool?
- Drive: synced `Receipts and Books` folder reachable; Drive for desktop up to date; files in `Receipts Inbox` waiting more than 2 days; Drive storage nearly full?
- Sheet: opens; Monthly Summary still has formulas; no lock file left behind; `pending-rows.csv` empty.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The weekly check (TASK-3, R9) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Open Google Drive for desktop and check it says "up to date"; on the phone, check uploads finished (not "waiting for Wi-Fi").
- Make the `Receipts and Books` folder available offline again.
- Close the sheet on the computer (Excel keeps it locked while open).
- Reconnect a connector (Settings, Connectors) and start a new chat.
- Plug in / open the laptop / turn off sleep at task times.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/books/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line. Typical: no new receipts, Drive not synced, the sheet was open (rows parked in pending-rows.csv), a file that wouldn't open.
3. **Could it reach the receipts?** List `Receipts Inbox` by hand; open one receipt with your file-reading tool.
4. **Was the input different?** A new phone (HEIC), a long or faded receipt, a screenshot, a foreign-currency receipt, a PDF with no text layer, an e-receipt with only an image.
5. **Is the logic wrong?** Compare one bad row with the receipt and RULES.md: date style, missing vendor rule, wrong default payer, two totals, a repeat that should be on the "repeats OK" list.
6. **Is the output landing in the right place?** Right sheet file and year, right tab, the summary formulas intact, the receipt moved to the right month folder.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief or a TASK file (date style, vendor rule, payer default, thresholds), update the scheduled task with the new text, add a line to the change log.
- Correct specific wrong rows the owner names (with their yes for each), and mark them "Corrected <date>" in the reason.
- Re-read one receipt from a better working copy (rotated, converted, smaller).
- Add rows parked in pending-rows.csv.
- Re-create a missing folder, restore a moved path.
- Re-run setup steps for one part (SETUP Stage 1 for Drive, Stage 2 for reading, Stage 4 for the sheet).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or R8 to Level 2.
- **Restore the sheet** from a backup (rename the current one, never delete), then re-add rows from the processed list for the days after the backup.
- **Switch reading route** (A to B, or add C) and redo the 3-receipt test.
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep. The Drive folders and the sheet stay as they are.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits, connectors, or image reading not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Google Drive, Google Sheets or Gmail problems** (sync stuck, storage, Office editing not available): Google's help center.
- **Questions about categories, deductions, tax or how to treat a cost**: the owner's accountant. Always.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the reading route, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, card digits, account numbers, amounts the owner doesn't want shared, customer names and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No summary today" | run didn't happen / no new receipts | log.md; L2 step 1; HELP.md, "Task didn't run" |
| Receipts not picked up | phone upload unfinished / Drive not synced / streaming | HELP.md, "Receipts not showing on the computer" |
| "Can't open image" | HEIC, placeholder file, tool can't view images | READING_SETUP.md, "If images can't be read" |
| Wrong amount | faded print / two totals / photo quality | Please check; photo tips; Route B for that vendor |
| Day and month swapped | date style | L3: date style in RULES.md; fix named rows |
| Counted twice | duplicate check missed it | mark Excluded with the owner; L3 rule |
| Too many duplicates flagged | a repeat purchase | L3: add to "repeats OK" |
| Wrong category or payer | missing vendor rule / default | L3: vendor rule; payer subfolders |
| Totals don't match | text amounts / excluded rows / wrong year file | R9 sanity check; HELP.md, "Totals look wrong" |
| Sheet changes didn't appear on the phone | sync delay / file open in Excel | L1; HELP.md, "Sheet not updating on the phone" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | big catch-up batches | smaller nightly batches |
| "Undo what it added" | depends | L3 for named rows; L4 restore from backup |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move, mark Excluded or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

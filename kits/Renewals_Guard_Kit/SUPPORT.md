# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "a date is wrong", "I didn't get a reminder", "the summary didn't come", "error", "the email draft is wrong", "it missed my insurance", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is a deadline about to be missed because of us, or did something wrong reach a vendor or the calendar? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which row ID or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/guard/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the business brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | A deadline is at risk because of a wrong date, or something wrong went out, or a safety rule was broken | A verified date turns out wrong and the real deadline is days away; a calendar event created without approval; an email that went out with a wrong date or to the wrong person; a full ID or card number written into a file | **Emergency stop** (below), tell the owner the real date at once if known, then investigate |
| **S2 Broken** | The guard isn't working at all | No weekly checks running, Gmail or Drive connector gone, sheet can't be opened, no summary for a month | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but a result is wrong | A document missed, a date misread (not yet relied on), a notice period wrong, duplicate rows, a reminder on the wrong day, a draft with a wrong detail (not sent) | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many reminders, summary too long, wants 90-day reminders for leases, wants a different day | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. If a real deadline is close, say it first, in one line, with the source: "Your liability insurance act-by date is 2027-01-30 per p.3 of the policy, not 2027-03-30. That's in 6 days."
4. List what happened (log, REVIEW files, Reminders log, Gmail Sent if the owner sent a draft). **The owner decides** whether to contact the vendor; draft it for their approval if they want.
5. Fix the row (Verified cleared until they check again), re-verify all rows from the same document, then the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail, Drive and Calendar connectors? Can Calendar create events (or Route B in use)? Scheduled-tasks tool? Notification tool?
- Sheet: reachable, not locked, Today cell is `=TODAY()`, no duplicate IDs, formula columns intact (spot-check row 5 and the last used row), `deadlines_tool.py status` runs.
- Data: rows still unverified (how many, the soonest act-by), Please check items older than 3 weeks, Missing date rows, Overdue rows with no note.
- Reminders: verified rows with act-by in the next 60 days but nothing in the Reminders log.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The weekly check runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors) and start a new chat.
- Close the sheet in Excel (so Claude can write to it).
- Make the `Renewals Guard` folder available offline in Google Drive for desktop.
- Import the latest calendar file (Route B).
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/guard/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, sheet locked, a permission prompt nobody answered, a usage limit.
3. **Could it reach the source?** Run the Gmail search by hand; open the Drive or local folder; open the sheet with `deadlines_tool.py status`.
4. **Was the input different?** A new vendor sender, an insurer that changed its email format, a photo instead of a PDF, a document saved outside the Inbox folder, a new date style.
5. **Is the reading wrong?** Compare the row with the document: two dates on the page, date style, notice in months, a newer document not yet applied.
6. **Is the output landing in the right place?** Right sheet (not an old copy), right calendar, the right row ID in the Reminders log.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Fix a row with `update` (the owner verifies again); add a missed item; add a Please check line.
- Edit RULES.md or a TASK file (a new search rule, a vendor sender, different reminder days), update the scheduled task with the new text, add a line to the change log.
- Prepare reminders again for corrected dates (owner approves; old events stay).
- Re-run one setup stage (Stage 1 connectors, Stage 2 documents, Stage 4 sheet).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Restore the sheet** from the `backups` folder (keep the current file renamed `Deadlines-old-<date>.xlsx`, never delete).
- **Rebuild the sheet** from the template and the old rows (copy input columns only; formulas come from the template).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits or connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail, Google Drive, Google Calendar or Google account problems**: Google's help center.
- **A date the documents don't settle** (which permit, which renewal rule, a disputed notice): the issuer, licensing office, insurer or broker, landlord or vendor.
- **Legal, tax, insurance or compliance questions**: a lawyer, accountant, broker or the relevant authority.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** reference numbers, vendor names if the owner wants, document contents, email text and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "I didn't get a reminder" | row unverified / Route B file not imported / wrong calendar | HELP.md, "Reminders didn't appear" |
| A document was missed | search rules / saved outside the Inbox folder / photo through the Drive connector | L2 step 3 and 4; DOCUMENTS.md |
| Wrong date in the sheet | two dates on the page / date style / owner verified quickly | HELP.md, "A date was read wrong" |
| Notice period looks wrong | months converted, unclear clause | HELP.md, "The notice period looks wrong" |
| Statuses look wrong or #VALUE! | text in a date column / formula overwritten / Today cell changed | HELP.md, "The sheet shows #VALUE!" |
| Sheet didn't update | file locked / old copy | HELP.md, "Sheet is locked" |
| No monthly summary | task didn't run | HELP.md, "Task didn't run" |
| "Permission denied" when scheduling | safety check | HELP.md, "Scheduling was blocked" |
| Stopped at a login or code page | a portal was involved | Stop; the owner looks it up (HELP.md) |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK. Never pay, renew, cancel, send or log in to "make it work".
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

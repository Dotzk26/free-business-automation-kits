# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no drafts today", "a client wasn't told", "wrong price in the notice", "wrong date", "error", "it emailed the wrong person", "a client got a reminder after cancelling", "the notice sounds wrong", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which client or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/price-review/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the business brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, or a contact or privacy rule was broken | A notice sent without approval, a wrong price or wrong date sent, a notice to someone who isn't a current client, another client's price in an email, a reminder after a cancellation, a burst of duplicates, a group email or CC | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No daily checks running, Gmail connector gone, sheet can't be opened, no drafts created | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | A client missing from the notice list, a start date that ignores a contract term, a reply logged as the wrong type, a reminder drafted for an "At risk" client, duplicate rows | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many notifications, notices too long, wants checks once a day, wants a different tone | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will be sent.
4. List what was sent (log, Gmail Sent, REVIEW files). **The owner decides** whether to send a correction or apology; draft it for their approval if they want. A wrong price or date that went out is the owner's call: they may honor it, correct it, or both. Claude never decides.
5. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Scheduled-tasks tool? Notification tool? Python and openpyxl in `my-business/.venv`?
- Sheet: reachable, not locked, no duplicate Client ID and item rows, formula columns intact (grey headers still have formulas), New prices on the Prices tab match `my-business/price-plan.md` exactly.
- Notices: every included client has Notice sent, or is on the "tell in person" list, or is still waiting for the owner's approval; nobody "Notice due" for more than 3 days without the owner knowing.
- Dates: no client whose "New rate starts" is earlier than their notice plus their notice days (the formula prevents it; check nobody typed over it).
- Drafts: approved drafts not sent; drafts older than 3 days still waiting; reminders drafted for anyone Cancelled, Paused, At risk or Reply needed (should be none).
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The daily check runs a short version of L0 once a week (Mondays).

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors, Gmail) and start a new chat.
- Close the sheet in Excel if it's open (so Claude can write to it).
- Sign in again where asked (they type passwords and codes, never you).
- Plug in / open the laptop / turn off sleep in work hours.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/price-review/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, sheet locked, a permission prompt nobody answered, a usage limit.
3. **Could it reach the source?** Open the sheet; read the Gmail threads of the notices; read the paste inbox.
4. **Was the input different?** A client who replied from another address, a reply in another language, a reply to an old invoice thread instead of the notice, a new export with renamed columns.
5. **Is the logic wrong?** Compare one bad result with the sheet rules (`templates/price-sheet-columns.md`), RULES.md, the price plan and the brief: a per-client rate missing, a contract notice day not entered, a grandfather date typed as text, a reply type that should have stopped the reminder.
6. **Is the output landing in the right place?** Draft to the right client and thread, sheet row on the right client and item, the right date format.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief, the reply templates or a TASK file, update the scheduled task with the new text, add a line to the change log.
- Fix one sheet row (a missing contract notice day, a grandfather date, a reply type); add a missed client by hand.
- Redo one draft.
- Reschedule a task into computer-on hours; run the reply check once a day for usage limits.
- Re-run setup steps for one part (SETUP Stage 1 for Gmail, Stage 2 for the data, Stage 6 for the sheet).
**Never change a price in the sheet or the price plan to "fix" something.** Prices change only when the owner decides (SETUP, "After setup").
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Rebuild the sheet** from the price plan, the data files and the log: a fresh copy of the template, keep the old file renamed `Price_Review-old-<date>`, never delete. Notice sent dates, replies, outcomes and notes are copied over first and checked.
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep (always the log of who was told what).

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits or connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail or Google account problems** (sending limits, account locked): Google's help center.
- **The invoicing, booking or field service app's export changed or stopped working**: that app's help center.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Contract, consumer law or tax questions** (notice periods, what a contract allows, how to word a variation): a lawyer, accountant or the relevant authority. Claude doesn't answer these.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, client names, emails, prices, message text and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No drafts today" | task didn't run / nothing due / connector gone | log.md; L2 step 1; HELP.md, "Task didn't run" |
| A client wasn't told | status Needs new rate, Missing info, Tell in person, Check first, Leave out | HELP.md, "A client wasn't told" |
| Wrong price in a notice | per-client rate, list price, price plan mismatch | S1 if sent; HELP.md, "Wrong price in a notice" |
| Wrong start date | contract days missing, grandfather date, notice date | S1 if sent; HELP.md, "Wrong start date" |
| Reminder after a cancellation | outcome not logged before the reminder was sent | S1 if sent; HELP.md, "Reminder to a client who cancelled" |
| Reply logged as the wrong type | reply wording, language | HELP.md, "Reply sorted wrong" |
| Notice sounds wrong | brief voice notes | L3: add 2 owner-approved notices to RULES.md |
| Sheet didn't update | file locked / route | HELP.md, "Sheet is locked" |
| Formulas show errors or text | a formula cell typed over, or a date stored as text | HELP.md, "Formulas broken" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | runs too frequent | Reply check once a day, or Max plan |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- Never change a price, a date or a client's outcome to make a problem go away. Those are the owner's decisions.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no quotes today", "it missed a request", "error", "wrong price", "the total is wrong", "it used an old price", "the quote sounds wrong", "it sent the wrong thing", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? Did a wrong price or wrong terms go to a client? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which quote number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/quotes/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md, the price book or the brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, or a price, contact or privacy rule was broken | A quote sent without approval, a wrong price, total or term sent, a quote to the wrong person, a check-in after "no", private details or another client's quote attached | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No quote checks running, Gmail or Drive connector gone, templates can't be filled, tracker can't be opened | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong (nothing sent yet) | A price not matching the price book, a guessed quantity, a missed request, a supplier email logged as a request, wrong check-in date, odd wording | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many notifications, quotes too long, wants a different layout, wants checks less often | Adjust (L1/L3) |

**A wrong price that was approved but not yet sent is S3**, and the quote goes back to the REVIEW as a new version. A wrong price that reached a client is always S1.

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will be sent.
4. List what was sent (log, Gmail Sent, REVIEW files, quote folders). **The owner decides** whether to send a correction; draft it for their approval if they want (for example a corrected quote marked v2 with a short, honest note). Never promise to honor or cancel a price on the owner's behalf.
5. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Drive connector? Scheduled-tasks tool? Notification tool? `my-business/.venv` with python-docx, openpyxl, pypdf works?
- Price book: has a date; source files still exist; older than 90 days? (ask if prices changed).
- Templates: files in `my-business/templates/` open and still contain all fields from `templates/template-fields.md`.
- Gmail: search rules find last week's known requests; any requests in the inbox not in the tracker (quick cross-check of the last 3 days).
- Tracker: reachable, not locked, no duplicate Quote #, every open quote has a next step.
- Quotes: approved but not sent; drafts older than 3 days still waiting; any quote file still containing a `[` placeholder marked Approved (should never happen).
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The weekly check (TASK-2) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors, Gmail or Google Drive) and start a new chat.
- Close the tracker or a quote file in Excel or Word if it's open (so Claude can write to it).
- Sign in again where asked (they type passwords and codes, never you).
- Plug in / open the laptop / turn off sleep in work hours.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/quotes/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, file locked, a permission prompt nobody answered, a usage limit.
3. **Could it reach the source?** Run the Gmail search by hand; open the price book source file; open the template; open the tracker.
4. **Was the input different?** A new form layout, a quote site that changed its email format, a client who wrote from a different address, a request in another language, units the price book doesn't use (feet vs metres, hours vs days).
5. **Is the logic wrong?** Compare one bad quote line by line with the price book and RULES.md: an item matched to the wrong price, a "starts at" lost, a quantity guessed, tax applied twice, an old price from a past proposal, a package mixed with single items.
6. **Is the output landing in the right place?** Right quote folder, right thread, right tracker row, right quote number, right version.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit the price book (with the owner's yes for each changed line), RULES.md, the brief, a template or a TASK file; update the scheduled task with the new text; add a line to the change log.
- Redo one quote as a new version; fix one tracker row; add a missed request by hand.
- Fix `quote_tool.py` (rounding, tax order, currency format) and re-test it on 3 past quotes.
- Reschedule the quote check into computer-on hours; check less often for usage limits.
- Re-run setup steps for one part (SETUP Stage 1 for connectors, Stage 3 for the price book, Stage 5 for templates and tracker).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** the price book, RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Rebuild the price book** from the owner's source files (keep the old one renamed `price-book-old-<date>.md`).
- **Rebuild the tracker** from the quote folders and log (keep the old file renamed `quotes-old-<date>`, never delete).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits, connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail, Google Drive or Google account problems**: Google's help center.
- **Word, Excel or LibreOffice problems**: that product's help center.
- **A quote site changed or stopped sending emails**: that site's help center.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Legal, tax or contract questions** (terms, warranties, tax on quotes, consumer law): a lawyer, accountant or the relevant authority.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, client names, emails, prices, message text and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No quotes today" | task didn't run / no new requests / connector gone | log.md; L2 step 1; HELP.md, "Task didn't run" |
| A request was missed | search rules / different mailbox / paste request not pasted | HELP.md, "A request was missed" |
| A supplier's quote logged as a client request | search rules too loose | L3: add the sender to "never requests" |
| Wrong price in a quote | price book outdated / wrong item matched / old proposal price used | S1 if sent; HELP.md, "Wrong price in a quote" |
| Total doesn't add up | quote_tool.py / tax / rounding | HELP.md, "Totals or tax look wrong" |
| Placeholder left in a quote | Q4 check skipped | L3; the quote can't be approved until fixed |
| Check-in after the client replied | reply not matched | S1 if sent; HELP.md, "Client replied but still got a check-in" |
| Template broke or lost its layout | template edited / fields renamed | HELP.md, "The template looks wrong" |
| Tracker didn't update | file locked / tracker route | HELP.md, "Tracker is locked" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | checks too frequent, long proposals | Check less often, or Max plan |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels, no "just use a normal price" to make it work).
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

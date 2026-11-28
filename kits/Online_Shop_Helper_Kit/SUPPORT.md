# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The seller has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the seller says anything like: "something's wrong", "no drafts today", "it missed a customer", "error", "the reply sounds wrong", "it sent the wrong thing", "wrong tracking number", "wrong order", "the report numbers look off", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which order or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-shop/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-shop/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-shop/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the shop brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, or a contact or privacy rule was broken | A message sent without approval, a wrong tracking number or another customer's order details sent, a refund or replacement promised, a message to someone who never contacted the shop, a burst of duplicates, an address or phone number in a message | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No shop checks running, Gmail connector gone, exports can't be read, no drafts created | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | Missed a question, logged a newsletter as a customer, odd tone, order not matched, old export used without a flag, report numbers off, wrong low-stock list | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many notifications, replies too long, wants checks less often, wants a different report day | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the seller exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the seller in one line what was paused and that nothing else will be sent.
4. List what was sent (log, Gmail Sent, REVIEW files). **The seller decides** whether to send a correction or apology; draft it for their approval if they want. If a refund or replacement was wrongly promised, the seller decides how to handle it; Claude never issues anything. Mark anyone who was contacted wrongly as Do not contact unless the seller says otherwise.
5. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the seller turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Scheduled-tasks tool? Notification tool?
- Gmail: search rules find last week's known customer questions; any questions in the inbox not in a REVIEW (a quick cross-check of the last 3 days).
- Exports: newest orders, products and inventory files and their dates; mapped columns still present; row counts normal.
- Drafts: approved drafts not sent; drafts older than 3 days still waiting; Needs owner items older than 2 days.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The weekly check (TASK-2) runs a short version of L0 automatically.

### L1: Quick fixes (seller can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect the Gmail connector (Settings, Connectors) and start a new chat.
- Download a fresh export and drop it in `my-shop/exports/`.
- Close an export file that's open in Excel (so Claude can read it).
- Sign in again where asked (they type passwords and codes, never you).
- Plug in / open the laptop / turn off sleep in work hours.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-shop/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, export locked, a permission prompt nobody answered, a usage limit.
3. **Could it reach the source?** Run the Gmail search by hand; open the newest export.
4. **Was the input different?** A new contact form sender, an Etsy email format change, renamed export columns, an export saved without a date, a customer who wrote from a different email than the order, a question in another language.
5. **Is the logic wrong?** Compare one bad result with RULES.md and the brief: missing search rule, missing FAQ answer, wrong processing time, wrong column map, wrong low-stock level or skip list.
6. **Is the output landing in the right place?** Draft in the right thread, REVIEW in today's folder, report in `my-shop/weekly/`.
Tell the seller the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the seller's OK for anything that changes behavior)
- Edit RULES.md, the brief or a TASK file (a new search rule, a new FAQ answer, a new column map, new shipping times), update the scheduled task with the new text, add a line to the change log.
- Redo one draft; redo one weekly report; add a missed question by hand.
- Reschedule the shop check into computer-on hours; check less often for usage limits.
- Re-run setup steps for one part (SETUP Stage 1 for Gmail, Stage 2 for a platform or exports, Stage 3 for the brief).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the seller's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-map the exports** from scratch after a platform change.
- **Re-run setup** from a stage (SETUP.md), keeping `my-shop/` data.
- **Clean start** (last resort): pause all tasks, rename `my-shop/` to `my-shop-old-<date>/` (never delete), run "set me up" again, then copy over what the seller wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the seller the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits, connectors or the Chrome extension not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail or Google account problems** (sending limits, account locked, forwarding not working): Google's help center.
- **The shop platform** (export button gone, wrong data in the export, Etsy notification emails stopped, order or payment problems): that platform's help center.
- **Carrier problems** (lost parcel, tracking not updating): the carrier, by the seller.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Legal, consumer rights, tax, customs or privacy questions**: a lawyer, accountant or the relevant authority.

**Support report** (write to `my-shop/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, customer names, emails, order numbers, addresses, message text and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No drafts today" | task didn't run / no new questions / connector gone | log.md; L2 step 1; HELP.md, "Task didn't run" |
| A customer question was missed | search rules / different mailbox / paste question not pasted | HELP.md, "A customer question was missed" |
| A newsletter or payout email logged as a customer | search rules too loose | L3: add the sender to "never customer questions" |
| Order not found for a "where is my order" | old export / different email / order number missing | HELP.md, "Order not found" |
| Wrong tracking or order in a draft | match rule or column map | S1 if sent; HELP.md, "Wrong order matched" |
| Reply sounds wrong | brief voice notes | L3: add 2 seller-approved replies to RULES.md |
| Wrong policy in a draft | brief outdated | S1 if sent; update the brief from the live policy page |
| Report numbers look off | export date range, columns, currency, refunds column | HELP.md, "Weekly report numbers look wrong" |
| Low-stock list wrong | stock column, skip list, level | HELP.md, "Low-stock list looks wrong" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Stopped at a login or code page | site logged out | L1 sign in again |
| Usage limit messages | checks too frequent | Check less often, or Max plan |

## Rules for support
- All of `safety_rules.md` and `PLATFORM_RULES.md` still apply. Never fix something by giving Claude more power without the seller's clear OK (no raising trust levels, no logging in to a shop admin "just this once").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

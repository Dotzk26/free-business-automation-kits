# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no drafts this week", "a gift is missing", "wrong amount", "error", "the letter sounds wrong", "it sent the wrong thing", "a donor got two thank-yous", "the receipt is wrong", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which gift, donor ID or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-org/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-org/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-org/donors/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the org brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, or a contact, money or privacy rule was broken | An email sent without approval, a wrong amount or name in a sent receipt, a letter to someone who opted out, a letter to the wrong donor, duplicates sent, donor data in a message to someone else, any sign that money or a payment setting was touched | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No gift checks running, Gmail connector gone, sheet can't be opened, exports not read | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | A gift missed or logged twice, wrong fund, a thank-you overdue, wrong donor matched, odd tone, an old impact fact | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Letters too long, wants a different signer, too many notifications, wants checks less often | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will be sent.
4. List what was sent (log, Gmail Sent, REVIEW files). **The owner decides** whether to send a correction or apology; draft it for the approver if they want. A wrong receipt is corrected with a new, clearly marked replacement letter from the approved template, never by editing the old one. Mark anyone who was contacted wrongly as Contact OK "No" unless the owner says otherwise.
5. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Scheduled-tasks tool? Notification tool? Sheet editing route works?
- Imports: files waiting in `my-org/imports/inbox/` older than 3 days; files that failed; last export date per source (warn if a source has no export for over a month).
- Sheet: reachable, not locked, no duplicate Gift #, no "ID not in DONORS", thank-yous overdue, receipts to do.
- Receipts: the "approved by" line exists in RULES.md; receipt numbers have no gaps or repeats (if used).
- Drafts: approved drafts not sent; drafts older than 5 days still waiting.
- Facts: impact facts older than 12 months.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The monthly task (TASK-2) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect Gmail (Settings, Connectors) and start a new chat.
- Close the donor sheet in Excel if it's open (so Claude can write to it).
- Download a fresh export and drop it in the inbox folder.
- Sign in again where asked (they type passwords and codes, never you).
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-org/donors/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, sheet locked, an export with an unexpected format, a usage limit.
3. **Did the gift reach Claude?** Is it in an export in the inbox folder, in Gmail from a saved sender, or in paste-gifts.md? Was the export for the right dates?
4. **Was the input different?** A platform changed its export columns, a new currency, a refund line, a donor using a new email, a gift typed with a nickname.
5. **Is the logic wrong?** Compare one bad result with RULES.md and the brief: column map, duplicate rule, name match, gift type, threshold, thank-you days.
6. **Is the output landing in the right place?** Draft to the right donor, sheet row for the right gift, letter in the right year folder.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief or a TASK file (a new column map, a name match, a new fund, new impact facts), update the scheduled task with the new text, add a line to the change log.
- Redo one draft; fix one sheet row (amount, fund, donor ID) with the owner's OK; add a missed gift by hand.
- Re-run setup steps for one part (Stage 1 for Gmail, Stage 2 for a source, Stage 4 for the receipt template, Stage 5 for the sheet).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Rebuild the sheet** from the exports in `my-org/imports/done/` and the paste log (keep the old file renamed `donors-old-<date>`, never delete).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-org/` data.
- **Clean start** (last resort): pause all tasks, rename `my-org/` to `my-org-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits or connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail or Google account problems** (sending limits, account locked): Google's help center.
- **PayPal, Stripe, a giving platform or the bank** (missing payments, export problems, refunds, disputes): that company's own help center. Claude never contacts them or logs in.
- **What a receipt must say, tax questions, charity registration**: their accountant, or their tax office's guidance for charities.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Legal or privacy questions** (data requests, consent rules): a lawyer or the relevant authority.

**Support report** (write to `my-org/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, donor names, emails, amounts and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No drafts this week" | no new export / task didn't run / connector gone | L0 imports; log.md; HELP.md, "Task didn't run" |
| A gift is missing | not in the export / wrong dates / paste not typed / refund filtered | HELP.md, "A gift is missing" |
| A gift logged twice | export overlap, email plus export not matched | HELP.md, "Duplicate gifts" |
| Wrong donor matched | name match rule | L3: add the match to RULES.md, fix the row |
| Letter sounds wrong | brief voice notes | L3: add 2 approved letters to RULES.md |
| Wrong amount in a draft | column map (gross vs net, currency) | S1 if sent; L3 column map |
| Receipts not drafted | no "approved by" line / gift below threshold / Receipt by None | HELP.md, "No receipts are being drafted" |
| Thank-yous overdue | checks too rare / approver away | Check more often; add a second approver |
| Sheet didn't update | file locked / sheet route | HELP.md, "Donor sheet is locked" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | big exports, checks too frequent | Check less often, smaller exports |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work"), and never by logging in to a payment or bank site.
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

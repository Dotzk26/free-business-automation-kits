# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no drafts today", "it didn't see Maria's file", "wrong document marked", "error", "the reminder sounds wrong", "it sent the wrong thing", "a client got a reminder after sending everything", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now, or is client data somewhere it shouldn't be? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which client or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`. Ask them to crop out client details.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/chaser/log.md`. Client references only.
7. **Prevent:** if it could happen again, add a line to RULES.md, the brief or a checklist, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, or a privacy or contact rule was broken | An email sent without approval, a reminder to the wrong client, one client's document names in another client's email, a reminder after "stop", document contents or ID numbers copied into the tracker, a log or a draft, a folder shared wrongly | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No checks running, Gmail or Drive connector gone, tracker can't be opened, no drafts created | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | A file not seen, a file marked Received for the wrong item, a reminder listing something already received, wrong reminder date, odd tone | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many notifications, reminders too long, wants a different gap, wants checks once a day | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will be sent.
4. List what happened (log, Gmail Sent, REVIEW files, the tracker rows). **The owner decides** what to do next: a correction or apology to the client (draft it for their approval if they want), and whether it's a privacy incident they must handle under their own rules (for example GDPR or the PH Data Privacy Act have breach rules; the owner checks with their adviser or regulator). Never contact anyone about it on your own.
5. If client data was copied where it shouldn't be (tracker, logs, a draft): show the owner exactly where; the owner removes it (Claude never deletes; it can prepare a cleaned copy for the owner to swap in).
6. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Drive connector? Scheduled-tasks tool? Notification tool? Tracker route works (`chaser_tool.py status` runs)?
- Tracker: reachable, not locked, no duplicate Client IDs, no items with an unknown client (`items_with_unknown_client` in status), no Items rows with an empty Status for more than a day.
- Privacy spot check: the last 20 Items rows and the To confirm tab hold names, periods and file names only (no amounts or long numbers).
- Drafts: approved drafts not sent; drafts older than 3 days still waiting; To confirm items older than 3 days.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The weekly summary (TASK-2) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors, Gmail or Google Drive) and start a new chat.
- Close the tracker in Excel if it's open (so Claude can write to it).
- Sign in again where asked (they type passwords and codes, never you).
- Plug in / open the laptop / turn off sleep in work hours.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/chaser/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, tracker locked, a usage limit.
3. **Could it reach the source?** List the client's Drive folder by hand; run the Gmail search by hand; open the tracker.
4. **Was the input different?** A client sent from another address, a spouse sent it, a portal changed its notification email, the file went to another folder, a photo instead of a PDF, a password-protected PDF.
5. **Is the logic wrong?** Compare one bad result with RULES.md and the checklist: missing matching word, the period not recognised, two items with similar names, wrong reminder gap on the client row.
6. **Is the output landing in the right place?** Draft in the right thread, to the right client; tracker row on the right client and item; the right time zone.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, a checklist or a TASK file (a new matching word, a co-client address, a portal sender, a slower gap), update the scheduled task with the new text, add a line to the change log.
- Fix one Items row or client row with `chaser_tool.py` (owner's words where needed); redo one draft.
- Reschedule the check into computer-on hours; check once a day for usage limits.
- Re-run setup steps for one part (SETUP Stage 1 for connectors, Stage 2 for intake, Stage 4 for the tracker).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Restore the tracker** from `backups/` (keep the current file renamed `Chaser-old-<date>`, never delete).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits or connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail, Google Drive or Google account problems** (sharing, storage full, account locked): Google's help center.
- **Their client portal** (notifications stopped, sync broken): the portal company's support.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Privacy, confidentiality or professional rules** (what they may do with client data, breach duties): their professional body, regulator or a lawyer.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, client names, emails, file names and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No drafts today" | task didn't run / no reminders due / connector gone | log.md; L2 step 1; `chaser_tool.py status` (is anyone Reminder due?) |
| A file wasn't seen | different folder / sender / image / portal | HELP.md, "A file wasn't seen" |
| Marked Received for the wrong item | matching words too loose | S3; owner fixes the item with Claude; L3 tighten RULES.md |
| A reminder listed something already sent | file arrived after the draft / not matched | S1 if sent; HELP.md, "Reminder listed a document the client already sent" |
| Reminder after the client sent everything | To confirm items not answered / client row not updated | S1 if sent; C4; check status before sending (C7 step 4) |
| Wrong reminder dates | gap or maximum on the client row; First request sent missing | HELP.md, "Reminder dates look wrong" |
| Tracker didn't update | file locked / tool error | HELP.md, "Tracker is locked" |
| "Permission denied" when scheduling | safety check | HELP.md, "Scheduling was blocked" |
| Numbers or contents in the tracker | privacy rule broken | S1; owner removes them; L3 |
| Usage limit messages | checks too frequent, many clients | Once a day, or Max plan |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work", no asking the owner to share folders more widely).
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

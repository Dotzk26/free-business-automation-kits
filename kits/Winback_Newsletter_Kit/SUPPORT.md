# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no newsletter this month", "the export won't read", "wrong people in the segment", "someone got an email after unsubscribing", "it emailed the wrong person", "wrong offer", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which REVIEW number or segment? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the business brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, or a consent or privacy rule was broken | An email to someone on the do-not-email list or who unsubscribed, a Gmail email sent without approval, a wrong offer or price sent, a list sent with visible addresses (CC instead of separate emails), a segment file or draft that included Excluded people, customer data shared outside the owner's tools | **Emergency stop** (below), then investigate |
| **S2 Broken** | The routine isn't working at all | No tasks running, export can't be read, Python missing, material folder unreachable, Gmail connector gone (route B) | Diagnose (L2), aim to fix this week |
| **S3 Wrong** | It runs but the result is wrong | Wrong people in a segment, wrong lapse dates, duplicates, a fact in the newsletter that isn't in the brief, odd tone, photo picked that the owner didn't want | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Emails too long, wants a different layout, wants fewer segments, notifications at bad times | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. If a campaign is scheduled in the owner's newsletter app and it's wrong, tell the owner **right away** to pause or unschedule it in the app themselves (Claude never logs in).
3. Close every browser tab Claude opened.
4. Tell the owner in one line what was paused and that nothing else will be sent.
5. List what was sent (log, Gmail Sent, REVIEW and APPROVAL files, what the owner says they sent from the app). **The owner decides** whether to send a correction or apology; draft it for their approval if they want. Anyone emailed wrongly goes on the do-not-email list unless the owner says otherwise. If customer data went somewhere it shouldn't, tell the owner honestly; local privacy rules may require them to act (CONSENT.md, L5).
6. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; free disk; Python and the `.venv` still work.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: scheduled-tasks tool? Notification tool? Gmail connector (if route B or unsubscribe reading)? Material folder reachable? Photos readable?
- Files: exports folder has this month's export; the working file and do-not-email.csv exist and open; no Do not email person has Email status OK to email; segment files contain no Excluded or Do not email people.
- Drafts: approved items not yet sent; Gmail drafts (route B) for people now on the do-not-email list.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The win-back check (TASK-3) runs a short version of L0 every month.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors) and start a new chat.
- Close the working file in Excel if it's open (so Claude can write to it).
- Re-export the customer list as CSV (some Excel exports have odd formats).
- Make sure Google Drive for desktop is running and the material folder is synced.
- Sign in again where asked (they type passwords and codes, never you).
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: export unreadable, file locked, folder not synced, a permission prompt nobody answered, a usage limit.
3. **Could it reach the source?** Open the newest export, the working file, do-not-email.csv and the material folder by hand.
4. **Was the input different?** A new export format or column names, a different date format (day and month swapped), a new tool, an export of only part of the list, an empty material folder.
5. **Is the logic wrong?** Compare one bad result with RULES.md: column map, lapse windows, visit cycle, consent rule, skip rules, offer dates, voice notes.
6. **Is the output landing in the right place?** Right month folder, right segment file, right merge tag for the app, right time zone.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief or a TASK file (a new column map, new windows, a new offer, a new skip rule), update the scheduled task with the new text, add a line to the change log.
- Redo one draft; rebuild one segment file; fix one customer row; add someone to do-not-email.
- Update `list_tool.py` for a new export format, and test it on the export.
- Re-run setup steps for one part (SETUP Stage 1 for the list, Stage 2 for consent, Stage 4 for sending, Stage 6 for the folder).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Rebuild the working file** from the original exports and do-not-email.csv (keep the old file renamed `customers-old-<date>`, never delete).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete; **copy do-not-email.csv into the new folder first**, opt-outs must never be lost), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits or connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **The newsletter app** (import errors, sending limits, account review, deliverability, the unsubscribe link): that app's help center.
- **Gmail or Google account problems** (sending limits, account locked, Drive sync): Google's help center.
- **The shop, booking or till system's export** (missing columns, export button gone): that tool's help center.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Legal or privacy questions** (can I email these people, a data breach, a data request): a lawyer or the relevant data protection authority.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, customer names, emails, list contents and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No newsletter this month" | task didn't run / empty material folder / month skipped | log.md; L2 step 1; HELP.md, "Task didn't run" |
| Export won't read | format, encoding, Excel file open | HELP.md, "The export won't read" |
| Dates look wrong (people "lapsed" who came last week) | day and month swapped / old export | HELP.md, "Dates are wrong" |
| Wrong people in a segment | windows, visit cycle, old export | L3: adjust windows; ask for a fresh export |
| Someone emailed after unsubscribing | opt-out not collected | **S1**; HELP.md, "Someone got an email after unsubscribing" |
| A fact in the newsletter isn't true | not in the brief or material | L3: fix the brief; remind "only facts from the folder" |
| Merge tag showed as code in the email | wrong tag for the app | HELP.md, "The first name shows as code" |
| Photos ignored | Drive connector skips images / folder not synced | HELP.md, "Claude can't see my photos" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | very large list read in the chat | use list_tool.py; Max plan for very large lists |

## Rules for support
- All of `safety_rules.md` and `CONSENT.md` still apply. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead. **Never lose the do-not-email list.**
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no updates this week", "it used the wrong photo", "there's a face in the PDF", "it said the wrong date", "it sent the wrong thing", "the photos won't open", "error", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which job or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md, the brief or the job card, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, or a facts, photo or privacy rule was broken | An update sent without approval, a wrong date or cost sent, a face or house number sent without consent, an update sent to the wrong client, a burst of duplicates, a code or private detail in a photo | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | Weekly run didn't happen, photos won't open, synced folder missing, Gmail connector gone, Job Sheet can't be opened, PDF tool fails | Diagnose (L2), aim to fix before the update day |
| **S3 Wrong** | It runs but the result is wrong | Poor photo picks, a note misread, a job skipped, an old photo reused, wrong language, update too long, decision not logged | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many notifications, wants 4 photos not 6, different subject line, wants the run earlier | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will be sent.
4. List what was sent (log, Gmail Sent, REVIEW files). **The owner decides** whether to send a correction or apology; draft it for their approval if they want. If a photo with a face or private detail went out, say so plainly; the owner decides how to handle it with the client.
5. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk (photos and working copies take space).
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Drive connector (if used for notes)? Scheduled-tasks tool? Notification tool? Venv Python with pillow, reportlab and openpyxl?
- Drive: synced folder path exists; Drive for desktop running and signed in; latest photos on the phone also appear on the computer (ask for a test upload if unsure); `Job Updates` available offline.
- Photos: one recent photo opens as a local file; `photo_check.py` runs.
- Job Sheet: reachable, not locked, formulas showing values, every Active job has a job card.
- Drafts: approved updates not sent; updates older than 3 days still waiting.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The monthly task (TASK-2) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Open Google Drive for desktop and check it's signed in and syncing (its icon in the taskbar or menu bar); pause and resume sync.
- Reconnect a connector (Settings, Connectors, Gmail or Drive) and start a new chat.
- Close the Job Sheet in Excel if it's open (so Claude can write to it).
- Sign in again where asked (they type passwords and codes, never you).
- Plug in / open the laptop / turn off sleep at the run time.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: synced folder offline, a photo that wouldn't open, Job Sheet locked, a usage limit.
3. **Could it reach the photos?** List the job's `Photos/` folder; compare with what the owner sees on the phone. Missing files: upload not finished, wrong folder, wrong Google account, stream mode placeholders (PHOTO_READING.md).
4. **Could it read the notes?** Notes file or Site notes Doc readable? An audio note instead of text?
5. **Is the logic wrong?** Compare one bad result with RULES.md, the brief and the job card: missing photo note, consent not recorded, wrong update language, last-sent date wrong in the Job Sheet (so old photos were reused), a fact taken from a photo instead of a note.
6. **Is the output landing in the right place?** Draft to the right client, PDF in the right job's `Updates/`, Job Sheet row on the right job.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief, a job card or a TASK file (a photo preference, a consent record, a new update day), update the scheduled task with the new text, add a line to the change log.
- Redo one update (new picks, new text, new PDF); fix one Job Sheet row; add a missed job by hand.
- Re-run the 3-photo test (PHOTO_READING.md) after any change to phones, accounts or Drive settings.
- Reschedule the weekly run into computer-on hours.
- Install or repair a helper (venv packages, pillow-heif for HEIC) with a yes; official sources only.
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES, job card or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Rebuild the Job Sheet** from the log and update files (keep the old file renamed `Job_Sheet-old-<date>`, never delete), starting from `templates/Job_Sheet_TEMPLATE.xlsx`.
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits, connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Google Drive for desktop, Gmail or Google account problems** (sync stuck, storage full, account locked, sending limits): Google's help center.
- **The phone** (camera settings, the Drive app won't upload): the phone maker's or Google's help pages.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Legal, privacy, contract or insurance questions** (photo consent rules, disputes): a lawyer or the relevant authority.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, client names, emails, photos, addresses and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No updates this week" | task didn't run / no new photos or notes / Next update due not reached | log.md; L2 step 1; HELP.md, "Task didn't run" |
| Photos won't open | not synced yet / HEIC / stream placeholder / image reading off | PHOTO_READING.md, "If images can't be read" |
| Photos on the phone but not seen | wrong folder or account, upload not finished | HELP.md, "Photos are on the phone but Claude doesn't see them" |
| Old photos reused | Last update sent missing in the Job Sheet | L3: fix the Updates row; HELP.md, "Old photos in a new update" |
| A face or house number in a draft | P3 missed it / consent recorded wrongly | S1 if sent; L3: photo note in RULES.md, check the job card |
| Wrong date or fact in a draft | fact taken from an old note or a photo | S1 if sent; L3: facts rules, check the facts file |
| PDF missing or too big | venv / reportlab / too many photos | HELP.md, "PDF problems" |
| Gmail draft without the PDF | Gmail tool can't attach | HELP.md, "The PDF isn't attached" |
| Job Sheet didn't update | file locked / formulas overwritten | HELP.md, "Job Sheet is locked" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | too many photos per run | HELP.md, "Usage limits" |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move copies or back up instead. Never touch the owner's original photos.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

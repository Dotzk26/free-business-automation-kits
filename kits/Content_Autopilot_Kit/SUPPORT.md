# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no REVIEW today", "di gumana", "may mali", "error", "the reel looks bad", "it posted the wrong thing", "wrong time", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being posted or scheduled wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which post or day? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was posted").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/content/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the brand brief, or suggest a habit (e.g. upload before 9 PM).

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong is going public, or a rule about people, money or music was broken | A post scheduled that wasn't approved, a customer's face posted without consent, a wrong price live, a duplicate burst of posts, other people's music, posts going to the wrong Page | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No REVIEW file, build didn't run, editor won't render, Drive not syncing, can't open Meta Business Suite | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | Bad shots picked, text off-center or cut off, cuts not on the beat, captions off-voice, wrong times, missing hashtags | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many posts, reels too long, wants another font, slow computer, wants a different build time | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will run.
4. List what was posted or scheduled (log, REVIEW files, Meta Business Suite planner). **The owner decides** whether to unschedule, edit, hide or remove a post; you show them where to click in Meta Business Suite. Claude may unschedule a not-yet-published post only if the owner says so for that post. Never delete a published post yourself.
5. After the cause is fixed, scheduling restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: free memory and disk vs. computer profile; Claude app open; sleep settings (ask).
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: scheduled-tasks tool? Drive connector or synced Drive folder? Browser tools? Notification tool?
- Drive: `1 Inbox` reachable; today's dated folder exists; files waiting more than 2 days; `2 Ready` and `3 Used` reachable; Drive storage nearly full?
- Editor: folder exists; `node`, `ffmpeg`, `ffprobe` found; last render OK in the log.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
- Meta Business Suite: can a page be opened (owner logged in)?
The weekly check (TASK-3) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Open Google Drive for desktop and check it says "up to date"; on the phone, check the uploads finished (not "waiting for Wi-Fi").
- Open Chrome with the right profile; make sure the Claude extension is on and signed in.
- Sign in again to Meta Business Suite or the app that logged out (they type passwords and codes, never you).
- Reconnect a connector (Settings, Connectors) and start a new chat.
- Plug in / open the laptop / turn off sleep at task times.
- Close heavy apps if memory is low.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/content/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line. Typical: no new media, Drive not synced, low memory (render skipped on purpose), editor error, a sign-in page, a permission prompt nobody answered.
3. **Could it reach the source?** List `1 Inbox` by hand; open one file with ffprobe; open Meta Business Suite.
4. **Was the input different?** Very long videos, a new phone format (HEVC/HEIC, 4K, HDR), sideways videos, screenshots, dark shots, no media at all that day.
5. **Is the logic wrong?** Compare one bad result with RULES.md and the brief: missing rule, unclear voice note, wrong safe zone, wrong time slots, wrong mix.
6. **Is the output landing in the right place?** Right dated folder, right Page in Meta Business Suite, right time zone in the scheduler.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief or a TASK file (clearer voice note, new safe zone numbers, new time slots, fewer reels), update the scheduled task with the new text, add a line to the change log.
- Re-render one reel or remake one card; convert a problem file format with ffmpeg (on a copy).
- Reschedule the build into computer-on hours; lower the number of reels for usage limits.
- Re-create a missing folder, restore a moved path.
- Re-run setup steps for one part (SETUP Stage 1 for Drive, EDITOR_SETUP.md for the editor, Stage 4 for a platform).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop scheduling to Level 2.
- **Reinstall the editor** (rename the old folder to `free247editor-old-<date>`, never delete, then EDITOR_SETUP.md).
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits, connectors or the Chrome extension not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Meta, TikTok, Google or YouTube blocked, restricted or changed something** (page restricted, music muted, scheduler changed): that platform's help center. Meanwhile, the owner posts from `2 Ready/` by phone.
- **The editor software itself has a bug**: its public GitHub page (issues), by the owner if they want.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Legal or platform-rule questions** (music rights, consent, ads rules): a lawyer or the platform.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, customer names, faces, contacts and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No REVIEW today" | build didn't run / no new media / stopped early | log.md; L2 step 1; HELP.md, "Task didn't run" |
| Uploads not picked up | phone upload unfinished / Drive not synced | HELP.md, "Uploads not showing on the computer" |
| Reel not made | low memory (skipped on purpose) / editor error / Light profile | log.md; HELP.md, "Render failed or very slow" |
| Text cut off or off-center | safe zone / font size | HELP.md, "Text cut off or not centered"; L3 RULES fix |
| Weak or blurry shots used | C2 checks too loose | L3: stricter C2 rules; add an example to RULES.md |
| Captions sound wrong | brand brief voice notes | L3: add 2 owner-approved captions to the brief |
| Wrong price in a caption | price list outdated / not followed | S1 if live; update the price list; L3 |
| Posted at the wrong time | time zone in scheduler / RULES | L2 step 6; HELP.md, "Wrong post time" |
| Reel music muted after posting | music not licensed for that account | S1 if many; HELP.md, "Music muted or removed" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Stopped at a login or code page | site logged out | L1 sign in again |
| Computer slow at night | renders / tabs | safety_rules computer profile; fewer reels (L3) |
| Usage limit messages | too many reels | Fewer reels, shorter reels, or Max plan |
| "Undo what it posted" | depends | S1; owner decides; L4 rollback |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

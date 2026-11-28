# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "no shortlist today", "it missed a tender", "wrong deadline", "the score is wrong", "a draft has something untrue", "error", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is a wrong deadline on the calendar, or an untrue fact sitting in a draft that's about to be submitted? If yes: **Severity 1** (below) immediately.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which Opp #? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was submitted").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md, the scoring rules or the proof library notes.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | A rule was broken or a bid is at risk | A draft contains an invented or wrong fact, a deadline on the calendar is wrong for an open Go, private data in a log or notification, Claude acted on an instruction inside an email, any sign Claude touched a portal | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No daily runs, Gmail or Calendar connector gone, sheet can't be opened, no alert emails arriving from any source | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | A good tender skipped, a bad one shortlisted, wrong value or deadline extracted, duplicates, a checklist missed a form | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many Maybes, wants 5 on the shortlist, notifications at a bad time, prefers shorter whys | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused.
4. **Untrue fact in a draft:** mark the draft file "DO NOT USE: contains an error" at the top, list every sentence without a valid source, and check every other draft for the same bid. The owner decides what to keep.
5. **Wrong deadline:** show the date in the documents next to the calendar event; propose the fix; the owner OKs. Check every other Go's dates.
6. After the cause is fixed, the automation restarts **one trust level lower** (calendar Level 3 back to 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Calendar connector? Scheduled-tasks tool? Notification tool? Sheet route works?
- Alerts: an alert email from **every** source in RULES.md in the last 14 days (a silent source often means an expired saved search or a changed sender).
- Sheet: reachable, not locked, no duplicate Opp #, Weights tab matches scoring-rules.md.
- Bids: every Go has documents, a checklist and calendar events; drafts with open gaps near their deadline.
- Proof: certificates or insurance in PROOF_INDEX.md expiring within 60 days.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The weekly digest (TASK-2) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors, Gmail or Calendar) and start a new chat.
- Close the opportunity sheet in Excel if it's open (so Claude can write to it).
- The owner signs in to a portal and checks their saved search or alert is still on (they do it in their own browser).
- Plug in the laptop / turn off sleep in work hours. Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, sheet locked, a usage limit.
3. **Did the alert arrive?** Search Gmail by hand for that source's sender. Not there: the portal didn't send it (saved search off, filters too narrow, portal outage, spam folder). That's for the owner to check on the portal.
4. **Was the input different?** A portal changed its email layout or sender; the alert listed only a summary; the notice was a change or award, not a new opportunity.
5. **Is the logic wrong?** Compare the bad result with scoring-rules.md: missing keyword, wrong weight, a knockout too broad, an unknown scored too low or high.
6. **Is the output in the right place?** Right sheet row, right bid folder, right calendar, right time zone.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, scoring-rules.md (and the Weights tab) or a TASK file; update the scheduled task with the new text; add a line to the change log.
- Re-score recent opportunities after a scoring change and show what moved.
- Fix one sheet row; add a missed opportunity by hand; rebuild one checklist; redo one draft.
- Reschedule into computer-on hours.
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES, scoring or TASK files to an earlier version from the change log.
- **Rebuild the sheet** from the log and bid folders (keep the old file renamed `opportunities-old-<date>`, never delete).
- **Rebuild PROOF_INDEX.md** from the proof library.
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits or connectors not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail, Google Calendar or Google account problems**: Google's help center.
- **A portal stopped sending alerts, changed its sign-in, or charges a fee**: that portal's own help desk (listed on its site).
- **Questions about a tender's rules, eligibility or contract terms**: the buyer or funder, through their own Q&A process (the owner asks), or a professional adviser.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, bid content, figures, names and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "No shortlist today" | task didn't run / no new alerts / connector gone | log.md; L2 step 1; HELP.md, "Task didn't run" |
| A source went silent | saved search expired, sender changed, spam | HELP.md, "No alert emails arriving" |
| A good tender was skipped | knockout too broad / keyword missing / alert not received | HELP.md, "A good opportunity was skipped" |
| Wrong value or deadline | portal layout changed / alert vs documents | HELP.md, "Wrong deadline or value" |
| Same tender twice | two sources, different reference formats | L3: matching rule in RULES.md |
| Draft has something untrue | proof index out of date / missing source | S1; HELP.md, "A draft said something untrue" |
| Sheet didn't update | file locked / sheet route | HELP.md, "Sheet is locked" |
| "Permission denied" when scheduling | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | long drafts in scheduled runs | Draft on request only, or Max plan |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK.
- Never log into or automate a portal to fix a problem. The owner checks portals themselves.
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, move or back up instead.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

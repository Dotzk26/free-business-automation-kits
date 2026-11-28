# SUPPORT: how Claude troubleshoots (the kit's built-in support desk)

The owner has **no human support for setup or automations**. You are the support desk. Be calm, plain-spoken and thorough. Fix what you can, explain what you can't, and never make things worse.

## When to use this file
Start here whenever the owner says anything like: "something's wrong", "a sign-up is missing", "no reminders today", "two people got the same seat", "the waitlist skipped someone", "wrong time in the email", "someone got an email after saying stop", "error", "help", "stop everything", "check my setup", or when a task's log shows a failure.

## The support flow (every time)
1. **Stop the bleeding first.** Ask (or check): is anything being sent wrongly right now? If yes: **Severity 1** (below) immediately, before diagnosing.
2. **Listen.** One question at a time: What did you expect? What happened instead? When? Which session, sign-up or REVIEW number? Any error text or screenshot? (They can paste screenshots or drop them in `my-business/support/`.)
3. **Set the severity** (S1 to S4 below) and say it in plain words ("This is a small issue, nothing was sent").
4. **Work up the support levels** (L0 to L5) until it's fixed. Don't jump to big repairs if a quick fix works.
5. **Verify:** run the fixed part once (at its trust level) and show the result.
6. **Record** it in `my-business/support/support-log.md` (date, symptom, cause, fix, level reached) and in `my-business/roster/log.md`.
7. **Prevent:** if it could happen again, add a line to RULES.md or the business brief, or suggest a habit.

## Severity (how urgent)
| Severity | Meaning | Examples | First move |
|---|---|---|---|
| **S1 Emergency** | Something wrong went out, or a contact, privacy or children's rule was broken | An email sent without approval, a wrong time or place sent, 2 people told they have the same seat, an email after "stop", an email to a child instead of the parent, health or allergy details in an email, several attendees' addresses visible in one email, a burst of duplicates | **Emergency stop** (below), then investigate |
| **S2 Broken** | The pipeline isn't working at all | No checks running, Gmail connector gone, roster can't be opened, no sign-ups logged for days | Diagnose (L2), aim to fix today |
| **S3 Wrong** | It runs but the result is wrong | A sign-up missed or in the wrong session, a waitlist order wrong, a reminder drafted for the wrong day, a duplicate row, attendance not counted | Diagnose the logic (L2), fix rules (L3) |
| **S4 Annoyance** | Works, but could be better | Too many notifications, emails too long, wants checks more often, wants different reminder days | Adjust (L1/L3) |

### Emergency stop (S1)
1. **Pause every scheduled task** of this kit (scheduled-tasks tool: disable; never delete). If you can't, tell the owner exactly how: Claude app, Scheduled, each task, turn off.
2. Close every browser tab Claude opened.
3. Tell the owner in one line what was paused and that nothing else will be sent.
4. List what was sent (log, Gmail Sent, REVIEW files). **The owner decides** whether to send a correction or apology; draft it for their approval if they want. If 2 people were promised one seat, the owner decides who keeps it (usually the earlier sign-up) and Claude drafts the kind correction for their OK. Mark anyone contacted wrongly as Opt-out unless the owner says otherwise.
5. After the cause is fixed, sending restarts **one trust level lower** (Level 3 back to Level 2), and the owner turns tasks back on one at a time.

## Support levels (work upward)

### L0: Health check (prevention, and the first step for "check my setup")
Run read-only and report a simple OK / Check list:
- Computer: Claude app open; sleep settings (ask); free disk.
- Claude: plan and usage (ask if they've seen limit messages); this folder open in the Code tab.
- Tools: Gmail connector? Calendar connector? Scheduled-tasks tool? Notification tool? Roster editing route works?
- Sources: the Gmail search rules find last week's known sign-ups; any form notifications or booking emails in the last 3 days not in the roster; the form's notification setting still on (ask the owner to check).
- Roster: reachable, not locked, no duplicate Sign-up #, no session over its seats (Booked more than Seats), the Signups tab still in sign-up order (Signed up dates mostly rising), every upcoming session has a start date and seats, every finished session has attendance marked.
- Drafts: approved drafts not sent; drafts older than 2 days still waiting; reminders for tomorrow not approved yet.
- Tasks: each scheduled task exists and is **enabled**; last run vs expected; TASK files have no leftover "[" placeholders; RULES.md paths still exist.
The monthly summary (TASK-3) runs a short version of L0 automatically.

### L1: Quick fixes (owner can do in 2 minutes, with you guiding)
- Restart the Claude app, then reopen this folder and start a **new chat**.
- Reconnect a connector (Settings, Connectors, Gmail or Calendar) and start a new chat.
- Close the roster in Excel if it's open (so Claude can write to it).
- Turn the form's "email notifications for new responses" back on (Responses tab, 3-dot menu).
- Sign in again where asked (they type passwords and codes, never you).
- Plug in / open the laptop / turn off sleep in work hours.
- Turn a paused task back on. Update the Claude app.

### L2: Guided diagnosis (you investigate, read-only)
Find **which layer** broke, in this order (stop when you find it):
1. **Did it run?** Scheduled task run history; `my-business/roster/log.md`. No run: computer off or asleep, app closed, task disabled, usage limit, a permission prompt waiting, or scheduling blocked (HELP.md).
2. **Did it start but stop?** Last log line ("RUNNING" with no "DONE"). Typical: connector disconnected, roster locked, a permission prompt nobody answered, a usage limit.
3. **Could it reach the source?** Run the Gmail search by hand; check the form still sends notifications; open the roster.
4. **Was the input different?** A new form question order, a booking tool that changed its email, a sign-up for a date not on the Sessions tab, a reply in another language, a sign-up sent to a different mailbox.
5. **Is the logic wrong?** Compare one bad result with RULES.md, the Sessions tab and the roster rules (`templates/roster-sheet-columns.md`): rows out of order, a Cancelled date missing, Joined as wrong, seats changed, reminder days, the hold time.
6. **Is the output landing in the right place?** Draft in the right thread, to the right person (the parent for children), roster row on the right session, right time zone.
Tell the owner the cause in one plain sentence before fixing.

### L3: Repair (you fix, with the owner's OK for anything that changes behavior)
- Edit RULES.md, the brief or a TASK file (a new search rule, a new session, new reminder days), update the scheduled task with the new text, add a line to the change log.
- Redo one draft; fix one roster row; add a missed sign-up by hand (at the bottom, with a note of when they really signed up, and ask the owner whether they should jump the queue; never move other rows).
- Reschedule a check into computer-on hours; run the sign-up check less often for usage limits.
- Re-run setup steps for one part (SETUP Stage 1 for connectors, Stage 2 for a source or the form, Stage 5 for the roster).
- Install or repair a helper tool (with a yes; official sources only).
Test once after every repair.

### L4: Reset / rebuild (bigger, only with the owner's clear yes)
- **Roll back** RULES or TASK files to an earlier version from the change log, or drop sending to Level 2.
- **Rebuild the roster** from the log and the sign-up emails (keep the old file renamed `Class_Roster-old-<date>`, never delete), rows in sign-up order.
- **Rebuild a task** from RULES.md: new TASK file, new scheduled task (disable the old one; don't delete until the new one works).
- **Re-run setup** from a stage (SETUP.md), keeping `my-business/` data.
- **Clean start** (last resort): pause all tasks, rename `my-business/` to `my-business-old-<date>/` (never delete), run "set me up" again, then copy over what the owner wants to keep.

### L5: Escalate (when it's outside the kit)
Say so honestly and give the owner the right place, plus a **support report** they can send:
- **Claude app, account, billing, plan limits, connectors or the Chrome extension not working at all**: Anthropic's help center (support.anthropic.com, or "Get help" in the Claude app).
- **Gmail, Google Calendar, Google Forms or Google account problems** (sending limits, account locked, notifications not arriving): Google's help center.
- **A booking, ticket or payment tool changed or stopped sending emails**: that tool's help center.
- **Their computer** (won't install, crashes, disk full): a local technician.
- **Getting the kit files** (missing file, broken download): download the repo again from GitHub (green "Code" button, then "Download ZIP"). There is no paid support; this kit is free.
- **Legal, privacy or child safety questions** (email laws, data requests, safeguarding): a lawyer, the relevant authority, or their safeguarding lead.

**Support report** (write to `my-business/support/report-<date>.md`, show it, let them send it): what they were trying to do, what happened, error text, computer and OS, Claude app version (ask), which tools are present, the last 3 log lines, what you already tried (levels reached). **Remove** passwords, codes, names, emails, message text, anything about children and anything private before showing it.

## Common symptoms and where to look
| Symptom | Likely layer | First fix |
|---|---|---|
| "A sign-up is missing" | form notifications off / search rules / different mailbox / paste sign-up not pasted | HELP.md, "A sign-up was missed" |
| Sign-up in the wrong session | unclear class name or date in the form | HELP.md, "Wrong session" |
| 2 people got the same seat | rows out of order, a seat offered while another offer was open, a hand edit | S1 if sent; HELP.md, "Overbooked" |
| The waitlist skipped someone | sorted Signups tab / a row added out of order | HELP.md, "Waitlist order looks wrong" |
| No reminders today | daily run didn't run / confirmation sent inside the window / tool sends its own | HELP.md, "No reminders were drafted" |
| Wrong time or place in an email | Sessions tab outdated / time zone | S1 if sent; HELP.md, "Wrong time or place" |
| Email after "stop" | stop missed (other language, other thread, said in person) | S1; HELP.md, "Opt-out missed" |
| Thank-yous missing | attendance not marked | HELP.md, "No thank-yous" |
| Roster didn't update | file locked / roster route | HELP.md, "Roster is locked" |
| "Permission denied" when scheduling a task | safety check | HELP.md, "Scheduling was blocked" |
| Usage limit messages | checks too frequent | Fewer sign-up checks, or Max plan |

## Rules for support
- All of `safety_rules.md` still applies. Never fix something by giving Claude more power without the owner's clear OK (no raising trust levels to "make it work").
- Never ask for or type passwords, codes or keys, even to fix a login problem.
- Never delete to fix. Disable, rename, mark Cancelled, move or back up instead.
- Never re-order the Signups tab to fix something: the order is the queue. Add a note and let the owner decide.
- One change at a time, then test. If two fixes fail, step back to L2.
- Be honest: if it's an outside problem (L5), say so early instead of trying ten fixes.

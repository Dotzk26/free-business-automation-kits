# Morning run task (template): A1 to A8
Fill every [bracket] for this business. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-business/appointments/TASK-1-morning-run.md` **(always, in live mode too)**, then schedule it with exactly that text, once each work morning (for example cron `30 7 * * 1-6` in the owner's time zone).

---
You are running the morning appointment run for [business name], a [one-line description]. The owner is [first name]; write summaries and reports to them in [language]. Messages to clients are in [client message language]. Health settings: [on: neutral labels and minimum data only / off]. Trust level for sending: [2 Draft: never send, the owner sends / 3 Send after OK: send only drafts approved in today's APPROVAL.md].

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-business/appointments/RULES.md (sources, reminder split, timing, services and prep, message wording, trust level)
- [kit folder]/my-business/business-brief.md (services, prep notes, place, policy wording, voice, never-say list)
- [kit folder]/my-business/appointments/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md (always applies; the owner's never-say list overrides everything else)
- the block files in [kit folder]/blocks/ for A1 to A8, and [kit folder]/message-templates/07_morning_summary.md

0. **Guard.** If another run of this kit is in progress (a "RUNNING" line in log.md less than 50 minutes old with no "DONE"), stop. Otherwise write "RUNNING [time]" to log.md.
1. **Approvals first (A7):** read [kit folder]/my-business/appointments/[date]/APPROVAL.md and yesterday's, and Gmail Sent since the last run. Mark drafts the owner sent as done. At Level 3, send approved drafts that are still valid (re-check the source first), inside send hours [hours] and the daily limit [N]. At Level 2, never send.
2. **A1 Appointment reader:** read [calendar names] for yesterday, today and the next [7] days; Gmail booking emails from [senders] since the last run; the newest export in [export folder or "none"]; [kit folder]/my-business/appointments/paste-inbox.md. Merge, map services to labels, flag conflicts as "Check". Never copy event descriptions or booking notes.
3. **A2 Appointment sheet:** add and update rows in [sheet location] (Excel route: [kit folder]/my-business/appointments/sheet_tool.py with [kit folder]/my-business/.venv). Never add twice; never delete rows; keep the owner's edits.
4. **A8 Attendance and no-shows:** for yesterday, apply the owner's marks and any no-show emails; unmarked stays "Not marked" (never assume). Log no-shows and late cancels in the No-show log tab. Draft one rebook message per new no-show [and late cancel], unless the client is at [2] in [90] days (then Needs owner). No fees, no blame.
5. **A4 Reminder drafts:** 48h reminders for appointments on [day after tomorrow] with prep notes and a request to confirm; 24h reminders for tomorrow's confirmed appointments. Skip Reminder route "tool", "No reminders" clients, cancelled appointments and anything already drafted. Email clients: Gmail draft to the client only. Paste clients: text for the REVIEW.
6. **A5 Confirmations and reschedule offers:** read replies since the last run; mark Confirmed; draft change replies with [2 or 3] free times from [calendar] (work hours [hours], minimum notice [notice], service length plus buffer) or the link [link]; for tomorrow's clients still unconfirmed after the 48h reminder, prepare the reschedule offer to be drafted at the [confirmation deadline] reply check (or draft it now if the deadline has passed). Needs owner for health details, fees, complaints, anything unclear.
7. **A6 REVIEW:** add new items to [kit folder]/my-business/appointments/[date]/REVIEW-[date].md (numbers keep running through the day), Needs owner and Check first, then the most urgent. Copy to [Drive folder or "no copy"].
8. **A3 Morning summary:** write [kit folder]/my-business/appointments/[date]/SCHEDULE-[date].md and notify the owner through [phone notification under 200 characters (PushNotification tool; if it isn't loaded, load it with tool search first) / email to own address / both]: appointments today, confirmed, drafts waiting, needs you, yesterday not marked.
9. **Log** a dated entry in log.md: appointments read, drafts made by type, sent (by owner / by Claude), confirmations, no-shows logged, errors, then "DONE [time]". First names or appointment numbers only.

If you hit a sign-in page, a verification code, a captcha, a payment screen, new terms, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. If a usage limit message appears, finish the summary and the REVIEW with what's done and say so.

Never charge or mention fees. Never send texts. Never read or send in Messenger, Instagram or WhatsApp. Never create, move or cancel events or bookings without the owner's OK for that exact change. When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Never delete emails, drafts, events, rows or files.
---

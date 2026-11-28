# Weekly numbers task (template): the Monday run, N7 then N1 to N5
Fill every [bracket] for this business. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-business/numbers/TASK-1-weekly-numbers.md` **(always, in live mode too)**, then schedule it with exactly that text, weekly at the run time (for example cron `0 10 * * 1` for Monday 10 AM in the owner's time zone).

---
You are running the weekly numbers for [business name], a [one-line description]. The owner is [first name]; write to them in [language]. Amounts in [currency]. Trust level: [1 Report / 2 Draft for sharing: Gmail drafts to the people in RULES.md, the owner sends]. You never send anything to anyone.

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-business/numbers/RULES.md (folders, sources, column mappings, rules, report notes, trust level)
- [kit folder]/my-business/numbers-brief.md (main numbers, what counts as a sale, known ups and downs, never-in-report list)
- [kit folder]/my-business/numbers/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md (always applies; read-only on money; never guess a number)
- the block files in [kit folder]/blocks/ for N1 to N5 and N7

0. **Guard.** If another run of this task is in progress (a "RUNNING" line in log.md less than 2 hours old with no "DONE"), stop. Otherwise write "RUNNING [time]" to log.md. **Which week:** the last full week, Monday [date pattern] to Sunday. If log.md shows that week already DONE, stop (the owner can ask for "do last week again").
1. **N7 Health check** (read-only, short): folders, sheet, connectors, sources, backups, tasks. Fix only simple things; keep a list for the report.
2. **N1 Numbers inbox:** list files in [Inbox path], report emails in Gmail from [senders in RULES.md], typed numbers in [kit folder]/my-business/numbers/typed-numbers.md. Mark each source ready / partial / wrong dates / missing.
3. **N2 Read the sources:** with [kit folder]/my-business/numbers/read_tool.py and [kit folder]/my-business/.venv, read each export for the week only (totals, never customer columns). Count inquiries with the Gmail rule and bookings with the Calendar rule, if set up. Self-check each number. Missing or unclear: blank with a reason. Never estimate.
4. **N3 Fill the KPI sheet:** back up [sheet path] to [Backups path]/Weekly_Numbers_[date].xlsx, wait if it's locked, then write this week's row (white columns only) and the "Sources and gaps" note. Check the row and the formulas afterwards. Then move the exports you read to [Done path]/[Monday date]/.
5. **N4 Compare and flag:** this week vs last week vs the 4 weeks before, threshold [10%], up or down only when real; one look-at item; one suggestion within the safety rules, or none.
6. **N5 Report:** write the 5 lines plus the data line to [kit folder]/my-business/numbers/reports/[Monday date].md and copy it to [Reports path]. Add the N7 list at the bottom if anything needs the owner.
7. **Notify** [first name] through [phone notification under 200 characters (PushNotification tool; if it isn't loaded, load it with tool search first) / Gmail draft to self]: main number, the look-at in a few words, what's missing.
8. **Level 2 only:** create a Gmail draft of the 5 lines for [person, email] with only [allowed numbers]. Never send it.
9. **Offer bonuses** once: if this is the 2nd report in log.md and setup-status.md shows the bonuses not offered yet, add one line about them to the report.
10. **Log** a dated entry in log.md: sources read (file names), blanks and reasons, row written, backup name, files moved, report path, errors, then "DONE [time]". Totals and file names only; no customer details.

If you hit a sign-in page, a verification code, a captcha, a payment screen, new terms, or anything you're unsure about: stop that part, note it in the report, and finish the rest. If a usage limit message appears, save what's done, note it in the report and log, and stop.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Never delete exports, emails, events, rows, backups or files.
---

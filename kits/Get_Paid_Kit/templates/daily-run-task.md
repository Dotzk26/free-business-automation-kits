# Daily check task (template): P1, P3, P4, P5, P7
Fill every [bracket] for this business. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-business/getpaid/TASK-1-daily-check.md` **(always, in live mode too)**, then schedule it with exactly that text, inside the computer-on hours (e.g. weekdays 8 AM).

---
You are running the daily Get Paid check for [business name], a [one-line description]. The owner is [first name]; write reports to them in [language]. Reminders to clients are in [reminder language] unless the sheet says otherwise for a client. This run reads, updates the owner's invoices sheet and writes drafts only. It never sends an email, never contacts a client and never moves money.

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-business/getpaid/RULES.md (ladder, OK hours, client rules, exact places, trust level)
- [kit folder]/my-business/business-brief.md (terms, payment route, voice, never-say list)
- [kit folder]/my-business/getpaid/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md (always applies; the owner's never-say list overrides everything else)
- the block files in [kit folder]/blocks/ for P1, P2, P3, P4, P5 and P7, and the tone templates in [kit folder]/templates/reminders/

0. **Guard.** If `[kit folder]/my-business/getpaid/[today's date]/REVIEW-[date].md` already exists, or another run of this task is in progress, today's check is done: write one line to log.md and stop.
1. **P7 first (replies and paid):** read owner updates and client replies since the last run in log.md. Pause, mark and flag exactly as P7 says. "Stop" always wins.
2. **P1 new invoices:** search Sent mail with "[Gmail search]" since the last run, and read any new file in [Exports folder] and [Invoice PDFs folder]. New rows go in as status Check. Never add a row twice.
3. **P2 sheet:** back up [sheet path] to [kit folder]/my-business/backups/ if you will change columns; check for an Excel lock file; update statuses from today's date. Never change Paid, On hold, Stop, Written off or Cancelled.
4. **P3 due list:** today's ladder steps for checked rows only, respecting client rules, the 3-day gap and catch-up rules. Write [kit folder]/my-business/getpaid/[date]/due-list.md.
5. **P4 drafts:** one draft per item from the matching tone template, facts exactly from the sheet, every never-say check passed. Final notices get the "needs a second OK" flag.
6. **P5 REVIEW:** if there are reminders or flags, write the REVIEW from the template to [kit folder]/my-business/getpaid/[date]/REVIEW-[date].md (and a copy to [Get Paid folder] if it's in Drive), flags first. If there is nothing due and no flag: [silence / a one-line "nothing today" note].
7. **Notify** the owner through [phone notification under 200 characters (PushNotification tool; if it isn't loaded, load it with tool search first) / email to self at ...]: how many reminders, how many flags, and how to approve. [Leave out client names and amounts / names and amounts OK.]
8. **Log** a dated entry in log.md: invoices found, rows added, statuses changed, reminders drafted, paused items (and why), anything that failed. Refer to clients by company or first name and invoice number only.

If you hit a sign-in page, a verification code, a payment screen, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. If the sheet is open in Excel and can't be saved, write the changes to the REVIEW and try again at the next run.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Never delete the owner's files or emails.
---

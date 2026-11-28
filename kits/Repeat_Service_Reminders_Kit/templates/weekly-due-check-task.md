# Weekly due check task (template): R1 to R6, plus follow-ups
Fill every [bracket] for this business. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-business/service-due/TASK-1-weekly-due-check.md` **(always, in live mode too)**, then schedule it with exactly that text, once a week inside the computer-on hours (for example cron `0 8 * * 1` in the owner's time zone).

---
You are running the weekly due check for [business name], a [one-line description]. The owner is [first name]; write reports to them in [language]. Emails to customers are in [customer email language]. Trust level for sending: [2 Draft: never send, the owner sends / 3 Send after OK: send only drafts approved in the current APPROVAL.md].

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-business/service-due/RULES.md (sheet, sources, timing, open times, email notes, trust level)
- [kit folder]/my-business/business-brief.md (services, intervals, voice, footer, opt-out line, never-say list)
- [kit folder]/my-business/service-due/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md and [kit folder]/EMAIL_RULES.md (always apply; the owner's never-say list overrides everything else)
- the block files in [kit folder]/blocks/ for R1 to R6 and R8
- [kit folder]/message-templates/

0. **Guard.** If another run of this kit's tasks is in progress (a "RUNNING" line in log.md less than 50 minutes old with no "DONE"), stop. Otherwise write "RUNNING [time] weekly" to log.md.
1. **Approvals first (R7):** read the latest APPROVAL.md and Gmail Sent since the last run. Mark drafts the owner sent as done and set Reminder sent or Follow-up sent in the sheet. At Level 3, send approved drafts that are still valid, inside send hours [hours] and the daily limit [N]. At Level 2, never send.
2. **R1 Job history:** new files in [kit folder]/my-business/job-history/ (back up to originals/ first); [Gmail invoice search with the RULES.md rules since the last run / no Gmail source]; "done:" notes in [kit folder]/my-business/service-due/paste-inbox.md. Update last service dates (only if newer), clear Outcome on a new job. Unclear items go to the REVIEW as Check.
3. **R2 Sheet:** update [sheet location] with [kit folder]/my-business/service-due/sheet_tool.py and [kit folder]/my-business/.venv. Never add a row twice, never delete or reorder rows, never type over formula columns, keep the owner's edits.
4. **R3 Due finder:** list Remind now ([remind until] to [remind from] days), Due very soon, Overdue under [lapsed] days [if the owner said yes], and Follow-up due ([follow-up] days). Skip Do not contact, Closed, Booked, Declined, waiting rows, "Check first", open complaints and season rules [rules]. Group by customer. No email: call or text list. Lapsed: owner list only. Spread over days if more than [daily limit].
5. **R4 Open times:** read busy times from [calendar name]; for each customer, 2 free times that fit the job length plus [buffer], inside [work hours], after [minimum notice], near the due date; no time offered to more than 2 customers. Or the booking link [link].
6. **R5 Drafts:** one due email per customer (or one follow-up in the same thread), in the brief's voice, real dates and times only, [price or no price], with the "why you're getting this" line, the opt-out line and the footer. Gmail draft to the customer only, no CC or BCC.
7. **R6 REVIEW:** add items to [kit folder]/my-business/service-due/[date]/REVIEW-[date].md (numbers keep running through the day): Needs owner, Check and opt-outs first; call or text list and Lapsed list at the end. Copy to [Drive folder or "no copy"].
8. **Notify** the owner only if something is new, inside [notification hours], through [phone notification under 200 characters (PushNotification tool; if it isn't loaded, load it with tool search first) / email to self]: how many drafts, how many need them, how to approve.
9. **Log** a dated entry in log.md: jobs imported, rows updated, due list size, drafts made, sent (by owner / by Claude), follow-ups, errors, then "DONE [time]". First names or Customer IDs only.

If you hit a sign-in page, a verification code, a captcha, a payment screen, new terms, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. If a usage limit message appears, finish the REVIEW with what's done and say so.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Never delete emails, drafts, events, rows or files. Never send a text message.
---

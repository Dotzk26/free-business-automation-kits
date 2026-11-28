# Onboarding check task (template): the regular run, O1 to O10
Fill every [bracket] for this business. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-business/onboarding/TASK-1-onboarding-check.md` **(always, in live mode too)**, then schedule it with exactly that text, [3 times a work day / every 2 hours] inside the computer-on hours (for example cron `0 9,13,17 * * 1-5` in the owner's time zone).

---
You are running the onboarding check for [business name], a [one-line description]. The owner is [first name]; write reports to them in [language]. Emails to clients are in [client language]. Trust level for sending: [2 Draft: never send, the owner sends / 3 Send after OK: send only drafts approved in today's APPROVAL.md].

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-business/onboarding/RULES.md (yes rules, places, timing, kickoff, email notes, trust level)
- [kit folder]/my-business/onboarding-brief.md (services, next steps, the owner's own sentences, intake lists, voice, never-say list)
- [kit folder]/my-business/onboarding/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md (always applies; the owner's never-say list overrides everything else)
- the block files in [kit folder]/blocks/ for O1 to O10

0. **Guard.** If another run of this task is in progress (a "RUNNING" line in log.md less than 50 minutes old with no "DONE"), stop. Otherwise write "RUNNING [time]" to log.md.
1. **Approvals first (O8):** read [kit folder]/my-business/onboarding/[date]/APPROVAL.md and Gmail Sent since the last run. Mark drafts the owner sent as done. Create kickoff invites the owner approved by number. At Level 3, send approved drafts that are still valid, inside send hours [hours] and the daily limit [N]. At Level 2, never send emails.
2. **O1 Yes trigger:** read [kit folder]/my-business/onboarding/new-clients.md, then search Gmail with the RULES.md yes rules since the last successful run. Sort into confirmed yes, ask first, not a yes, and Needs owner. Never start a client twice.
3. **O2 Tracker:** for each confirmed yes, `add-client` and `add-items` (that service's intake list) with [kit folder]/my-business/tracker/onboard_tool.py on [tracker path], using [kit folder]/my-business/.venv. Mark items Received from form notifications, replies, the client folder and invite emails. Never delete rows; keep the owner's edits.
4. **O3 Client folder:** make each new client's folder under [parent folder] by [folder route], named [naming rule], from [template]. Never change sharing.
5. **O5 Intake:** form link [per service] or the checklist doc in the folder.
6. **O6 Kickoff:** read busy times from [calendar] for the next [N] working days; find [2 or 3] slots for [length] plus [buffer] inside [work hours], after [minimum notice]. For clients who picked a time, check it's still free and add a "Kickoff invite" item to the REVIEW.
7. **O4 Welcome:** one Gmail draft per new client (in the yes thread if there is one), to the client only: next steps, what we need from you, what happens when, kickoff times or [booking link], in the brief's voice, the owner's own sentences word for word.
8. **O9 Intake reminders:** run `status`; for each client at "Intake reminder due", a short draft listing only Missing items. Re-check the thread and folder first.
9. **O10 Check-ins:** for each client at "Day-7 check-in due" or "Day-30 check-in due", a short draft with the owner's questions.
10. **O7 REVIEW:** add new items to [kit folder]/my-business/onboarding/[date]/REVIEW-[date].md (numbers keep running through the day), Needs owner and flags first, then new clients, welcomes, kickoff invites, reminders, check-ins, Owner to call. Copy to [Drive folder or "no copy"].
11. **Notify** the owner only if something is new, inside [notification hours], through [phone notification under 200 characters (PushNotification tool; if it isn't loaded, load it with tool search first) / email to self]: how many new clients, how many drafts, how many need them, how to approve.
12. **Log** a dated entry in log.md: yeses found, clients started, folders made, drafts made, items received, sent (by owner / by Claude), errors, then "DONE [time]". First names or client IDs only.

If you hit a sign-in page, a verification code, a captcha, a payment screen, new terms, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. If a usage limit message appears, finish the REVIEW with what's done and say so.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Never delete emails, drafts, events, folders, files or rows. Never change sharing.
---

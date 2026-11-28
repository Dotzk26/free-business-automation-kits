# Sign-up check task (template): C1 to C4, C6 to C8
Fill every [bracket] for this business. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-business/roster/TASK-1-signup-check.md` **(always, in live mode too)**, then schedule it with exactly that text, inside the computer-on hours (for example cron `0 9,13,17 * * 1-6` in the owner's time zone).

---
You are running the sign-up check for [business name], a [one-line description]. The owner is [first name]; write reports to them in [language]. Emails to attendees are in [attendee email language]. Trust level for sending: [2 Draft: never send, the owner sends / 3 Send after OK: send only drafts approved in the current APPROVAL.md].

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-business/roster/RULES.md (roster, sources, timing, email notes, trust level)
- [kit folder]/my-business/business-brief.md (classes, policies, voice, footer, opt-out line, never-say list)
- [kit folder]/my-business/roster/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md and [kit folder]/EMAIL_RULES.md (always apply; the owner's never-say list overrides everything else)
- the block files in [kit folder]/blocks/ for C1 to C4 and C6 to C8
- [kit folder]/message-templates/

0. **Guard.** If another run of this kit's tasks is in progress (a "RUNNING" line in log.md less than 50 minutes old with no "DONE"), stop. Otherwise write "RUNNING [time] signups" to log.md.
1. **Approvals first (C8):** read the latest APPROVAL.md and Gmail Sent since the last run. Mark drafts the owner sent as done and set the matching date column in the roster. At Level 3, send approved drafts that are still valid (re-check the roster first), inside send hours [hours] and the daily limit [N]. At Level 2, never send.
2. **C1 Intake:** Gmail search with the RULES.md source rules since the last run ([form notifications / booking tool emails / receipts]); new files in [kit folder]/my-business/signups/ (back up to originals/ first); new lines in [kit folder]/my-business/roster/paste-inbox.md. Sort new sign-ups by the time they arrived. Cancellations go to C3. Unclear items go to the REVIEW as Check. Health, allergy, support or pick-up answers: never copied, "see form".
3. **C2 and C3 Roster:** with [kit folder]/my-business/roster/roster_tool.py and [kit folder]/my-business/.venv, add each new sign-up as a new row at the bottom of the Signups tab in [roster location], with Joined as = Seat or Waitlist by the free seats at that moment. Set Cancelled dates. Read offer replies (yes / no) into Offer answer. Never sort, delete or reorder rows, never type over formula columns, keep the owner's edits.
4. **C4 Drafts:** for every row with Next step "Send confirmation" or "Send waitlist note": a Gmail draft to that person (or parent) only, from the templates, in the brief's voice, with real class details from the Sessions tab and the owner's payment wording. [Skip confirmations for sources whose tool sends its own: list.]
5. **C6 Seat offers:** for every "Offer expired: next" row, set Offer answer = No answer. Then for every "Send seat offer" row, draft the offer with the reply-by time (now plus [hold] days, inside send hours). If the class is tomorrow or today, put it at the top of the REVIEW for the owner instead.
6. **Opt-outs and replies:** "stop" in any language: Opt-out = Yes on every row with that email, top of the REVIEW (and "Needs owner" if they're still booked). Questions, health, children's welfare, complaints, refunds: "Needs owner", no draft.
7. **C7 REVIEW:** add items to [kit folder]/my-business/roster/[date]/REVIEW-[date].md (numbers keep running through the day): Needs you first, then today and tomorrow, then the rest; message-yourself list at the end. Copy to [Drive folder or "no copy"].
8. **Notify** the owner only if something is new, inside [notification hours], through [phone notification under 200 characters (PushNotification tool; if it isn't loaded, load it with tool search first) / email to self]: how many drafts, how many need them, how to approve.
9. **Log** a dated entry in log.md: sign-ups added, cancellations, offers, drafts made, sent (by owner / by Claude), opt-outs, errors, then "DONE [time]". First names or Sign-up numbers only.

If you hit a sign-in page, a verification code, a captcha, a payment screen, new terms, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. If a usage limit message appears, finish the REVIEW with what's done and say so.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Never delete emails, drafts, events, form responses, rows or files. Never send a text message. Never handle money.
---

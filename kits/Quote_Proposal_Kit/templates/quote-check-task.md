# Quote check task (template): the regular run, Q1 to Q8
Fill every [bracket] for this business. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-business/quotes/TASK-1-quote-check.md` **(always, in live mode too)**, then schedule it with exactly that text, inside the computer-on hours (for example cron `0 9,13,17 * * 1-5` in the owner's time zone).

---
You are running the quote check for [business name], a [one-line description]. The owner is [first name]; write reports to them in [language]. Quotes and emails to clients are in [client language]. Trust level for sending: [2 Draft: never send, the owner sends / 3 Send after OK: send only emails approved in today's APPROVAL.md].

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-business/quotes/RULES.md (inbox, search rules, timing, quote rules, email notes, trust level)
- [kit folder]/my-business/price-book.md (the ONLY source of prices, packages, fees, tax wording, deposit and validity; check the "Confirmed by owner" date)
- [kit folder]/my-business/business-brief.md (scope, must-know list, voice, needs owner, never-promise list)
- [kit folder]/my-business/quotes/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md (always applies; the owner's never-promise list overrides everything else)
- the block files in [kit folder]/blocks/ for Q1 and Q3 to Q8

0. **Guard.** If another run of this task is in progress (a "RUNNING" line in log.md less than 50 minutes old with no "DONE"), stop. Otherwise write "RUNNING [time]" to log.md.
1. **Approvals first (Q6):** read [kit folder]/my-business/quotes/[date]/APPROVAL.md and Gmail Sent since the last run. Mark emails the owner sent as done. At Level 3, send approved emails that are still valid (no placeholder, approved version attached or body-only approved), inside send hours [hours] and the daily limit [N]. At Level 2, never send.
2. **Q1 Request inbox:** search Gmail with the RULES.md search rules since the last successful run; read [kit folder]/my-business/quotes/paste-inbox.md and new files in [kit folder]/my-business/quotes/inbox/. Sort into new requests, replies to sent quotes, not requests, unsure, and Needs owner. New requests get the next quote number and a folder.
3. **Q7 Tracker:** add new requests to [tracker location] (Excel route: [kit folder]/my-business/quotes/tracker_tool.py with [kit folder]/my-business/.venv); update replies, acceptances, declines and stops. Never add a request twice; never delete rows; keep the owner's edits.
4. **Q3 Scope and flags:** line items matched to the price book only; `[PRICE NEEDED]` and `[CHECK]` for anything missing; choose quote now / with placeholders / questions first / needs owner.
5. **Q4 Drafts:** fill [quote template / proposal template] with [kit folder]/my-business/quotes/quote_tool.py; totals calculated by the tool and checked a second way; file marked DRAFT; terms only from the owner's text (sample terms keep "TEMPLATE, NOT LEGAL ADVICE"); cover email as a Gmail draft in the client's thread, to the client only. Paste requests: text for the REVIEW. Needs owner: summary only.
6. **Q8 Check-in:** for quotes sent [N] days ago with no reply and no check-in yet, draft one check-in with the easy way out. Never a second check-in. Mark No reply or Expired when due. Skip Accepted, Declined, Superseded, Needs owner, Do not contact.
7. **Q5 REVIEW:** add new items to [kit folder]/my-business/quotes/[date]/REVIEW-[date].md (numbers keep running through the day): Needs owner, then Can't be approved yet, then quotes with flags and math, then check-ins. Copy to [Drive folder or "no copy"].
8. **Notify** the owner only if something is new, inside [notification hours], through [phone notification under 200 characters (PushNotification tool; if it isn't loaded, load it with tool search first) / email to self]: how many quotes, how many need them, how to approve.
9. **Log** a dated entry in log.md: requests found, quotes drafted (numbers and totals), sent (by owner / by Claude), check-ins, declines, errors, then "DONE [time]". First names or quote numbers only.

If you hit a sign-in page, a verification code, a captcha, a payment screen, new terms, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. If the price book's source file changed since the confirmed date, draft nothing new with changed items and ask the owner in the REVIEW. If a usage limit message appears, finish the REVIEW with what's done and say so.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Never delete emails, drafts, files, quotes or rows.
---

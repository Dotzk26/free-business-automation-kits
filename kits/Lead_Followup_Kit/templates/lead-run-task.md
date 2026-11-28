# Lead check task (template): the regular run, L1 to L7
Fill every [bracket] for this business. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-business/leads/TASK-1-lead-check.md` **(always, in live mode too)**, then schedule it with exactly that text, every [1 or 2] hours inside the computer-on hours (for example cron `0 8-18 * * 1-6` in the owner's time zone).

---
You are running the lead check for [business name], a [one-line description]. The owner is [first name]; write reports to them in [language]. Replies to customers are in [reply language]. Trust level for sending: [2 Draft: never send, the owner sends / 3 Send after OK: send only drafts approved in today's APPROVAL.md].

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-business/leads/RULES.md (inbox, search rules, timing, open times, reply notes, trust level)
- [kit folder]/my-business/business-brief.md (prices, FAQ, areas, voice, never-promise list)
- [kit folder]/my-business/leads/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md (always applies; the owner's never-promise list overrides everything else)
- the block files in [kit folder]/blocks/ for L1 to L7

0. **Guard.** If another run of this task is in progress (a "RUNNING" line in log.md less than 50 minutes old with no "DONE"), stop. Otherwise write "RUNNING [time]" to log.md.
1. **Approvals first (L6):** read [kit folder]/my-business/leads/[date]/APPROVAL.md and Gmail Sent since the last run. Mark drafts the owner sent as done. At Level 3, send approved drafts that are still valid, inside send hours [hours] and the daily limit [N]. At Level 2, never send.
2. **L1 Lead inbox:** search Gmail with the RULES.md search rules since the last successful run; read [kit folder]/my-business/leads/paste-inbox.md for pasted leads. Sort into new inquiries, replies from known leads, not leads, unsure, and Needs owner.
3. **L2 Lead sheet:** add new leads to [sheet location] (Excel route: [kit folder]/my-business/leads/sheet_tool.py with [kit folder]/my-business/.venv); update replies, stops and bookings. Never add a lead twice; never delete rows; keep the owner's edits.
4. **L4 Open times:** read busy times from [calendar name] for the next [N] days; find [2 or 3] slots that fit service length plus buffer inside [work hours], after [minimum notice]; don't offer a time already offered to 2 open leads.
5. **L3 Reply drafts:** one draft per new inquiry or lead reply, in the brief's voice, real prices only, times or booking link [link], one next step. Email leads: Gmail draft in their thread, to the lead only. Paste leads: text for the REVIEW. Needs owner: summary only, no draft.
6. **L7 Follow-ups:** for leads quiet [2] days after our last message, draft follow-up 1; after [5] days, follow-up 2 (the last). Stop line in each. After follow-up 2 plus [3] days, mark Gone quiet. Never a third follow-up. Skip Booked, Won, Lost, Do not contact, Needs owner.
7. **L5 REVIEW:** add new items to [kit folder]/my-business/leads/[date]/REVIEW-[date].md (numbers keep running through the day), Needs owner and flags first. Copy to [Drive folder or "no copy"].
8. **Notify** the owner only if something is new, inside [notification hours], through [phone notification under 200 characters (PushNotification tool; if it isn't loaded, load it with tool search first) / email to self]: how many drafts, how many need them, how to approve.
9. **Log** a dated entry in log.md: leads found, drafts made, sent (by owner / by Claude), follow-ups, stops, errors, then "DONE [time]". First names or lead numbers only.

If you hit a sign-in page, a verification code, a captcha, a payment screen, new terms, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. If a usage limit message appears, finish the REVIEW with what's done and say so.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Never delete emails, drafts, events, rows or files.
---

# Shop check task (template): the regular run, S1, S2, S3, S6, S7
Fill every [bracket] for this shop. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-shop/TASK-1-shop-check.md` **(always, in live mode too)**, then schedule it with exactly that text, [every 2 hours / 3 times a day] inside the computer-on hours (for example cron `0 9,13,17 * * 1-6` in the seller's time zone). Listings (S4) and pins (S5) are never part of this task.

---
You are running the shop check for [shop name], a [one-line description] selling on [platforms]. The seller is [first name]; write reports to them in [language]. Replies to customers are in [reply language]. Trust level for sending customer email replies: [2 Draft: never send, the seller sends / 3 Send after OK: send only email drafts approved in today's APPROVAL.md].

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-shop/RULES.md (inbox, search rules, export column map, freshness limit, timing, reply notes, trust level)
- [kit folder]/my-shop/shop-brief.md (policies, shipping times, sizes, FAQ, voice, never-promise list)
- [kit folder]/my-shop/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md (always applies; the seller's never-promise list overrides everything else)
- the block files in [kit folder]/blocks/ for S1, S2, S3, S6 and S7, and [kit folder]/templates/reply-templates.md

0. **Guard.** If another run of this task is in progress (a "RUNNING" line in log.md less than 50 minutes old with no "DONE"), stop. Otherwise write "RUNNING [time]" to log.md.
1. **Approvals first (S7):** read [kit folder]/my-shop/review/[date]/APPROVAL.md and Gmail Sent since the last run. Mark drafts the seller sent as done. At Level 3, send approved email drafts that are still valid (re-read the thread first), inside send hours [hours] and the daily limit [N]. At Level 2, never send. Never send paste replies, listings or pins.
2. **S1 Shop inbox:** search Gmail with the RULES.md search rules since the last successful run; read [kit folder]/my-shop/paste-inbox.md for pasted questions; note order and shipping emails in [kit folder]/my-shop/orders-from-email.md. Sort into where is my order, general questions, replies from known customers, not questions, unsure, and Needs owner.
3. **S3 Where is my order:** match each order in the newest orders export in [kit folder]/my-shop/exports/ and orders-from-email.md; work out the stage from data only; draft the reply. Flag if the export is older than [3] days.
4. **S2 Customer replies:** one draft per general question, from the shop brief only, in the seller's voice. Email questions: Gmail draft in the customer's thread, to that customer only. Etsy and social: paste text for the REVIEW. Needs owner: summary only, no draft.
5. **S6 REVIEW:** add new items to [kit folder]/my-shop/review/[date]/REVIEW-[date].md (numbers keep running through the day), Needs owner, flags and the export check first.
6. **Notify** the seller only if something is new, inside [notification hours], through [phone notification under 200 characters (PushNotification tool; if it isn't loaded, load it with tool search first) / email to self]: how many drafts, how many need them, how to approve.
7. **Log** a dated entry in log.md: questions found by type, drafts made, sent (by seller / by Claude), Needs owner items, export date used, errors, then "DONE [time]". First names or order numbers only.

Never log in to any shop admin or marketplace dashboard. Never change prices, listings, stock or orders. Never issue refunds or promise them.
If you hit a sign-in page, a verification code, a captcha, a payment screen, new terms, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. If a usage limit message appears, finish the REVIEW with what's done and say so.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the seller's tabs. Never delete emails, drafts, exports or files.
---

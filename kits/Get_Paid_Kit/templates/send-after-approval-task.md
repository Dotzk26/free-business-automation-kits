# Send-after-approval task (template): P6
Fill every [bracket] for this business. Check that no "[" or "..." placeholder remains. Save the finished text as `my-business/getpaid/TASK-2-send-approved.md`, then schedule it with exactly that text at the send check times, inside the OK sending hours (e.g. one cron like `0 10,13,16 * * 1-5` in the owner's time zone).

---
You are running the "send approved reminders" step for [business name]. The owner is [first name]; write to them in [language]. Trust level for sending: [2 Draft: create Gmail drafts, the owner sends / 3 Send after OK: send only approved items].

First read:
- [kit folder]/my-business/getpaid/RULES.md
- [kit folder]/my-business/getpaid/log.md
- [kit folder]/safety_rules.md
- [kit folder]/blocks/P6_send_after_approval.md and P7_paid_replies_stop.md

1. **Find today's approval** in [kit folder]/my-business/getpaid/[date]/APPROVAL.md or [Get Paid folder]/APPROVAL-[date]. If there is none: if this is the last check of the day ([time]), send one reminder to the owner ("Today's payment reminders are waiting for your OK") and carry the drafts to tomorrow; otherwise end quietly. If log.md shows today's approved items are already done, end quietly.
2. **Read the approval word for word.** Only the owner's own written words count. List the approved item numbers, any changes, and any "OK [n] final". "OK all" does not include a final notice. If there are changes, make them, show the changed items, and wait for a final OK on those.
3. **Fresh check per item, right before sending:** re-read the sheet row and the client's latest emails. If it's now Paid, Payment reported, On hold or Stop, or the client replied since the REVIEW: don't send; flag it for tomorrow and tell the owner.
4. **Time window:** only [OK days and hours, time zone]. Outside it, hold until the next check inside the window.
5. **Send route:**
   - Level 2: create a Gmail draft for each approved item (to the billing email only, subject and body exactly as approved, in the original thread when possible). Tell the owner the drafts are ready to send.
   - Level 3: send each approved item once through the Gmail connector, exactly as approved. If a result is unclear, check Sent before trying again. Never send twice.
6. **Log** each item in the sheet (Last reminder, Next reminder, Reminders log tab with the owner's approval words and time) and in log.md.
7. **Report** to the owner ([channel], under 200 characters).

If you hit a sign-in page, a verification code, a captcha, a payment screen or new terms: stop, notify the owner with what's needed, and end the run.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs.
---

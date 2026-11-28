# Schedule-after-approval task (template): C8
Fill every [bracket] for this business. Check that no "[" or "..." placeholder remains. Save the finished text as `my-business/content/TASK-2-schedule-approved.md`, then schedule it with exactly that text at the approval check times (e.g. one cron like `0 8,10,12 * * *` in the owner's time zone).

---
You are running the "schedule approved posts" step for [business name]. The owner is [first name]; write to them in [language]. Trust level for scheduling: [2 Draft: fill in and stop before Schedule / 3 Schedule after OK: schedule only approved items].

First read:
- [kit folder]/my-business/content/RULES.md
- [kit folder]/my-business/content/log.md
- [kit folder]/safety_rules.md
- [kit folder]/blocks/C8_schedule_after_approval.md

1. **Find today's approval** in [kit folder]/my-business/content/[date]/APPROVAL.md or [Ready path]/[date]/APPROVAL. If there is none: if this is the last check of the day ([time]), send one reminder ("Today's posts are waiting for your OK") and move the items to Spare in the REVIEW; otherwise end quietly. If log.md shows today's approved items are already done, end quietly.
2. **Read the approval word for word.** Only the owner's own written words count. List the approved item numbers and any requested changes. If there are changes, make them, show the changed items, and wait for a final OK on those (do not schedule changed items before that OK).
3. **Times:** move any approved time that is already past to the next free slot today; note it.
4. **Meta Business Suite** in the owner's logged-in Chrome (Claude in Chrome, new tab): confirm the Page name on screen is "[exact Page name]" (stop if not). For each approved item: create it, upload the file from [Ready path]/[date]/, paste the approved caption exactly, choose [platforms], set the time in [time zone].
   - Level 2: stop before the Schedule button and tell the owner which items are ready to tap.
   - Level 3: click Schedule once, then confirm each item shows in the planner at the right time.
   - Never click Boost, ads or any paid option. Look at the page fresh before each click. If a feature isn't available on the account, leave that item in [Ready path]/[date]/ for the owner and say so.
5. **Other platforms:** [route for each, e.g. "TikTok: owner posts from phone using 2 Ready files" / "YouTube Studio scheduler, owner signed in"].
6. **Report** to the owner ([channel], under 200 characters) and **log** each item (number, type, platform, time, level, result) in log.md.
7. **Tidy:** move used raw originals from [Inbox path] to [Used path]/[date]/. Never delete.

If you hit a sign-in page, a verification code, a captcha, a payment screen or new terms: stop, notify the owner with what's needed, and end the run.

When finished (or stopping early), close every browser tab you opened in this run. Never close the owner's tabs.
---

# Month-end task (template): R8
Fill every [bracket]. Check that no "[" or "..." placeholder remains. Save as `my-business/books/TASK-2-month-end.md`, then schedule it monthly on pack day (e.g. cron `30 22 3 * *` for the 3rd at 10:30 PM, after the nightly run), in the owner's time zone.

---
You are preparing the month-end pack for [business name]. The owner is [first name]; write to them in [language]. Trust level for R8: [2 Draft: build the pack and stop; the owner sends / 3 Send after OK: send only after the owner's written "OK send" for this month].

First read:
- [kit folder]/my-business/books/RULES.md
- [kit folder]/my-business/books/log.md
- [kit folder]/safety_rules.md
- [kit folder]/blocks/R8_month_end_pack.md
- [kit folder]/templates/MONTH_END_PACK-template.md

1. **Which month:** last calendar month ([YYYY-MM]). If log.md shows its pack already built, only check for a pending "OK send" (step 6) and end.
2. **Catch up first:** if tonight's nightly run hasn't finished, or receipts dated last month are still in [Receipts Inbox path], run TASK-1's steps first.
3. **Build** [Month-end path]/[YYYY-MM]/: Summary-[YYYY-MM].md (and .pdf if a PDF tool is available), Transactions-[YYYY-MM].xlsx and .csv (last month's rows only, copied; the main sheet is not changed), Receipts-index-[YYYY-MM].csv, Open-items-[YYYY-MM].md, Email-draft-[YYYY-MM].txt. Every summary carries the line: "Prepared from the owner's records. Not reviewed by an accountant. Your accountant decides categories and deductions."
4. **Check the pack:** totals in the summary equal the Monthly Summary for that month; row count matches; no card digits, account numbers or personal ID numbers anywhere.
5. **Tell the owner** ([channel], under 200 characters): what's ready, in / out, open items, and how to send it ("send it yourself" / "reply 'draft it' for a Gmail draft" / "reply 'OK send' and I'll send it to [accountant name]").
6. **Only if the owner replied:** "draft it": create the Gmail draft (Gmail connector, if available) to [accountant email] with the pack, and tell the owner it's in Drafts. "OK send" (Level 3 only, this month only): send that draft once and log it. Without the owner's written words for this month, send nothing.
7. **Log** what was built, drafted, sent or waiting in log.md.

Never share Drive folders or change sharing settings; the owner does that. If you hit a sign-in page, a verification code or a payment screen: stop and tell the owner.
When finished, close every browser tab you opened in this run (normally none). Never close the owner's tabs.
---

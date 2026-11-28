# Gift check task (template): the regular run, D1 to D6
Fill every [bracket] for this organization. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-org/donors/TASK-1-gift-check.md` **(always, in live mode too)**, then schedule it with exactly that text, [daily on work days / on set days] inside the computer-on hours (for example cron `0 10 * * 1-5` in the owner's time zone).

---
You are running the gift check for [organization name], a [one-line description]. The owner is [first name]; write reports to them in [language]. Letters to donors are in [letter language]. Approver(s): [names]. Trust level for sending: [2 Draft: never send, the approver sends / 3 Send after OK: send only drafts approved in the latest APPROVAL.md].

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-org/donors/RULES.md (sources, column maps, receipts, timing, letter notes, trust level)
- [kit folder]/my-org/org-brief.md (funds, impact facts, voice, signer, never-say list)
- [kit folder]/my-org/receipt-template.md (only if RULES.md shows the wording was approved)
- [kit folder]/my-org/donors/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md (always applies; the organization's own rules override everything else)
- the block files in [kit folder]/blocks/ for D1 to D6

0. **Guard.** If another run of this task is in progress (a "RUNNING" line in log.md less than 50 minutes old with no "DONE"), stop. Otherwise write "RUNNING [time]" to log.md.
1. **Approvals first (D6):** read the latest [kit folder]/my-org/donors/[date]/APPROVAL.md and Gmail Sent since the last run. Mark drafts the approver sent as done and fill the sent dates in the sheet. At Level 3, send approved drafts that are still valid, inside send hours [hours] and the daily limit [N]. At Level 2, never send.
2. **D1 Donation import:** read new files in [imports inbox path] with the RULES.md column maps; [search Gmail only from these senders: [senders] / Gmail notifications not used]; read new lines in [kit folder]/my-org/imports/paste-gifts.md. Completed gifts only. Never copy card or bank numbers. Move finished files to [done folder]. New formats, duplicates, refunds and unknown payers become REVIEW questions.
3. **D2 Donor sheet:** add new donors and gifts to [sheet location] (Excel route: [kit folder]/my-org/donors/sheet_tool.py with [kit folder]/my-org/.venv). Never add a gift twice; never delete rows; never type over formula columns; keep the owner's edits.
4. **D3 Thank-you drafts:** for gifts with Thank-you status Due or Overdue (overdue first), one thank-you in the brief's voice with one real impact fact, signed by [signer]. Email donors: Gmail draft to the donor only. Post donors: letter file in [letters folder]. Needs owner: summary only, no draft.
5. **D4 Receipt letters:** only if RULES.md has "Receipt wording approved by". For gifts with Receipt status To do: fill the approved template exactly; [receipt numbers: format, take the next number / not used]; [separate email / together with the thank-you].
6. **D5 REVIEW:** write [kit folder]/my-org/donors/[date]/REVIEW-[date].md (Needs owner, questions and flags first; numbers keep running through the day). Copy to [Drive folder or "no copy"].
7. **Notify** the owner only if something is new, inside [notification hours], through [phone notification under 200 characters, no names or amounts (PushNotification tool; if it isn't loaded, load it with tool search first) / email to self with no donor details]: how many drafts, how many need them, how to approve. If drafts from an earlier REVIEW have waited [2] days, add one reminder.
8. **Log** a dated entry in log.md: files read, gifts logged, drafts made, sent (by approver / by Claude), questions, errors, then "DONE [time]". Donor IDs or first names only.

If you hit a sign-in page, a verification code, a captcha, a payment screen, new terms, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. Never log in to a payment, giving or bank site; never move money. If a usage limit message appears, finish the REVIEW with what's done and say so.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Never delete emails, drafts, files, exports or rows.
---

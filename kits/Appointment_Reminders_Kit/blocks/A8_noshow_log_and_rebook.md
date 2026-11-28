# Block A8: No-show and late-cancel log, and the rebook message

**What it does:** each morning, asks the owner to mark yesterday's attendance (or reads it from the booking tool's emails), logs every no-show and late cancel in the No-show log, and drafts **one gentle rebook message** for that client: no blame, no fees, an easy way to pick a new time. Repeat no-shows are flagged to the owner, who decides what happens.
**Good for:** keeping clients who slipped up, and seeing the real no-show pattern instead of guessing.
**Starting trust level:** 1 (Report) for the log. 2 (Draft) for the rebook message.

## Ask the owner
1. How will I know who didn't show? (You tell me "no-show 3" or "all attended" after the morning summary; or your booking tool emails a no-show notice; or you mark it in the sheet.)
2. What counts as a late cancel? (Default: cancelled less than 24 hours before.)
3. Rebook message after a no-show: yes (default) or no? When? (Default: the next morning.) After a late cancel: yes or no? (Default yes, with the booking link.)
4. After how many no-shows in 90 days should I stop drafting rebooks and ask you instead? (Default 2.)
5. Should the rebook message mention your policy? (Default no. Claude never mentions fees or money owed.)

## How it runs
1. **Attendance:** for yesterday's appointments still "Booked", "Confirmed" or "Reminder 2 sent", use the owner's marks ("all attended", "no-show 3", "Sam no-show"), the booking tool's no-show emails, or the owner's edits in the sheet. Anything unmarked becomes **Not marked** and is listed in the morning summary. **Never assume a no-show.** Unmarked appointments get no rebook draft.
2. **Late cancels** come from A1 and A5 (a cancellation inside the late window).
3. **Log** each No-show or Late cancel in the No-show log tab: date, Appt #, first name, type, notice given (hours, for late cancels), count in the last 90 days. No reasons unless the owner adds a non-health one.
4. **Rebook draft** (from `message-templates/05_noshow_rebook.md` or `06_late_cancel_rebook.md`): first name; "we missed you yesterday" or "thanks for letting me know"; no blame; 2 free times for the same service or the booking link; the "no reminders" line. 3 to 5 short lines. Email clients: Gmail draft. Paste clients: REVIEW text.
5. **Repeat no-shows:** if the client's count reaches the limit, no rebook draft. "Needs owner: [first name], [N] no-shows in 90 days" in the REVIEW. The owner decides (a call, a deposit through their own booking tool, nothing). Claude doesn't suggest fees.
6. **Rebooked:** when the client books again (A1 sees a new appointment), fill "Rebooked" in the log.
7. One rebook message per no-show or late cancel. No follow-up if they don't answer.

## Test
In setup, log one no-show from the last week (or a TEST row) and draft the rebook message. Ask "Does this sound like you, and kind enough?" Save edits in RULES.md.

## Safety
- No fees, no money owed, no deposit talk, no shaming ("you wasted", "last chance").
- Health settings: no reasons, no health details, neutral service label only.
- Never cancel future appointments or block a client. That's the owner's call.

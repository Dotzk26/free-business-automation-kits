# Block P6: Send after approval

**What it does:** takes only the reminders the owner approved today and gets them out: as Gmail drafts the owner sends (Level 2), or sent by Claude exactly as approved (Level 3). Then it logs each one in the sheet.
**Good for:** the part owners skip most: actually pressing Send.
**Starting trust level:** 2 (Draft). Level 3 only when the owner asks (safety_rules.md, "Moving up"). There is no Level 4.

| Level | What P6 does |
|---|---|
| 2 | Creates each approved reminder as a **Gmail draft** (in the original invoice thread when possible) and tells the owner "3 reminders are in your Gmail Drafts, tap Send". If drafts can't be created, the REVIEW text is ready to copy. |
| 3 | Sends each approved reminder through the Gmail connector, exactly as approved, one at a time, then checks it's in Sent. |

## Ask the owner
1. Which address do reminders go from? (the one the invoices went from)
2. Level 2: are you happy to open Gmail Drafts and tap Send yourself? (Recommended for the first weeks.)
3. Reply in the original invoice email thread when possible? (default: yes)

## How it runs
1. **Check the approval:** read `my-business/getpaid/<date>/APPROVAL.md` (or the APPROVAL note in `Get Paid/`). No approval: stop, nothing is sent. Approval found: list exactly which numbered items are approved, any changes, and any "final" confirmations.
2. **Fresh check right before sending** (for each approved item): re-read the sheet row and the client's latest emails. If the status changed (Paid, Payment reported, On hold, Stop) or the client replied since the REVIEW: **don't send**; move it to tomorrow's flags and tell the owner.
3. **Time window:** only inside the OK sending days and hours. If the window has passed, hold until the next window and say so.
4. **Level 2:** create the Gmail draft (to the billing email only, subject and body exactly as approved, in thread if possible). Tell the owner where the drafts are.
   **Level 3:** send through the Gmail connector, once. Never send twice; if a send result is unclear, check Sent before trying again. Final notices only with "OK [n] final".
5. **Log** each item in the sheet ("Last reminder", "Next reminder", the Reminders log tab with the owner's approval words and the time) and in `my-business/getpaid/log.md`.
6. **Report** to the owner (under 200 characters): "Sent 2 of 3 approved reminders. #3 held: the client replied this morning (see flags)."

## Test
At setup (Stage 5), run once at Level 2 with the owner watching: one approved reminder into Gmail Drafts; the owner taps Send themselves. Check it shows in Sent and in the Reminders log.

## Safety
- Approved items only, exactly as approved. Nothing at all without today's written approval.
- One recipient (the billing email in the sheet). No CC or BCC unless the owner set it for that client in the Clients tab.
- Never attach anything except the owner's own invoice for that client.
- If anything was sent wrongly: tell the owner at once (SUPPORT.md, S1). Claude never sends an "apology" or "correction" email without the owner's OK.

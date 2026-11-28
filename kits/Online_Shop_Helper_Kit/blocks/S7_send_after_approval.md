# Block S7: Send after approval

**What it does:** carries out the seller's approvals. At Level 2 the seller sends; Claude only tracks what was sent. At Level 3 Claude sends exactly the **email** drafts the seller approved, and nothing else.
**Good for:** closing the loop so every question is marked done and nothing is answered twice.
**Starting trust level:** 2 (Draft: the seller sends). Level 3 (Send after OK, customer email replies only) only when the seller asks (safety_rules.md, "Moving up").

## Ask the seller
1. Level 2 (you tap Send) or Level 3 (I press Send on the email drafts you approved)? Start at Level 2.
2. Send hours and daily limit (default 8 AM to 7 PM, 30 messages).

## How it runs
1. **Read approvals:** today's `APPROVAL.md` and Gmail Sent since the last run.
2. **Level 2:** for each draft the seller sent from Gmail, mark the REVIEW item "Sent (by you)". For paste replies, mark "Sent" when the seller says "sent 4". Never send anything.
3. **Level 3 (email replies only):** for each numbered item the seller approved in writing in today's REVIEW:
   - **Re-read the thread first.** If the customer wrote again since the draft was made, don't send; update the draft and ask again.
   - Check the draft hasn't changed since the approval, and the time is inside send hours and under the daily limit.
   - Send exactly the approved text, in the customer's thread, to that customer only. Mark "Sent (by Claude) [time]".
   - Approved with a change ("OK 2 but say Friday")? Make the change, show it, and send only after a final OK on the changed text.
4. **Never send** paste replies (Etsy, social), listing drafts or pin drafts. The seller does those.
5. **Log** each send in `my-shop/log.md` (REVIEW number, first name or order number, time, by whom).

## Test
In setup, at Level 2: the seller taps Send on one approved draft; Claude marks it Sent at the next check.

## Safety
- No approval, no send. Unclear approval ("looks ok?") is not an approval; ask once.
- Never send to anyone other than the customer in that thread. No CC or BCC unless the seller asked.
- Stop at once on "stop everything" (SUPPORT.md emergency stop).

# Block D6: Send after approval

**What it does:** gets only the approved letters out, exactly as approved, then fills the sent dates in the donor sheet and the log.
**Good for:** the step that slips most: actually pressing Send.
**Starting trust level:** 2 (Draft). Level 3 only when the owner asks, after drafts are consistently right (safety_rules.md, "Moving up").

| Level | What D6 does |
|---|---|
| 2 | The approved drafts stay in Gmail Drafts, ready. Claude tells the approver "Drafts 1 and 3 are ready in Gmail, tap Send". The approver sends. Letters by post: the approver prints, signs and posts. |
| 3 | Claude sends the approved Gmail drafts itself (Gmail connector send; the connector may also ask for confirmation, which is fine), one by one, inside the send hours, then checks each one appears in Sent. Letters by post are still printed and posted by a person. |

## Ask the owner
1. Send hours (for example 9 AM to 6 PM, Monday to Friday) and daily limit (default 40).
2. If an approved draft falls outside send hours: wait for the next send hour (default) or tell you?

## How it runs
1. **Check the approval:** read `my-org/donors/<date>/APPROVAL.md`. List exactly which numbered items are approved, by whom, and any changes requested; make the changes first and get a final OK on changed items. No approval from a named approver: nothing is sent. Also read Gmail Sent: drafts the approver sent themselves count as done.
2. **Check each item is still right:** the donor hasn't opted out since the draft was written ("Contact OK" still Yes, or the item is a receipt they chose), the gift wasn't refunded, the draft wasn't changed after approval. If anything changed: don't send, redo the draft, back to the REVIEW.
3. **Level 2:** report which approved drafts are ready to send. **Level 3:** send each approved draft once, exactly as approved, to the donor only, inside send hours and the daily limit. Never send twice. Never send a draft that changed after the approval.
4. **Update** the sheet: "Thank-you sent" and/or "Receipt sent" with the date it appeared in Sent (or the date the approver says a letter was posted); "Receipt #" if used; update the next receipt number in RULES.md.
5. **Log** each item in `my-org/donors/log.md`: number, donor ID, type, level, sent by (approver / Claude), time, result. Short report: "Sent 5 of 5 approved letters. 1 letter waiting to be posted."

## Test
At setup (Stage 5), run once at Level 2: the approver sends one approved draft from Gmail themselves. Check the sheet updates at the next run.

## Safety
- Approved items only, exactly as approved. Nothing without a named approver's written approval.
- Never send to anyone but the donor. No CC, BCC or forwards.
- If something was sent wrong: tell the owner at once (SUPPORT.md, S1). Claude never sends a correction without the approver's OK for that message.

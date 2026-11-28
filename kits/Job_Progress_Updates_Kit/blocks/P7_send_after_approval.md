# Block P7: Send after approval

**What it does:** gets only the approved updates out, exactly as approved, then updates the Job Sheet and the log.
**Good for:** the step that slips most on a busy Friday: actually pressing Send.
**Starting trust level:** 2 (Draft). Level 3 only when the owner asks, after updates are consistently right (safety_rules.md, "Moving up").

| Level | What P7 does |
|---|---|
| 2 | The approved drafts stay in Gmail Drafts, ready. Claude tells the owner "Updates 1 and 3 are ready in Gmail, tap Send" (and "attach the PDF first" if the tool couldn't). The owner sends. Paste updates: the owner sends them in the app. |
| 3 | Claude sends the approved Gmail drafts itself (Gmail connector send; the connector may also ask for confirmation, which is fine), one by one, inside the send hours, then checks each one appears in Sent. Only drafts that already have the PDF attached (or need none) can be sent by Claude. Paste updates are still sent by the owner. |

## Ask the owner
1. Send hours (for example Friday 8 AM to 5 PM) for Level 3.
2. If an approved update falls outside send hours: wait for the next send hour (default) or tell you?

## How it runs
1. **Check the approval:** read `my-business/updates/<date>/APPROVAL.md`. List exactly which numbered items are approved and any changes requested; make the changes first and get a final OK on changed items. No approval: nothing is sent. Also read Gmail Sent: updates the owner sent themselves count as done.
2. **Check each item is still right:** no new note since the draft that changes a fact (for example "tiles delayed again"). If anything changed: don't send, redo the draft, back to the REVIEW.
3. **Level 2:** report which approved drafts are ready to send. **Level 3:** send each approved draft once, exactly as approved, to the client(s) in the job card only, inside send hours. Never send twice. Never send a draft that changed after the approval.
4. **Update** the Job Sheet (P8): Updates row Status "Sent", Sent by, Sent on, Channel.
5. **Log** each item in `my-business/log.md`: number, job ID, type, channel, level, sent by (owner / Claude), time, result. Short report: "Sent 3 of 3 approved updates. 1 WhatsApp update waiting for you (J-102)."

## Test
At setup (Stage 6), run once at Level 2: the owner sends the approved draft from Gmail themselves. Check the Job Sheet updates at the next run.

## Safety
- Approved items only, exactly as approved. Nothing without the owner's written approval.
- Never send to anyone but the client(s) in the job card. No CC, BCC or forwards.
- If something was sent wrong: tell the owner at once (SUPPORT.md, S1). Claude never "recalls" or sends a correction without the owner's OK for that message.

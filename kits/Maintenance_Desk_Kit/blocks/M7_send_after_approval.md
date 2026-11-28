# Block M7: Send after approval

**What it does:** gets only the approved drafts out, exactly as approved, then updates the sheet and the log.
**Good for:** the step owners skip most: actually pressing Send on the job request.
**Starting trust level:** 2 (Draft). Level 3 only when the owner asks, after drafts are consistently right (safety_rules.md, "Moving up").

| Level | What M7 does |
|---|---|
| 2 | The approved drafts stay in Gmail Drafts, ready. Claude tells the owner "Drafts 1 and 3 are ready in Gmail, tap Send" (and "add access details to 3 before sending" when it's a job request). The owner sends. Paste drafts: the owner copies them into the app. |
| 3 | Claude sends the approved Gmail drafts itself (Gmail connector send; the connector may also ask for confirmation, which is fine), one by one, inside the send hours (approved emergency replies at once), then checks each one appears in Sent. Job requests marked "[you add access details when you send]" are **never** sent by Claude; they stay for the owner. Paste drafts are still sent by the owner. |

## Ask the owner
1. Send hours for tenants and guests, and for contractors (for example 8 AM to 8 PM), and the daily limit (default 30).
2. If an approved draft falls outside send hours: wait for the next send hour (default) or tell you?

## How it runs
1. **Check the approval:** read `my-business/desk/<date>/APPROVAL.md`. List exactly which numbered items are approved and any changes requested; make the changes first and get a final OK on changed items. No approval: nothing is sent. Also read Gmail Sent: drafts the owner sent themselves count as done.
2. **Check each item is still right:** re-read the thread. The job wasn't cancelled, fixed or reassigned since the draft was written, and the tenant or contractor hasn't replied with something that changes it. If anything changed: don't send, redo the draft, back to the REVIEW.
3. **Level 2:** report which approved drafts are ready to send. **Level 3:** send each approved draft once, exactly as approved, to the right person only, inside send hours and the daily limit. Never send twice. Never send a draft that changed after the approval.
4. **Update** the sheet with `maintenance_tool.py update`: acknowledgment sent = "Acknowledged"; job request sent = "Job sent" and Job request sent date; follow-up sent = a note "follow-up 1 sent [date]"; "is it fixed?" sent = a note.
5. **Log** each item in `my-business/desk/log.md`: number, Job ID, type, channel, level, sent by (owner / Claude), time, result. Short report: "Sent 3 of 3 approved drafts. 1 WhatsApp message to Mia waiting for you."

## Test
At setup (Stage 5), run once at Level 2: the owner sends one approved draft from Gmail themselves. Check the sheet updates at the next run.

## Safety
- Approved items only, exactly as approved. Nothing without the owner's written approval.
- Never send to anyone but the tenant, guest or approved contact for that job. No CC, BCC or forwards.
- If something was sent wrong: tell the owner at once (SUPPORT.md, S1). Claude never "recalls" or sends a correction without the owner's OK for that message.

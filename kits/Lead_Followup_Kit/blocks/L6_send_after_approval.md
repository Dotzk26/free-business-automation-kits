# Block L6: Send after approval

**What it does:** gets only the approved drafts out, exactly as approved, then updates the sheet and the log.
**Good for:** the step owners skip most: actually pressing Send.
**Starting trust level:** 2 (Draft). Level 3 only when the owner asks, after drafts are consistently right (safety_rules.md, "Moving up").

| Level | What L6 does |
|---|---|
| 2 | The approved drafts stay in Gmail Drafts, ready. Claude tells the owner "Drafts 1 and 3 are ready in Gmail, tap Send". The owner sends. Paste drafts: the owner copies them into the app. |
| 3 | Claude sends the approved Gmail drafts itself (Gmail connector send; the connector may also ask for confirmation, which is fine), one by one, inside the send hours, then checks each one appears in Sent. Paste drafts are still sent by the owner. |

## Ask the owner
1. Send hours (for example 8 AM to 7 PM, Monday to Saturday) and daily limit (default 30).
2. If an approved draft falls outside send hours: wait for the next send hour (default) or tell you?

## How it runs
1. **Check the approval:** read `my-business/leads/<date>/APPROVAL.md`. List exactly which numbered items are approved and any changes requested; make the changes first and get a final OK on changed items. No approval: nothing is sent. Also read Gmail Sent: drafts the owner sent themselves count as done.
2. **Check each item is still right:** the lead hasn't replied, said stop or booked since the draft was written (re-read the thread). The offered times are still free (L4). If anything changed: don't send, redo the draft, back to the REVIEW.
3. **Level 2:** report which approved drafts are ready to send. **Level 3:** send each approved draft once, exactly as approved, to the lead only, inside send hours and the daily limit. Never send twice. Never send a draft that changed after the approval.
4. **Update** the sheet (Replied / Follow-up N sent, Last contact, Next step and Next date from L7) and labels if on (`Leads/Waiting`).
5. **Log** each item in `my-business/leads/log.md`: number, lead first name, type, channel, level, sent by (owner / Claude), time, result. Short report: "Sent 3 of 3 approved replies. 1 paste reply waiting for you (Instagram)."

## Test
At setup (Stage 5), run once at Level 2: the owner sends one approved draft from Gmail themselves. Check the sheet updates at the next run.

## Safety
- Approved items only, exactly as approved. Nothing without the owner's written approval.
- Never send to anyone but the lead in that thread. No CC, BCC or forwards.
- If something was sent wrong: tell the owner at once (SUPPORT.md, S1). Claude never "recalls" or sends a correction without the owner's OK for that message.

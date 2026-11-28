# Block P9: Send after approval

**What it does:** gets only the approved drafts out, exactly as approved, after a last check of each client's prices and dates, then updates the sheet (Notice sent or Reminder sent date) and the Log.
**Good for:** the step that usually gets put off: actually pressing Send.
**Starting trust level:** 2 (Draft). Level 3 only when the owner asks, after drafts are consistently right (safety_rules.md, "Moving up").

| Level | What P9 does |
|---|---|
| 2 | The approved drafts stay in Gmail Drafts, ready. Claude tells the owner "Drafts 1 to 6 are ready in Gmail, tap Send". The owner sends. Paste replies: the owner copies them into the app. |
| 3 | Claude sends the approved Gmail drafts itself (Gmail connector send; the connector may also ask for confirmation, which is fine), one by one, inside the send hours and the daily limit, then checks each one appears in Sent. Paste replies are still sent by the owner. |

## Ask the owner
1. Send hours (for example 9 AM to 5 PM, Monday to Friday) and daily limit (default 30).
2. If an approved draft falls outside send hours: wait for the next send hour (default) or tell you?

## How it runs
1. **Check the approval:** read `my-business/price-review/<date>/APPROVAL.md`. List exactly which numbered items are approved and any changes requested; make the changes first and get a final OK on changed items. No approval: nothing is sent. Also read Gmail Sent: drafts the owner sent themselves count as done.
2. **Last check, each item, just before sending:**
   - the client's current rate and new rate in the draft still match the sheet (and the sheet matches the price plan);
   - the start date in the draft is still right **for today's send date** (send date plus their notice days, the change date, the grandfather date). If sending today would move their start date later than the draft says, don't send: redo the draft with the new date and put it back in the REVIEW;
   - the client hasn't replied, cancelled, been left out or marked Check first since the draft was written (re-read the sheet and their emails);
   - for reminders: status is still Told (not Cancelled, Paused, Owner exception, At risk or Reply needed).
   If anything changed: don't send, redo the draft, back to the REVIEW.
3. **Level 2:** report which approved drafts are ready to send. **Level 3:** send each approved draft once, exactly as approved, to that client only, inside send hours and the daily limit. Never send twice. Never send a draft that changed after the approval.
4. **Update the sheet:** Notice sent = the real send date (notices), Reminder sent = the send date (reminders), Reply = "Answered" after an answer is sent. Add a Log line for each.
5. **Log** each item in `my-business/price-review/log.md`: number, Client ID, first name, type, level, sent by (owner / Claude), time, result. Short report: "Sent 6 of 6 approved notices. 1 paste reply waiting for you (WhatsApp)."

## Test
At setup (Stage 7), run once at Level 2: the owner sends one approved notice from Gmail themselves. Check the sheet's Notice sent date updates at the next run.

## Safety
- Approved items only, exactly as approved. Nothing without the owner's written approval.
- Never send to anyone but that client. No CC, BCC or forwards.
- If something was sent wrong: tell the owner at once (SUPPORT.md, S1). Claude never "recalls" or sends a correction without the owner's OK for that message.

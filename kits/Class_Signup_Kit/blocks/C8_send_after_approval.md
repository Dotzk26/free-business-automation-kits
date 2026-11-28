# Block C8: Send after approval

**What it does:** gets only the approved drafts out, exactly as approved, then updates the roster (Confirmation sent, Waitlist note sent, Seat offer sent, 2-day or 1-day reminder sent, Thank-you sent) and the log.
**Good for:** the step that usually gets skipped: actually pressing Send.
**Starting trust level:** 2 (Draft). Level 3 only when the owner asks, after drafts are consistently right (safety_rules.md, "Moving up").

| Level | What C8 does |
|---|---|
| 2 | The approved drafts stay in Gmail Drafts, ready. Claude tells the owner "Drafts 1 to 6 are ready in Gmail, tap Send". The owner sends. Paste replies: the owner copies them into the app. |
| 3 | Claude sends the approved Gmail drafts itself (Gmail connector send; the connector may also ask for confirmation, which is fine), one by one, inside the send hours and the daily limit, then checks each one appears in Sent. Paste replies are still sent by the owner. |

## Ask the owner
1. Send hours (for example 8 AM to 8 PM, every day; evening classes may need evening sends) and daily limit (default 40).
2. If an approved draft falls outside send hours: wait for the next send hour (default) or tell you? (Exception: a 1-day reminder approved late in the evening waits only until the first send hour of the class day if the class is in the afternoon or evening; otherwise the owner decides.)

## How it runs
1. **Check the approval:** read `my-business/roster/<date>/APPROVAL.md`. List exactly which numbered items are approved and any changes requested; make the changes first and get a final OK on changed items. No approval: nothing is sent. Also read Gmail Sent: drafts the owner sent themselves count as done.
2. **Check each item is still right** just before sending (re-read the roster):
   - confirmation or reminder: still Booked, not cancelled or opted out, session not cancelled or moved;
   - seat offer: the seat is still open, the person is still next and hasn't cancelled;
   - thank-you: still Attended = Yes, not opted out.
   If anything changed: don't send, redo the draft, back to the REVIEW.
3. **Level 2:** report which approved drafts are ready to send. **Level 3:** send each approved draft once, exactly as approved, to that person (or parent) only, inside send hours and the daily limit. Never send twice. Never send a draft that changed after the approval.
4. **Update the roster:** the matching date column = the send date (Confirmation sent, Waitlist note sent, Seat offer sent, 2-day reminder sent, 1-day reminder sent, Thank-you sent).
5. **Log** each item in `my-business/roster/log.md`: number, Sign-up #, first name, session, type, level, sent by (owner / Claude), time, result. Short report: "Sent 6 of 6 approved. 1 paste reply waiting for you (Instagram)."

## Test
At setup (Stage 6), run once at Level 2: the owner sends one approved draft from Gmail themselves. Check the roster's date column updates at the next run.

## Safety
- Approved items only, exactly as approved. Nothing without the owner's written approval.
- One recipient per email. No CC, BCC, forwards or group emails.
- If something was sent wrong: tell the owner at once (SUPPORT.md, S1). Claude never "recalls" or sends a correction without the owner's OK for that message.

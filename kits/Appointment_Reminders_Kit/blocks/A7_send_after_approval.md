# Block A7: Send after approval

**What it does:** gets only the approved drafts out, exactly as approved, at a sensible time, then updates the sheet and the log.
**Good for:** making sure approved reminders actually go out before the appointment.
**Starting trust level:** 2 (Draft). Level 3 only when the owner asks, after drafts are consistently right (safety_rules.md, "Moving up").

| Level | What A7 does |
|---|---|
| 2 | The approved drafts stay in Gmail Drafts, ready. Claude tells the owner "Drafts 1 to 4 are ready in Gmail, tap Send". The owner sends. Paste drafts: the owner copies them into the app. |
| 3 | Claude sends the approved Gmail drafts itself (Gmail connector send; the connector may also ask for confirmation, which is fine), one by one, inside the send hours, then checks each one appears in Sent. Paste drafts are still sent by the owner. |

## Ask the owner
1. Send hours (for example 8 AM to 7 PM) and daily limit (default 60).
2. Approved before send hours start: send at the start of send hours (default) or right away?

## How it runs
1. **Check the approval:** read `my-business/appointments/<date>/APPROVAL.md`. List exactly which numbered items are approved and any changes requested; make the changes first and get a final OK on changed items. No approval: nothing is sent. Also read Gmail Sent: drafts the owner sent themselves count as done.
2. **Re-check each item just before sending:** re-read the appointment in its source (calendar, booking email, export) and the client's thread. Don't send if: the appointment was cancelled, moved or already started; the client said "no reminders"; the client already confirmed (for a reschedule offer); the offered times are no longer free. If anything changed: redo the draft and put it back in the REVIEW.
3. **Level 2:** report which approved drafts are ready to send. **Level 3:** send each approved draft once, exactly as approved, to the client only, inside send hours and the daily limit. Never send twice. Never send a draft that changed after the approval. Never send after the appointment time.
4. **Update** the sheet (48h / 24h dates, Status, Next step) right after each send, before the next one.
5. **Log** each item in `my-business/appointments/log.md`: number, client first name, appointment number, type, route, level, sent by (owner / Claude), time, result. Short report: "Sent 5 of 5 approved reminders. 1 paste reminder waiting for you (WhatsApp)."

## Test
At setup (Stage 5), run once at Level 2: the owner sends one approved draft from Gmail themselves. Check the sheet updates at the next run.

## Safety
- Approved items only, exactly as approved. Nothing without the owner's written approval.
- Never send to anyone but the client (or the parent or guardian contact set for them). No CC, BCC or forwards.
- Never send SMS. Never send in Meta apps.
- If something was sent wrong: tell the owner at once (SUPPORT.md, S1). Claude never sends a correction without the owner's OK for that message.

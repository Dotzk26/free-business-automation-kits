# Block O8: Send after approval

**What it does:** gets only the approved items out, exactly as approved (emails, and calendar invites the owner approved), then updates the tracker and the Messages log.
**Good for:** the step that slips most on a busy day: actually pressing Send.
**Starting trust level:** 2 (Draft). Level 3 only when the owner asks, after drafts are consistently right (safety_rules.md, "Moving up").

| Level | What O8 does |
|---|---|
| 2 | Approved drafts stay in Gmail Drafts, ready. Claude tells the owner "Drafts 1 and 3 are ready in Gmail, tap Send". The owner sends. Approved kickoff invites: Claude creates the event with the guest only for items the owner approved by number in writing ("OK 4"). Paste drafts: the owner copies them into the app. |
| 3 | Claude sends the approved Gmail drafts itself (Gmail connector send; the connector may also ask for confirmation, which is fine), one by one, inside the send hours, then checks each one appears in Sent. Paste drafts are still sent by the owner. |

## Ask the owner
1. Send hours (for example 8 AM to 6 PM, Monday to Friday) and daily limit (default 30).
2. If an approved draft falls outside send hours: wait for the next send hour (default) or tell you?

## How it runs
1. **Check the approval:** read `my-business/onboarding/<date>/APPROVAL.md`. List exactly which numbered items are approved and any changes requested; make the changes first and get a final OK on changed items. No approval: nothing is sent. Also read Gmail Sent: drafts the owner sent themselves count as done.
2. **Check each item is still right:** for reminders, the items listed are still Missing in the tracker and the client hasn't replied, sent them, paused or cancelled since the draft was written (re-read the thread). For kickoff invites, the time is still free. If anything changed: don't send, redo the draft, back to the REVIEW.
3. **Level 2:** report which approved drafts are ready to send, and create approved kickoff invites. **Level 3:** send each approved draft once, exactly as approved, to the client only, inside send hours and the daily limit. Never send twice. Never send a draft that changed after the approval.
4. **Update** the tracker (O2): Welcome sent and Intake sent dates, Intake reminders sent and Last intake reminder, Kickoff date and confirmed, Day-7 or Day-30 check-in sent.
5. **Log** each item in the tracker's Messages log and in `my-business/onboarding/log.md`: number, client ID, type, level, sent by (owner / Claude), time, the owner's approval words. Short report: "Sent 2 of 2 approved emails. Kickoff with Rosa created for Tue 10 AM."

## Test
At setup (Stage 6), run once at Level 2: the owner sends the approved welcome from Gmail themselves. Check the tracker updates at the next run.

## Safety
- Approved items only, exactly as approved. Nothing without the owner's written approval.
- Never send to anyone but the client in that thread. No CC, BCC or forwards.
- If something was sent wrong: tell the owner at once (SUPPORT.md, S1). Claude never "recalls" or sends a correction without the owner's OK for that message.

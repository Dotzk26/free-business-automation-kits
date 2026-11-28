# Block Q6: Send after approval

**What it does:** gets only the approved quotes, emails and check-ins out, exactly as approved, then updates the tracker and the log.
**Good for:** the quote that was ready on Tuesday and still not sent on Friday.
**Starting trust level:** 2 (Draft). Level 3 only when the owner asks, after quotes are consistently right (safety_rules.md, "Moving up").

| Level | What Q6 does |
|---|---|
| 2 | The approved email stays in Gmail Drafts, ready, with the file attached if the tool can (if available). Claude tells the owner "Quote 1 is ready in Gmail. Attach Q-0015 Dana v1.pdf and tap Send." The owner sends. Paste requests: the owner sends in the app. |
| 3 | Claude sends the approved Gmail drafts itself (Gmail connector send; the connector may also ask for confirmation, which is fine), one by one, inside the send hours, then checks each one appears in Sent. Only drafts that already carry the approved file, or that the owner approved as body-only. Paste requests are still sent by the owner. |

## Ask the owner
1. Send hours (for example 8 AM to 6 PM, Monday to Friday) and daily limit (default 20).
2. If an approved quote falls outside send hours: wait for the next send hour (default) or tell you?

## How it runs
1. **Check the approval:** read `my-business/quotes/<date>/APPROVAL.md`. List exactly which numbered items and versions are approved and any changes requested; make the changes first (new version) and get a final OK. No approval: nothing is sent. Also read Gmail Sent: drafts the owner sent themselves count as done.
2. **Check each item is still right:** the client hasn't replied, declined or changed the request since the draft (re-read the thread); the price book hasn't changed since the quote was made; no `[` placeholder in the file; the attached file is the approved version. If anything changed: don't send, back to the REVIEW.
3. **Level 2:** report which approved emails are ready and what to attach. **Level 3:** send each approved email once, exactly as approved, to the client only, inside send hours and the daily limit. Never send twice. Never send a draft that changed after the approval.
4. **Update** the tracker: Status "Sent", Sent date, Valid until, Check-in date (from Q8), version.
5. **Log** each item in `my-business/quotes/log.md`: number, quote number and version, client first name, total, channel, level, sent by (owner / Claude), time, result. Short report: "Sent 2 of 2 approved quotes. 1 paste quote waiting for you (WhatsApp)."

## Test
At setup (Stage 6), run once at Level 2: the owner sends one approved quote from Gmail themselves. Check the tracker updates at the next run.

## Safety
- Approved items only, exactly as approved. Nothing without the owner's written approval.
- Never send to anyone but the client in that thread. No CC, BCC or forwards.
- If something was sent wrong: tell the owner at once (SUPPORT.md, S1). Claude never "recalls" a quote or sends a correction without the owner's OK for that message.

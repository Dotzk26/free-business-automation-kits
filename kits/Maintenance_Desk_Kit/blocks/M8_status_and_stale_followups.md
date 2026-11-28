# Block M8: Status tracking and stale follow-ups

**What it does:** keeps every open job moving. Reads contractor and tenant replies to update the status, notices jobs with no update for too long (the sheet's Follow-up column), drafts a polite follow-up to the contractor, drafts one "is it fixed?" message to the tenant or guest when a job is done, and suggests costs from invoice emails for the owner's OK.
**Good for:** the plumber who said "next week" three weeks ago.
**Starting trust level:** 1 for tracking and sheet updates; 2 (Draft) for every follow-up message.

## Ask the owner
1. Are the follow-up days right? (Start tab: Emergency 1, Urgent 1, Normal 3, Low 7 days without an update.)
2. Do you want a short "is it fixed?" message to the tenant or guest after a job is done? (default yes for tenants; for guests, only if they're still staying)
3. When a job is done and nobody objects, should I mark it Closed after a few days? (default: after 3 days, in the REVIEW for your OK)
4. Should I suggest costs from invoice emails? (Claude never types a cost without your OK.)

## How it runs
1. **Read updates** (from M1): match contractor and tenant replies to open jobs by thread, sender and unit.
   - "I can come Thursday 10 AM" = Status "Scheduled", Scheduled for = that date (proposed until the owner confirms if the brief says so). Tell the tenant? Draft a short message with the time **only if the owner approves sharing it** (it's an entry into their home: entry flag).
   - "On my way / started" = "In progress". "Parts ordered" = "Waiting on parts". "Done" = "Done" with the Done date.
   - An invoice or receipt for a job: REVIEW question "J-0034: invoice KH-118 says 210. OK to add the cost?" Only after "yes" does the cost go in (`update`), with the invoice reference.
2. **Find stale jobs:** run `maintenance_tool.py open`. Jobs with Follow-up = "Follow up" need a nudge; "Owner to decide" go to the top of the REVIEW as a reminder (no draft). A job "Scheduled" for a date in the future is not stale; once its date has passed with no "done", it is.
3. **Contractor follow-up** (pattern 4 in `templates/message-patterns.md`): short, polite, the Job ID and unit, the one thing needed ("Could you confirm a date?", "Any update on the part?", "Is it finished?"). Same channel as the job request. **At most 2 follow-ups per job**; after the second, no more drafts: Status note "No answer from [name]" and a REVIEW question "Try someone else on your list, or call [name]?"
4. **Tenant or guest update:** if a job is waiting longer than the brief's promise, draft a short honest update for the tenant ("Still waiting for the part; I'll let you know the new date."). No new promises.
5. **"Is it fixed?"** (pattern 5): once, after Status becomes "Done", to the person who reported it, if the owner wants it. A "yes" or no answer after 3 days: REVIEW suggestion "Close J-0036?"; Closed only after the owner's OK. A "no, still broken" reopens it (Status "New", note "reopened").
6. Update Last update on every change (`update` does it).

## Test
Pick one open job. Show its Days since update and Follow-up in the sheet, draft the contractor follow-up, don't send. Check the voice with the owner and save their edits in RULES.md.

## Safety
- Follow-ups only to the contractor on the job (from the Contacts list) and the person who reported it. Max 2 contractor follow-ups per job.
- Never accept a new date, price or quote for the owner; drafts say "proposed" and the REVIEW asks the owner.
- No pressure or blame in follow-ups. No legal words ("breach", "liable", "deadline by law").
- Costs only with the owner's OK, from a real invoice or receipt.

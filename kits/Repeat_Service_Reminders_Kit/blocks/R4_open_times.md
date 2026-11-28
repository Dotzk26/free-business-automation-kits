# Block R4: Open times from Google Calendar

**What it does:** finds 2 real free times in the owner's Google Calendar for each due email, sized for that service (job length plus travel buffer, inside work hours, after the minimum notice, around the due date). Or uses the owner's booking link.
**Good for:** a reminder people can answer with one word ("Tuesday works") instead of a phone call.
**Starting trust level:** 1 (Report) for reading free times. Creating or changing any event needs the owner's approval for that exact event.

## Ask the owner
1. Which calendar holds your real jobs and blocked time?
2. Work days and hours; minimum notice; how far ahead to offer (default: from 7 days out to the due date plus 2 weeks).
3. How long each service takes and the travel buffer between jobs.
4. Times you never offer (Sundays, school run, emergency-only days)?
5. Offer 2 times, send your booking link, or both?

## How it runs
1. Read the calendar's busy times for the offer window (Calendar connector: free/busy or list events). Read only.
2. For each customer in the due list, find free blocks that fit the service length plus buffer, inside work hours, after the minimum notice, and close to their due date.
3. Pick **2 options** on different days (one morning, one afternoon where possible).
4. **Don't double-offer:** the same time goes to at most 2 customers in the same week's drafts. If the calendar is too full, offer the booking link or "reply with a day that suits you".
5. Give the times to R5 as "times I can offer", never "booked".
6. **When a customer picks a time** (R8): the REVIEW asks the owner "Book Sara for Tue 9 AM?" Only after the owner's OK for that booking, create the event (title from RULES.md: service and first name, area only, no private details) and draft the confirmation. If the time is gone, offer new times.

## Test
Show the owner the 2 times you'd offer one customer due next month. Ask "Would you really take these?" Adjust work hours, buffer and notice in RULES.md.

## Safety
- Never create, move, delete or decline events without the owner's OK for that exact change. Never change calendar sharing.
- Never put full addresses, access codes or private notes in event titles.

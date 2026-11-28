# Block L4: Open times from Google Calendar

**What it does:** finds 2 or 3 real free times in the owner's Google Calendar that fit the service (length plus buffer, inside work hours, after the minimum notice) so a reply can offer them. Or uses the owner's booking link.
**Good for:** cutting the back-and-forth of "when are you free?"
**Starting trust level:** 1 (Report) for reading free times. Creating or changing any event needs the owner's approval for that exact event.

## Ask the owner
1. Which calendar holds your real bookings and blocked time? (Personal events that block work too? Include that calendar as busy if the owner wants.)
2. Work days and hours; minimum notice (for example "not same day"); how far ahead to offer (for example the next 7 days).
3. How long each service takes and the buffer between jobs (travel time for home services).
4. Times you never offer (lunch, school run, Sunday)?
5. Offer times, send your booking link, or both?

## How it runs
1. Read the calendar's busy times for the offer window (Calendar connector: free/busy or list events). Read only.
2. Find free blocks inside work hours that fit service length plus buffer and respect minimum notice and never-offer times. Use the owner's time zone; if the lead is clearly in another time zone, write both.
3. Pick 2 or 3 options spread across different days and times of day (one morning, one afternoon), soonest first.
4. **Don't double-offer:** check the "Next step" notes in the sheet for times already offered in drafts still waiting; avoid offering the same time to more than 2 open leads at once.
5. Give the times to L3 as "times I can offer", never "booked".
6. **When a lead picks a time:** L1 sees the reply; the REVIEW asks the owner "Book Tom for Tue 10 AM?" Only after the owner's OK for that booking, create the event (title from RULES.md, the lead's first name, no private details in the event; invite the lead only if the owner says so) and draft the confirmation reply. If the time is gone by then, offer new times.

## Test
Show the owner the 3 times you'd offer for one service next week. Ask "Would you really take these?" Adjust work hours, buffer and notice in RULES.md.

## Safety
- Never create, move, delete or decline events without the owner's OK for that exact change. Never change calendar sharing.
- Never put health details, addresses beyond the area, or private notes in event titles.

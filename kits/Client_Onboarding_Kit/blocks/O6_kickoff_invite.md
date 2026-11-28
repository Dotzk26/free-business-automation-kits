# Block O6: Kickoff invite with open times from Google Calendar

**What it does:** finds 2 or 3 real free times in the owner's Google Calendar for the kickoff call or first session, puts them in the welcome email (or the owner's booking link), and, when the client picks one, prepares the calendar invite for the owner's approval.
**Good for:** cutting the "when are you free?" back-and-forth to one reply.
**Starting trust level:** 1 (Report) for reading free times. **Creating an event with the client as a guest sends an invite, so it counts as sending:** only after the owner's OK for that exact item.

## Ask the owner
1. Which calendar holds your real calls, sessions and blocked time? (Include a personal calendar as busy if you want.)
2. Kickoff length, buffer, and where it happens (your own video link, phone, or a place).
3. Work days and hours, minimum notice, how far ahead to offer (default: next 7 working days), times you never offer.
4. Offer times, send your booking link, or both?
5. The event title you like (default `Kickoff: [Client name] x [Business name]`).

## How it runs
1. Read busy times for the offer window (Calendar connector: free/busy or list events). Read only.
2. Find free blocks inside work hours that fit kickoff length plus buffer, after the minimum notice, avoiding never-offer times. Use the owner's time zone; if the client is clearly elsewhere, write both.
3. Pick 2 or 3 options across different days and times of day, soonest first. Don't offer a time already offered to another client whose welcome is still waiting.
4. Give the times to O4 as "times I can offer", never "booked".
5. **When the client picks a time** (reply email, or the owner says "Rosa picked Tue 10"): check the time is still free, then add to the REVIEW: "Kickoff invite: Rosa, Tue 10:00 to 10:45, your Zoom link. OK 4 and I'll create it with Rosa as a guest (Google emails her the invite)." Only after "OK 4": create the event with the title from RULES.md, the owner's meeting link, no private details, and the client as guest. Update the tracker: Kickoff date, Kickoff confirmed = Yes.
6. **Booking link route:** when the owner's booking app emails a new booking to Gmail, mark the kickoff confirmed.
7. If the time is gone by then, offer new times in a short draft.

## Test
Show the owner the 3 times you'd offer for a kickoff next week. Ask "Would you really take these?" Adjust hours, buffer and notice in RULES.md.

## Safety
- Never create, move, delete or decline events without the owner's OK for that exact change. Never change calendar sharing.
- Never put health details, money, or private notes in event titles or descriptions.

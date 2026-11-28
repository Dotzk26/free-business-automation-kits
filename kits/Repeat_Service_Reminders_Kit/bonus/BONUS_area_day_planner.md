# BONUS: Area day planner

**What the owner gets:** before the weekly due emails are drafted, the customers who are due are grouped by area, and each area gets its own day. A customer in Lakeview is offered the Lakeview day, not a time across town. Less driving between jobs, and fuller days in one part of town.
**How it works:** reads the due list (R3) and the Area column in the sheet, suggests which days to give each area for the next 2 to 4 weeks based on the owner's calendar, and then R4 offers times only on that area's day. The owner approves the plan first.
**Starting trust level:** 1 (Report) for the plan. The emails stay at Level 2 like every other draft. Calendar events are only created after the owner's OK for each booking.

## When to offer it
- After the first monthly summary, or when the owner mentions driving, travel time, "jobs all over the place", or wanting to fill quiet days.
- Skip it if the owner's field service app already plans routes and they're happy with it.

## The rules that matter
- The Area column holds a suburb, town or postcode only. Never full street addresses, and never look addresses up online.
- Area days are suggestions for the owner's calendar, not blocks Claude creates. Claude never creates, moves or blocks calendar time without the owner's OK for that exact change.
- If a customer can't do the area day, R8 offers other free times as usual. Nobody is refused because of the plan.

## Set it up
Create `my-business/automations/area-days/` with `RULES.md` (areas and which areas sit next to each other, how many jobs fit in a day, which days are free for area work, change log) and `log.md`. No separate scheduled task: the plan is made inside the weekly due check (TASK-1) before R4, once the owner says yes. Update TASK-1 with one step: "Area day plan: read [kit folder]/my-business/automations/area-days/RULES.md and plan area days before R4".

## Ask the owner
1. Which areas do you cover, and which are next to each other? (A short list, for example "Northside and Elm Park are close; Hillcrest is on its own".)
2. How many jobs of each type fit in one day?
3. Which days are usually free for this kind of work?
4. Should I put the plan in the REVIEW for your OK each week, or just use it? (Default: in the REVIEW, one line per area.)

## How it runs
1. At the weekly due check, after R3: count the due customers by area for the next 2 to 4 weeks.
2. Read the owner's calendar and find days with enough free time. Suggest one day per area (or 2 for busy areas), nearest areas on the same day if few customers are due.
3. REVIEW line: "Area days: Lakeview Tue 8 Dec (5 due), Northside and Elm Park Thu 10 Dec (6 due), Hillcrest Mon 14 Dec (2 due). OK?" On the owner's OK, R4 offers times on those days first.
4. The monthly summary adds one line: how many bookings landed on their area day (from the calendar and the Outcomes tab only).

## Test
Make a plan for the next 3 weeks from the current due list. Ask "Would you really drive it this way?" Adjust areas and day sizes in RULES.md.

## Safety
- Suburb or postcode only. No address lookups, no maps scraping, no tracking.
- Plans are suggestions; bookings still need the owner's OK.

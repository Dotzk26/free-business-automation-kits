# BONUS: Mileage and trip log

**What the owner gets:** a tidy log of business trips by car or bike (date, from, to, purpose, distance), built from quick notes the owner already makes, with a monthly total added to the month-end pack. Fuel receipts stay in the main books; this log is about the **trips**, which a fuel receipt doesn't show.
**How it works:** reads the owner's short trip notes (and calendar events, if connected), fills a Trips tab, and asks about anything unclear.
**Starting trust level:** 1 (Record and report). It only reads notes and the owner's calendar and adds rows to the owner's own trip log.

## When to offer it
- After the first month-end pack, or earlier if the owner drives to clients, suppliers, markets or deliveries, or mentions "mileage", "kilometres", "car costs" or "the accountant asked for a trip log".

## Set it up
Create `my-business/automations/trip-log/` with `RULES.md` (same layout as `templates/books-RULES.md`, keeping only what applies: sources, units, home and usual places, purpose words, the rate rule, change log), `log.md`, and `TASK.md` (written like `templates/nightly-run-task.md`). Add a **Trips** tab to the sheet (or a separate `Trips_<year>.xlsx` in `Books/`, the owner's choice) with columns: `Trip ID | Date | From | To | Purpose | Distance | Unit | Round trip? | Source | Status | Notes | Checked by owner`. Run it as a step inside the nightly run (after R6), never as a heavy separate job. Test, then add it to TASK-1 with the owner's approval, as in SETUP Stage 6.

## Ask the owner
1. How do you note trips today? (Pick what's easiest: one line in the `Quick entries` note, like "Trip: home to Hillside Dairy and back, 18 km, pick up order"; a photo of the odometer at start and end; calendar events with a location, if the Calendar connector is set up.)
2. Kilometres or miles?
3. Your usual places (home or base, main suppliers, regular clients) with the usual one-way distance **as you measured it** (Claude doesn't look distances up as fact; the owner gives or confirms them).
4. Has your accountant given you a rate per km or mile, or a rule for what counts as a business trip? (If yes, the owner types the rate and its source into RULES.md. If no, the log records distance only. Claude never picks a rate.)
5. Which trips are never business (commuting to your own shop, school runs)? Your accountant decides; until then Claude asks.

## How it runs
1. Read new lines starting with "Trip:" in `Quick entries`, odometer photos in `Receipts Inbox/Trips/` (if used), and calendar events with a location since the last run (if the Calendar connector is set up; read only).
2. Fill one row per trip: date, from, to, purpose in a few words, distance as given (or the usual distance for that place pair from RULES.md, marked "usual distance"), unit, round trip yes/no.
3. Unclear (no distance, no purpose, a calendar event that might be personal): Status "Please check" with one plain question, listed in the books Please check list.
4. Monthly: total distance by purpose for the month-end pack. If the owner's accountant gave a rate (RULES.md), also show distance times that rate, labelled "using the rate your accountant gave on [date]". Never call it a deduction or a claim.
5. Include the trip total in the books summary once a week.

## Test
Log 3 real trips from last week with the owner. Check distances and purposes together. Fix the usual places list.

## Safety
- Records only. No tax advice: whether a trip counts, and at what rate, is the accountant's decision.
- Never track the owner's location or read location history. Only notes, photos and calendar events the owner chose.
- Calendar is read only: never create, move or delete events.
- Odometer photos may show a plate or the car's details: don't copy them into the log.

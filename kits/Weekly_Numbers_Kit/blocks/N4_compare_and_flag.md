# Block N4: Compare and flag

**What it does:** compares this week with last week and with the 4 weeks before, decides what really went up and down (and what's just normal wobble), and picks the one thing worth a look. It feeds the 5-line report.
**Good for:** seeing the change that matters without reading a whole table.
**Starting trust level:** 1 (Report). Works from the sheet's Weeks rows; changes nothing.

## Ask the owner (in setup; saved in RULES.md)
1. Which 3 to 5 numbers matter most? (They lead the report.)
2. How big a change counts as "up" or "down"? (Default 10%, same as the sheet's Start tab.)
3. Normal ups and downs to expect (holidays, paydays, weather, closed days, launches)? (numbers brief, section 3)

## How it runs
1. **For each number** (main ones first): this week, last week, change, change %, and the average of the 4 weeks before this week (only weeks with a number; say how many weeks if fewer than 4). Use exactly the sheet's rules so the report matches the Dashboard.
2. **Label:** Up / Down / About the same with the owner's threshold. Blank on either side: "not known", never a change.
3. **Is it real?** A change only goes in the report as "up" or "down" if:
   - it passes the threshold against last week, **and**
   - it's also above or below the 4-week average in the same direction (or there are fewer than 4 weeks, then say "early days").
   Otherwise it's "about the same as usual".
4. **Explain only with facts:** a known event from the brief or the calendar (holiday, closed day, launch, a missing export), or a link inside the numbers ("sales up with orders up, average sale the same: more customers, not bigger orders"). Never invent a reason. If there's no known reason, say "no known reason".
5. **Look-at candidates** (pick one for the report, the most useful to the owner):
   - a main number that went down 2 or more weeks in a row,
   - numbers that moved apart (inquiries up but bookings flat; ad spend up but sales flat; hours up but sales flat),
   - a number marked "unusual, please confirm" in N2,
   - a source missing for 2 weeks in a row,
   - refunds above their 4-week average.
6. **Suggestion candidates:** small, practical actions from the look-at item, within safety_rules.md "Suggestions". If nothing fits: "No suggestion this week."
7. **Data quality:** list missing sources, partial weeks, typed numbers and redone weeks for the report's data line.
8. **Patterns:** only call something a pattern if it shows in at least 3 of the last 4 weeks. Note candidates in `my-business/numbers/patterns.md` for the month-in-review.

## Test
Run it on the backfilled weeks in setup and compare with the Dashboard tab on screen. They must agree. Ask "Is this what you'd have noticed?"

## Safety
- No guesses about causes, customers or staff. Facts from the numbers, the brief and the calendar only.
- No financial advice. "Ad spend as % of sales went up" is a fact; "cut your ads" is advice (not allowed). "Worth a look: which campaign ran this week" is fine.

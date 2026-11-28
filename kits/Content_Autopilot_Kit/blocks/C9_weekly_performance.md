# Block C9: Weekly performance check

**What it does:** once a week, looks at how last week's posts did (views or reach per post, and what hooks, formats, times and topics worked), and suggests what to do more and less of next week.
**Good for:** knowing what actually works instead of guessing.
**Starting trust level:** 1 (Report). It only reads numbers and writes a report. It changes nothing on its own.

## Ask the owner
1. Which day and time for the weekly report? (e.g. Monday 8 AM.)
2. Where can I read the numbers? (Meta Business Suite insights in the owner's logged-in Chrome is the usual place; other apps' analytics pages if the owner is signed in; or an export the owner drops in `my-business/content/insights/`.)
3. What matters most to you? (views, messages and bookings, profile visits, followers) Bookings and messages usually matter more than likes.

## How it runs
1. **Collect** for each post published last week (match with the log): platform, type, post time, hook (first line or first text on screen), views or reach, and any other numbers the page shows clearly (likes, comments, shares, saves, link clicks, messages). Read only; if a number isn't shown, write "not shown", never guess.
2. **Compare:** best and worst 3 posts; average per type (reel / photo / carousel / story); per time slot; per topic or hook style.
3. **Find patterns** carefully: say "seems to" with one week of data; only call it a pattern after 3 or more weeks. Note outside factors the owner mentions (holiday, rain, promo).
4. **Suggest next week** (max 5 bullets): e.g. "More 'before and after' reels (top 2 of 3)", "Move the 9 AM slot to 11 AM", "Hooks with a price did better than hooks without", "Shoot more close-ups of the food being served". Suggestions only; the owner says yes before any RULES.md change.
5. **Write** the full report to `my-business/content/weekly/<date>.md` and append the per-post numbers to `my-business/content/performance.csv` (date, platform, type, time, hook, views or reach, notes).
6. **Notify** in under 200 characters: "Week: 12 posts, top reel 'Balayage in 3 hours'. Try: more transformations, 11 AM slot. Open Claude for details."
7. Also run the short health check from SUPPORT.md L0 and add any problem to the report. Close the tabs you opened.

## Test
Run on the first week (or on the owner's last 7 posts before the kit, if available). Ask "Does this match what you saw?"

## Safety
- Read only. Never change post settings, never boost, never reply to comments here (that's a bonus automation).
- No income or growth promises in the report. Numbers are what the page shows, nothing more.

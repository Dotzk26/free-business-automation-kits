# Block Q9: Weekly quote check

**What it does:** once a week, a short report from the tracker: requests in, quotes sent, how long quotes took to go out, accepted, declined, no reply, expired, value of open quotes, and which price book items were missing most often. Plus a few suggestions and a health check of the setup.
**Good for:** knowing which jobs say yes, and which prices keep getting flagged.
**Starting trust level:** 1 (Report). It reads the tracker and the log and writes a report. It changes nothing on its own.

## Ask the owner
1. Which day and time for the weekly report? (for example Monday 8 AM)
2. What matters most to you? (quotes out faster, acceptance, open quote value, missing prices)

## How it runs
1. **Count** from the tracker and log for last week: requests in (by channel), quotes and proposals sent, average time from "Date in" to "Sent", accepted, declined, no reply, expired, waiting for info, needs owner still open, total value of quotes sent and of open quotes (the tracker's own totals added up, nothing estimated). If a number can't be worked out, write "not known", never guess.
2. **Waiting list:** approved quotes not yet sent; "Can't be approved yet" items; Needs owner items older than 2 days; quotes about to expire this week.
3. **Price book gaps:** items that got `[PRICE NEEDED]` more than once, and matching choices the owner corrected. Suggest adding them to the price book (the owner decides and gives the price).
4. **Patterns,** carefully: say "seems to" with one week of data; only call it a pattern after 3 or more weeks (for example "package quotes get accepted more often than custom ones").
5. **Suggest next week** (max 5 bullets). Suggestions only; the owner says yes before any change to the price book, RULES.md or the brief.
6. **Write** the report to `my-business/quotes/weekly/<date>.md`.
7. **Notify** in under 200 characters: "Last week: 6 requests, 5 quotes sent, 2 accepted. 3 open quotes. 1 price missing twice. Open Claude for details." (example numbers)
8. Run the short health check from SUPPORT.md L0 and add any problem to the report.

## Test
Run it on the quotes from setup. Ask "Does this match what you saw?"

## Safety
- Read only. No sending, no tracker rewrites beyond the weekly backup.
- No income or growth promises. Numbers are what the tracker and log show, nothing more. First names or quote numbers only.

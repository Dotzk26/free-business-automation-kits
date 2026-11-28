# Block M10: Monthly cost-per-unit summary

**What it does:** once a month, a short report from the maintenance sheet: jobs reported and done per unit, the cost per unit from the owner's own invoices and receipts, cost year to date, jobs still open, repeat problems, preventive tasks overdue, and jobs done with no cost recorded yet. Plus a health check of the setup.
**Good for:** knowing which unit costs the most to keep running, and having the numbers ready for a bookkeeper, partner or tax time.
**Starting trust level:** 1 (Report). It reads the sheet and the log and writes a report. It changes nothing on its own and sends nothing to anyone.

## Ask the owner
1. Which day and time for the monthly summary? (for example the 1st at 9 AM, for last month)
2. What matters most to you? (cost per unit, repeat problems, open jobs, contractor response)
3. Do you want a Gmail draft of the summary addressed to you, so you can forward it to your bookkeeper or partner yourself? (default no; Claude never sends it)

## How it runs
1. **Numbers:** run `maintenance_tool.py month --month YYYY-MM` for last month. It returns, per unit: jobs reported, jobs done, cost, cost year to date, open now, done jobs with no cost yet, and the categories done; plus rows not matched to a unit and the total. These match the sheet's "Cost per unit" tab. If a number can't be worked out, write "not known", never guess.
2. **Repeat problems,** carefully: the same unit and category done 2 or more times in the last 90 days ("1B: plumbing, 2 jobs since September"). Say "seems to" and suggest only that the owner may want to ask their contractor; never diagnose.
3. **Still open:** open jobs older than 14 days, jobs waiting for the owner, preventive tasks overdue.
4. **Costs to check:** done jobs with no cost, rows not matched to a unit (usually a spelling difference in Property or Unit).
5. **Write** the report from `templates/MONTHLY_SUMMARY-template.md` to `my-business/desk/monthly/<YYYY-MM>.md`. If the owner wanted it, create a Gmail draft to the owner's own address (never to anyone else).
6. **Notify** in under 200 characters: "November maintenance: 8 jobs, total 463. Highest: 2B (210). 1 job waiting for you. Open Claude for details." (example numbers)
7. Run the health check from SUPPORT.md L0 and add any problem to the report.

## Test
Run it in setup on the jobs already in the sheet (even if only a few). Ask "Does this match what you remember?"

## Safety
- Read only. No sending, no sheet changes beyond the daily backup the tool keeps.
- Numbers are what the sheet shows, nothing more. No tax, accounting or legal advice ("deductible", "capital expense"); the owner's bookkeeper decides those.
- No comments about tenants or guests; the report is about units and jobs. Job IDs and units only.

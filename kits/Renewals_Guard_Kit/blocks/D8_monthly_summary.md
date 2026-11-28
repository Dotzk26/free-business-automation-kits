# Block D8: Monthly "what's coming up" summary

**What it does:** on the first working day of each month, a short summary from the sheet: what needs action this month, what's coming in the next 90 days, what's unverified or unclear, auto-renewals coming up with their cost, and anything overdue. It reaches the owner's phone.
**Good for:** a calm monthly look ahead, so nothing arrives as a surprise.
**Starting trust level:** 1 (Report). Read only.

## Ask the owner
1. Which day and time? (default: the 1st working day, 9 AM)
2. How far ahead? (default 90 days)
3. Show costs? (default yes: auto-renewals coming up with their cost per term, from the documents)

## How it runs
1. `deadlines_tool.py status SHEET` (the whole list). Group by status.
2. **Write** `my-business/guard/summaries/<YYYY-MM>.md` from `templates/MONTHLY_SUMMARY-template.md`:
   - **Act this month:** Overdue, Act now and Due soon rows: item, act-by date, what kind of act (apply, renew, give notice, ask for a quote), who handles it, owner's plan.
   - **Coming up (next 90 days):** item, act-by, expiry.
   - **Auto-renewals coming up:** item, renewal date, cost per term (as in the document). Information only, no advice.
   - **Needs you:** unverified rows, open Please check items, Missing date rows.
   - **Handled since last month** and **new documents found**.
3. If a number can't be worked out, write "not known", never guess.
4. **Notify** in under 200 characters: "December: 2 to act on, 4 coming up, 1 to verify. Open Claude for the summary." (example numbers)
5. Run the short health check from SUPPORT.md L0 and add any problem at the end.

## Test
In setup: run it once on the first rows and ask "Does this match what you expected?"

## Safety
- Read only. No sending, no calendar changes, no sheet edits.
- No advice on whether to renew, cancel or switch. Costs are what the documents say.

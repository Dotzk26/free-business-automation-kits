# Block P8: Weekly "who owes what"

**What it does:** once a week, sends the owner a short summary: total owed by currency, what's overdue and by how long, who owes the most, what was paid this week, reminders sent, replies waiting, and what's due next week.
**Good for:** knowing where the money is without opening the sheet.
**Starting trust level:** 1 (Report). It only reads the sheet and the log and writes a report to the owner. It contacts no client.

## Ask the owner
1. Which day and time? (default Monday 8 AM)
2. Where? (phone notification with the short version, the full report in `Get Paid/Weekly/`; or an email to yourself)
3. Anything you want to see first? (biggest overdue, a particular client, one currency)

## How it runs
1. Read the sheet, the Reminders log and `my-business/getpaid/log.md` for the last 7 days.
2. Work out, per currency (never add different currencies together):
   - **Owed now:** total balance of all open invoices.
   - **Overdue by age:** 1 to 7 days, 8 to 30, 31 to 60, over 60.
   - **Top 5 by balance:** client, invoice(s), balance, days overdue, last reminder, next step.
   - **Paid this week:** invoices the owner marked Paid or Part paid.
   - **Reminders this week:** how many sent, by tone; any final notices.
   - **Waiting on you:** rows on Check, Payment reported, On hold, replies not handled.
   - **Next 7 days:** invoices coming due and the reminders planned.
3. Write the full report to `Get Paid/Weekly/<date>.md` (or `my-business/getpaid/weekly/<date>.md`), using plain tables.
4. **Notify** in under 200 characters, e.g.: "Week: owed USD 6,420 (2,100 overdue). Paid 2. 3 need you. Next week: 4 due. Open Claude for details." (Example numbers. Leave out amounts if the owner prefers.)
5. Also run the short health check from SUPPORT.md L0 and add any problem to the report.

## Test
Run it at the end of setup on the owner's real sheet. Ask: "Does this match what you think you're owed?"

## Safety
- Report only: numbers come from the sheet. If something is unclear (missing due date, rows on Check), say so; never guess.
- No forecasts, no advice on whom to chase harder, no comments about clients' finances.
- Keep it private: if it goes by email, it goes only to the owner's own address.

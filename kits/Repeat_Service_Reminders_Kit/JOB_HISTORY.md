# JOB HISTORY: where past jobs come from, and how Claude reads each one

Claude reads this in setup Stage 2 and whenever the owner brings a new source. Every source ends in the same place: one row per customer and service in the sheet, with the most recent job date for that service. Only the owner's own customers.

## Summary
| Source | How it reaches Claude | How often it's updated |
|---|---|---|
| Field service app (Jobber, ServiceM8, Housecall Pro, or similar) | The owner exports clients and jobs to a CSV or Excel file and saves it in `my-business/job-history/` | Monthly: the monthly summary reminds the owner to drop a fresh export (or after a busy week) |
| The owner's own spreadsheet (Excel or Google Sheets) | The owner saves or downloads a copy into `my-business/job-history/` | Whenever they update it, or monthly |
| Invoices or job emails in Gmail (sent from Gmail, or copies the app emails to the owner) | Claude searches Gmail with the rules in RULES.md and reads date, customer, email and service | Automatic at each weekly due check |
| Paper, memory, phone notes | The owner types or pastes a list, or says "done: Mike, AC tune-up today" | Anytime |

More than one source is fine. When two sources disagree, the most recent job date wins, and the REVIEW flags the difference.

## Field service app exports
- Most field service apps can export clients, jobs or invoices to a spreadsheet file (often called "Export", "Download CSV" or "Reports"). The menus change, so Claude helps the owner find it by checking the app's own help center together, then **the owner clicks**. Claude never logs in to these apps on a schedule and never types the owner's password.
- **Best export:** completed jobs (or invoices) with job date, customer name, email, service or line item, and area. A clients-only export without job dates is not enough; ask for jobs too.
- Save the file into `my-business/job-history/` with the date in the name (for example `jobber-jobs-2026-11-19.csv`). The original goes to `my-business/job-history/originals/` untouched.
- **If the app already sends its own reminders or campaigns** (some can, with setup), ask the owner which customers those cover and leave them out, so nobody gets two reminders.
- **Booking back into the app:** this kit doesn't write into the field service app. When a customer books, Claude adds the time to Google Calendar after the owner's OK (R8); the owner adds the job to their app as usual.

## The owner's own spreadsheet
- Work from a copy. Map their columns to ours (date, name, email, area, service). Ask about the date format (day/month or month/day) if any date could be read both ways (03/04/2026).
- Rows with no date or no service go to the REVIEW as "Check: missing date or service", not into the due list.

## Invoices in Gmail
- Search rules live in RULES.md (for example: from the owner's own address or the app's invoice sender, subject words like "invoice", "receipt", "job complete", in the date range). Read only.
- From each invoice: date, customer first name and last initial, the customer's email (the "to" address, never a no-reply sender), service lines, area if shown. **Never** copy amounts, card details, full addresses or notes into the sheet.
- Credit notes, refunds, quotes and estimates are not jobs. Skip them (quotes belong to the Lead Follow-Up or Quote kits, not here).

## Typed or pasted lists
- One line per job is enough: "Mike R, mike@example.com, Northside, AC tune-up, 2026-03-14".
- "done: Mike, AC tune-up today" from the owner at any time updates Mike's row (R1 step 7).

## Cleaning the list (always, every source)
1. **One row per customer and service.** A customer with an AC tune-up and a furnace tune-up gets 2 rows with the same Customer ID.
2. **Most recent job wins** for each customer and service.
3. **Duplicates:** the same email with slightly different names is one customer; ask when unsure ("Is Jon Smith the same as Jonathan Smith?").
4. **One-off jobs** (repairs, installs, one-time cleanups) get no reminder unless the owner says the service repeats.
5. **Business or commercial customers:** ask if the owner wants them in (many handle those personally).
6. **No email:** the row stays, status "No email", and goes on the "call or text yourself" list.
7. **Never** import people who never had a job done (quote requests that didn't book, newsletter sign-ups, leads).

## Never
- Scrape, buy, rent or "find" contacts, or add people from directories, maps, groups or social networks.
- Log in to the field service app, an accounting app or any website on a schedule.
- Write into the owner's original export or spreadsheet.
- Keep card numbers, amounts owed, full street addresses, gate or alarm codes, or health details in the sheet.

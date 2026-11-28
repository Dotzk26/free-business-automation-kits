# MAIN SYSTEM: Finance log book and customer tracker (no bank connection)

**What the owner gets:** one shared log book where the owner and staff write down every sale, expense and customer, like the notebook at the counter but online. Claude builds it, keeps it tidy, and sends a short money report every night. Nothing connects to a bank or e-wallet.
**Built from:** Block 2 (Track & report).
**Starting trust level:** 1 (Report). Claude only reads the log book and updates the owner's own summary tabs.

## When to offer it
- The owner says "I don't know where the money goes", "my staff write sales in a notebook", "receipts are in the group chat", or "I want a simple CRM".
- The owner doesn't want to give anyone bank or GCash access. This bonus never needs it.

## Ask the owner (one question at a time)
1. What do you want to log? Offer a starter set and let them edit:
   - **Money in:** date, what was sold or booked, amount, paid how (cash, GCash, Maya, bank transfer, card), received by, reference or receipt photo link.
   - **Money out:** date, what for, category, amount, paid by, receipt photo link.
   - **Customers (simple CRM):** name, contact, where they came from, what they bought or booked, last contact date, next follow-up, notes.
2. Who should be able to add entries? (owner only, or staff too). Staff get edit access to the log tabs only.
3. Which version?
   - **Simple (default):** a Google Sheet. Best to start, works on any phone.
   - **App version:** a small private web app Claude builds for them, with staff logins and roles (owner, admin, staff, partner), so staff only see the pages they need and partners see only their own share. This is what the kit creator runs. It needs a free hosting and database account the owner creates and signs in to themselves; Claude explains each step. Only people the owner adds can log in.
   - Or Excel in `my-business/` if they're not on Google.
4. Categories for expenses (starter: stock or supplies, rent, utilities, salaries, delivery, ads, repairs, other).
5. What time should the nightly report come? (default 9 PM)
6. What should Claude flag? (an expense over a set amount, a day with no sales logged, a customer with no follow-up after X days)

## How Claude builds it
1. Create the sheet with tabs: `Money In`, `Money Out`, `Customers`, `Summary` (and `Lists` for the dropdowns).
2. Add dropdowns for payment method, category and staff name, a date picker, and a receipt-link column, so staff can log from their phone in under a minute.
3. `Summary` uses formulas: money in, money out and net for today, this week and this month; top expense categories; customers due for follow-up.
4. The owner shares the sheet with staff themselves (Share button, their email, Editor). Claude shows where to click and never shares on the owner's behalf. Suggest protecting the `Summary` tab so only the owner can edit it.
5. Optional: a Google Form for staff ("Log a sale" / "Log an expense") that feeds the sheet, so they never touch the tabs directly.
6. Write the rules (columns, categories, flags, report time) into this automation's `RULES.md`.

## How it runs (nightly)
1. Read new rows since the last run (`log.md` keeps the last row read). If staff post sales or bookings in a team group chat instead, give them a fixed message template (date, item, amount, paid how, by whom); Claude reads the chat (read only) and adds those rows to the log book. Recurring costs (rent, subscriptions) can be added automatically on the 1st of each month.
2. Check for missing amounts, duplicate entries (same date + amount + reference) and rows with no category. List them for the owner instead of guessing or fixing silently.
3. Send a 3-5 line report to the owner's phone: "Today: in 18,450 / out 6,200 / net 12,250. Week so far: 61,300 net. 3 customers due for follow-up. 1 expense has no receipt."
4. Weekly: one line per category and a short note on what changed.

## Test
Log 5 sample entries together (2 sales, 2 expenses, 1 customer), run the report, and check the totals with the owner. Then ask one staff member to log a real entry from their phone.

## Safety
- No bank, e-wallet or card connection, ever. Claude never asks for banking logins, OTPs or account numbers. Amounts come only from what people type into the log book.
- Claude never edits or deletes what staff logged. It flags problems and the owner decides.
- Tax or payroll numbers get the line "check with your accountant".
- Customer details stay in the owner's own sheet. Nothing is sent anywhere else.

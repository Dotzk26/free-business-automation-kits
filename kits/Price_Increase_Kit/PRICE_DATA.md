# PRICE DATA: where the price list and client list come from, and how Claude reads them

Claude reads this in setup Stage 2 and whenever the owner brings a new file. Every source ends in the same place: the **Prices** tab (one row per item or service) and the **Clients** tab (one row per current client and item) of the price review sheet. Only the owner's own data, only current clients.

## Summary
| Source | How it reaches Claude | What it gives |
|---|---|---|
| Invoicing or accounting app (QuickBooks, Xero, FreshBooks, Wave or similar) | The owner exports products and services, clients, and recurring invoices (if any) to a CSV or Excel file and saves it in `my-business/price-data/` | Prices, who pays what, how often, first invoice date |
| Booking or salon app (Square, Fresha, Vagaro, Acuity or similar) | The owner exports the service menu and the client list | Service prices, clients, first visit date |
| Field service app (Jobber, ServiceM8, Housecall Pro or similar) | The owner exports services, clients and recurring jobs | Prices, recurring clients, visit frequency |
| Payment or subscription tool (Stripe, PayPal, a membership app) | The owner exports products or plans and active subscriptions | Plan prices, active subscribers, start dates |
| The owner's own spreadsheet | The owner saves or downloads a copy into `my-business/price-data/` | Whatever columns they keep |
| Website price page | The owner pastes the text or saves the page as a file | Current public prices only |
| Paper or memory | The owner types or pastes a list | Anything they know |

More than one source is fine (for example prices from the website, clients from the invoicing app). When two sources disagree on a price, ask the owner which is right. Never guess.

## Exports from apps
- Most apps can export products, services and clients to a spreadsheet file (often called "Export", "Download CSV" or "Reports"). Menus change, so Claude helps the owner find it by checking the app's own help center together, then **the owner clicks**. Claude never logs in to these apps on a schedule and never types the owner's password.
- **Best client export:** current clients with name, company, email, what they buy, what they pay now, how often, and their first invoice or visit date. Recurring invoices, memberships or subscriptions show the real current rate per client; ask for them if the app has them.
- Save each file into `my-business/price-data/` with the date in the name (for example `xero-contacts-2026-12-01.csv`). The original goes to `my-business/price-data/originals/` untouched.
- **Changing prices in the app is the owner's job.** This kit never writes into these apps, not even after the change date. On each client's start date, the REVIEW reminds the owner to update the price in their own system (the checklist in the price plan).

## The owner's own spreadsheet
- Work from a copy. Map their columns to ours. Ask about the date format (day/month or month/day) if any date could be read both ways (03/04/2025).
- Rows with no price, no item or no email are kept and flagged (Needs new rate, Missing info, Tell in person), never guessed.

## Reading the price list
1. One row per item or service the owner sells, with its unit (per visit, per hour, per month, per quarter, per job).
2. Item names must match how clients are billed, so each client row can find its item. Ask the owner to group near-duplicates ("Weekly clean", "Weekly Clean 2hr" are one item, or two?).
3. One-off items (for example a move-out clean) can stay on the list: their new price applies to new bookings. They get no client notices unless a current client has one booked.
4. Costs per unit are optional and come only from the owner ("about 78 per visit with wages and products"). Never look up costs or competitor prices.

## Reading the client list
1. **Current clients only.** Leave out people who stopped, quotes that never became work, leads and newsletter sign-ups.
2. **One row per client and item.** A client with weekly cleans and a monthly deep clean gets 2 rows with the same Client ID; their notice mentions both.
3. **Current rate:** what this client really pays today (from recurring invoices or the owner). If it differs from the list price, the sheet shows "Needs new rate" until the owner decides theirs.
4. **Units per month:** how many of that item they buy in a month (weekly visits: about 4; fortnightly: 2; quarterly: 0.33). Optional; it only feeds the rough money guide on the Summary tab. Blank counts as 1.
5. **Client since:** first invoice, first visit or contract start. Blank means "Missing info" for the owner.
6. **Duplicates:** the same email with slightly different names is one client; ask when unsure.
7. **Business clients:** keep the company name and the contact's first name. Contract notice terms often apply; ask.
8. **No email:** the row stays, and goes on the "tell in person" list.

## Never
- Scrape, buy, rent or "find" contacts, or add people from directories, maps, groups or social networks.
- Look up competitors' prices to suggest a price.
- Log in to the invoicing, booking, payment or accounting app, or the website, on a schedule.
- Change any price in any app, payment link, booking page or website.
- Write into the owner's original export or spreadsheet.
- Keep card numbers, bank details, amounts owed, full street addresses, ID numbers or health details in the sheet.

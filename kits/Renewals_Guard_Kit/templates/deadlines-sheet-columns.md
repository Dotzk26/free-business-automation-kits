# Deadlines sheet layout (`Deadlines_TEMPLATE.xlsx`)

Copy the template to the owner's chosen place in setup (never edit the template itself). Tab `Deadlines`, header in row 4, items from row 5 (300 rows ready). Grey headers are formulas; teal headers are the owner's only; navy headers are filled by Claude (from documents) or the owner. Dates as YYYY-MM-DD.

| Col | Column | What goes in it | Who | Example (fictional) |
|---|---|---|---|---|
| A | ID | D-001, D-002... never reused | Claude (tool) | D-004 |
| B | Item | What it is, in plain words | Claude, owner checks | General liability insurance |
| C | Type | Permit, License, Insurance, Lease, Contract, Domain, Software, Vehicle, Certification, Filing, Other | Claude | Insurance |
| D | Issuer or vendor | Who issues or bills it | Claude | Harbor Mutual (broker: Lane & Co) |
| E | Ref (last 4 only) | Last 4 characters of the policy, permit or account number. Never the full number | Claude | 2210 |
| F | Expiry or renewal date | From the document or the owner only | Claude, **owner verifies** | 2027-03-01 |
| G | Auto-renews? | Yes / No / Unknown, from the document's wording | Claude | Yes |
| H | Notice period (days) | Days before expiry to apply, renew or give notice, only if the document gives a clear number | Claude, owner verifies | 30 |
| I | Act by | **Formula:** expiry minus notice period (or the expiry if no notice) | formula | 2027-01-30 |
| J | Days left | **Formula:** act-by minus Today (Start tab) | formula | 60 |
| K | Status | **Formula:** see below | formula | Coming up |
| L | Cost per term | As printed, for information only | Claude | 1,860.00 |
| M | Billing cycle | Monthly, Quarterly, Yearly, Every 2 years, One-off, Other | Claude | Yearly |
| N | Cost per year | **Formula:** cost times 12, 4, 1 or 0.5 by cycle (blank for One-off and Other) | formula | 1,860.00 |
| O | Owner's plan | Renew, Don't renew, Shop around, Decide later | **owner only** | Shop around |
| P | Who handles | Owner, manager, accountant, broker... | owner / Claude | Owner |
| Q | Source document | File path, Drive file name or Gmail subject and date | Claude | Gmail: 'Policy documents' from broker |
| R | Page or clause | Where the date and notice clause are, with short exact words | Claude | p.11 'Cancellation, 30 days written notice' |
| S | Verified by owner | Yes, only after the owner checked the date against the document | **owner only** | Yes |
| T | Handled this term | Yes when the owner renewed, cancelled or applied | **owner only** | |
| U | Reminders set | Which reminders exist and where | Claude | 60, 30, 7 (Google Calendar) |
| V | Notes | Anything useful; owner's words with dates | owner / Claude | Waiting for new certificate |
| W | Sort helper | **Formula** used by the Summary tab. Don't edit | formula | |

## Status rules (same in the sheet formulas and in `deadlines_tool.py`)
In this order:
1. no expiry date: **Missing date**
2. Handled this term = Yes: **Handled**
3. days left below 0: **Overdue** (the act-by date passed, even if not verified)
4. Verified by owner not Yes: **Check date**
5. days left up to Reminder 3 (7): **Act now**
6. up to Reminder 2 (30): **Due soon**
7. up to Reminder 1 (60): **Coming up**
8. otherwise: **OK**

## Other tabs
- **Start:** business name, currency, vendor email language, Today (`=TODAY()`; only changed to look ahead), reminder days 60 / 30 / 7.
- **Summary:** items per status, costs per year (all, auto-renewing, software), and the next 15 deadlines that aren't handled, soonest first.
- **Please check:** #, date added, row ID, item or document, source, what's unclear, the document's exact words, owner's answer, done.
- **Reminders log:** date created, row ID, item, reminder date, days before act-by, where, the owner's approving words.
- **Lists:** dropdown values. The owner may add their own types.

## Never in the sheet
Full policy, license, account, card or bank numbers; government ID numbers; passwords; staff dates of birth or personal details; health details; full message copies.

## Tested
The formulas were checked with a formula engine on fictional rows covering every status edge (0, 7, 8, 30, 31, 60 and 61 days, past dates, blank and text notice periods, every billing cycle) and on the 3 sample sheets, and `deadlines_tool.py status` gives the same results.

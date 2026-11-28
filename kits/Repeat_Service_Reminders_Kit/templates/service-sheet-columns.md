# Service sheet layout

The ready-made file is `templates/Service_Due_TEMPLATE.xlsx`. Copy it, never edit the template itself. Dates as YYYY-MM-DD in the owner's time zone. Formulas work in Excel and Google Sheets.

## Tabs
| Tab | What it holds |
|---|---|
| Start | Business name, customer email language, currency (only if prices are used), Today (`=TODAY()`), Remind from (default 28 days before due), Remind until (default 14), Follow-up after (default 7 days), Lapsed after (default 120 days overdue) |
| Services | Service type, interval in whole months, job length, best season (optional), notes. One-off jobs don't go here |
| Customers | One row per customer and service (columns below) |
| Summary | Rows by status; due by month for the next 6 months (open rows); overdue now; last month's results from Outcomes; the next 25 due |
| Outcomes | One line per thing that happened: date, Customer ID, first name, service, what happened, booked for, led by, notes |
| Lists | Dropdown values |

## Customers columns
| Col | Column | Who fills it | Example (fictional) |
|---|---|---|---|
| A | Customer ID | Claude (same ID on every row for one customer) | C-005 |
| B | First name | Claude, from the job history | Greg |
| C | Last initial | Claude | H |
| D | Email | Claude, from the job history (blank if none) | greg@example.com |
| E | Area | Claude: suburb or postcode only | Lakeview |
| F | Service type | Claude, from the Services list (dropdown) | Furnace tune-up |
| G | Last service date | Claude: the most recent job for this service | 2025-12-28 |
| H | Interval override (months) | Owner decides (teal): only when this customer needs a different gap | 6 |
| I | Interval used (months) | **Formula**: the override, or the Services interval | 12 |
| J | Next due | **Formula**: last service date plus the interval (EDATE) | 2026-12-28 |
| K | Days to due | **Formula**: next due minus Today | 27 |
| L | Status | **Formula**, rules below | Remind now |
| M | Reminder sent | Claude, when the due email is really sent (R7) | 2026-11-30 |
| N | Follow-up sent | Claude, when the follow-up is really sent (R7) | |
| O | Next booked date | Claude, after the owner confirms a booking (R8) | |
| P | Outcome | Claude or owner: Booked / Declined this time / Not a customer anymore (dropdown) | |
| Q | Opt-out | Yes = never email again (teal; set on every row for that customer) | |
| R | Source | Where the job came from | Jobber export 2026-11 |
| S | Notes | Short notes; "Check first" keeps a row out of drafts | 2 services: one email |
| T | Sort helper | **Formula** (don't edit): feeds the "next 25 due" list | |
| U | Open | **Formula** (don't edit): 1 when the row still needs action, feeds "due by month" | |

## Status rules (the formula in column L, in this order; `sheet_tool.py` uses the same rules)
1. No first name: blank.
2. Opt-out = Yes: **Do not contact**.
3. Outcome = Not a customer anymore: **Closed**.
4. Outcome = Booked, or a Next booked date on or after the last service date: **Booked**.
5. Outcome = Declined this time: **Declined**.
6. No next due date (missing last date, unknown service, no interval): **Missing info**.
7. No email: **No email** (goes on the call or text list).
8. Reminder sent on or after the last service date:
   - follow-up sent: **No reply** if Today minus follow-up date is at least Follow-up after, else **Followed up**;
   - no follow-up: **Follow-up due** if Today minus reminder date is at least Follow-up after, else **Reminded**.
9. Days to due below minus Lapsed after: **Lapsed**.
10. Days to due below 0: **Overdue**.
11. Days to due below Remind until: **Due very soon**.
12. Days to due up to Remind from: **Remind now**.
13. Otherwise: **Later**.

Reminder, follow-up and booking dates older than the last service date are ignored on their own, so a new job starts a fresh cycle. Outcome must be cleared by hand (Claude does it when it logs a new job).

## Never in the sheet
Full message text, full street addresses, gate or alarm codes, card or bank details, amounts owed, ID numbers, passwords, health details.

## Routes
- **Excel file** in the owner's Google Drive folder (Drive for desktop) or OneDrive, or `my-business/service-due/Service_Due.xlsx`. Filled with openpyxl from `my-business/.venv`; formulas stay in the file.
- **Google Sheets:** only if a tool in this session can edit Google Sheets cells (if available). Same tabs, columns and formulas.

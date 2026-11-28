# Price review sheet layout

The ready-made file is `templates/Price_Review_TEMPLATE.xlsx`. Copy it, never edit the template itself. Dates as YYYY-MM-DD in the owner's time zone. Formulas work in Excel and Google Sheets.

## Tabs
| Tab | What it holds |
|---|---|
| Start | Business name, client email language, currency, Today (`=TODAY()`), planned notice date, change date, default notice days (30), reminder days before the new rate starts (7), long-term months (24), recent months (6), target margin (optional) |
| Prices | One row per item or service: current price, cost, an increase % to try, the owner's new price, the margin check |
| Clients | One row per current client and item (columns below) |
| Summary | Rows by status; included rows by segment; money per month (rough guide); price list check; next 14 days; log counts |
| Log | One line per thing that happened: date, Client ID, first name, what happened, sent or logged by, notes |
| Lists | Dropdown values |

## Prices columns
| Col | Column | Who fills it | Example (fictional) |
|---|---|---|---|
| A | Item or service | Claude, from the price list | Weekly home clean |
| B | Unit | Claude | per visit |
| C | Current price | Claude, from the price list | 120 |
| D | Cost per unit (optional) | Owner's own estimate (teal) | 78 |
| E | Current margin | **Formula**: (price minus cost) / price | 35% |
| F | Increase to try (%) | Owner (teal): any % they want to see | 8% |
| G | Price at that % | **Formula**: current price plus that %, to 2 decimals | 129.60 |
| H | New price (you decide) | **Owner decides** (teal). Claude types only what the owner said | 130 |
| I | Change | **Formula**: new minus current | 10 |
| J | Change % | **Formula** | 8.3% |
| K | New margin | **Formula**: (new price minus cost) / new price | 40% |
| L | Margin check | **Formula**: Pick a new price · Lower than now · Add a cost to check · No target set · Meets your target · Below your target | Meets your target |
| M | Notes | Anyone | Not changing this time |

## Clients columns
| Col | Column | Who fills it | Example (fictional) |
|---|---|---|---|
| A | Client ID | Claude (same ID on every row for one client) | C-07 |
| B | First name | Claude, from the client list | Sofia |
| C | Company or last initial | Claude | L |
| D | Email | Claude (blank if none) | sofia@example.com |
| E | Item or service | Claude, from the Prices list (dropdown) | Weekly home clean |
| F | Units per month (blank = 1) | Claude or owner (optional, for the money guide) | 4 |
| G | Current rate | Claude: what this client really pays now | 120 |
| H | Client since | Claude: first invoice, visit or contract date | 2020-05-01 |
| I | Months as client | **Formula** (whole months up to Today) | 79 |
| J | Segment override | Owner decides (teal): VIP / Long-term / Recent / Standard / Leave out | VIP |
| K | Grandfather until | Owner decides (teal): keeps the current rate until this date | |
| L | Segment | **Formula**, rules below | VIP |
| M | New rate for this client (you decide) | Owner decides (teal): only when this client's new rate differs from the list | 125 |
| N | New rate used | **Formula**: M if given; else the list New price when G equals the list current price; else blank | 125 |
| O | Change % | **Formula** | 4.2% |
| P | Contract notice days | Owner (teal): from their contract; blank = default | 60 |
| Q | Notice sent | Claude, when the notice really went (P9), or the day the owner told them in person | 2026-12-15 |
| R | New rate starts | **Formula**, rule below | 2027-02-01 |
| S | Date note | **Formula**: On change date / Later: notice terms / After grandfather end | On change date |
| T | Reminder due | **Formula**: R minus the reminder days | 2027-01-25 |
| U | Reminder sent | Claude, when the reminder really went | |
| V | Reply | Claude: OK / Question / Pushback / Wants to cancel / Answered (dropdown) | OK |
| W | Outcome | Claude (from the client's clear words) or owner: Stayed / Changed plan / Paused / Owner exception / Cancelled | |
| X | Do not email | Owner (teal): Yes = tell in person only | |
| Y | Status | **Formula**, rules below | Told |
| Z | Notes | Short notes; "Check first" keeps a row out of drafts | Refers friends |
| AA to AD | Helpers | **Formulas** (don't edit): monthly now, monthly after outcomes, monthly if all stay, included | |

## Segment rules (column L, in this order)
1. No first name: blank.
2. A date in Grandfather until: **Grandfathered**.
3. Segment override VIP, Long-term, Recent or Standard: that segment.
4. No Client since date: **No start date**.
5. Months as client at or above the long-term limit: **Long-term**.
6. Months as client below the recent limit: **Recent**.
7. Otherwise: **Standard**.

## New rate starts (column R)
The latest of: the change date; (Notice sent, or the planned notice date if not sent yet) plus (Contract notice days, or the default notice days); the day after Grandfather until (if any). Blank if there's no change date.

## Status rules (column Y, in this order; `sheet_tool.py` uses the same rules)
1. No first name: blank.
2. Segment override = Leave out: **Left out**.
3. An Outcome: the outcome itself (**Stayed**, **Changed plan**, **Paused**, **Owner exception**, **Cancelled**).
4. Segment = No start date: **Missing info**.
5. No New rate used: **Needs new rate** (the owner decides this client's rate).
6. No Notice sent yet:
   - no email, or Do not email = Yes: **Tell in person**;
   - Today on or after the planned notice date: **Notice due**; else **Not yet**.
7. Reply = Wants to cancel: **At risk**.
8. Reply = Question or Pushback: **Reply needed**.
9. Today on or after New rate starts: **Changed**.
10. Reminder sent: **Reminded**.
11. Today on or after Reminder due: **Reminder due**.
12. Otherwise: **Told**.

## Summary money lines (a rough guide, not a forecast)
- Monthly now = current rate × units per month (blank = 1), included rows (not Leave out, with a current rate).
- If every client stays = new rate used (or current rate if none) × units.
- With outcomes so far = the same, but Cancelled and Paused count as 0, Owner exception at the current rate.
- Clients who could leave before you earn less than now = whole number of (extra per month ÷ average new monthly value per client), never below 0.

## Never in the sheet
Full message text, full street addresses, card or bank details, amounts owed, ID numbers, passwords, health details.

## Routes
- **Excel file** in the owner's Google Drive folder (Drive for desktop) or OneDrive, or `my-business/price-review/Price_Review.xlsx`. Filled with openpyxl from `my-business/.venv`; formulas stay in the file.
- **Google Sheets:** only if a tool in this session can edit Google Sheets cells (if available). Same tabs, columns and formulas.

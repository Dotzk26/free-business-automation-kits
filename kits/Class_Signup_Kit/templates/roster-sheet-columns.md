# Roster layout

The ready-made file is `templates/Class_Roster_TEMPLATE.xlsx`. Copy it, never edit the template itself. Dates as YYYY-MM-DD in the owner's time zone. Formulas work in Excel and Google Sheets.

## Tabs
| Tab | What it holds |
|---|---|
| Start | Business name, attendee email language, time zone, Today (`=TODAY()`), first reminder (default 2 days before), second reminder (default 1 day before), seat offer hold (default 1 day), minimum check (default 3 days before) |
| Sessions | One row per class date, multi-day workshop or course (columns below) |
| Signups | One row per person per session, **in sign-up order** (columns below). Never sort this tab: the row order is the waitlist queue. Filters are fine |
| Summary | Sessions by status; sign-ups by seat; monthly attendance for this month and last month (by class start date); the next 15 sessions |
| Lists | Dropdown values |

## Sessions columns
| Col | Column | Who fills it | Example (fictional) |
|---|---|---|---|
| A | Session ID | Claude (short, unique) | POT-02 |
| B | Class | Claude, from the brief | Weekend glaze workshop |
| C | Start date | Claude, from the owner | 2026-12-12 |
| D | Start time | Claude (text) | 10:00 AM |
| E | End date (blank = same day) | Claude, for multi-day workshops and courses | 2026-12-13 |
| F | Schedule note | Claude | Sat and Sun, 10 AM to 3 PM |
| G | Location | Claude, from the owner | Clay Corner Studio, Unit 4 |
| H | What to bring | Claude, from the owner | 2 or 3 bisque pieces, an apron |
| I | Seats | Owner decides (teal) | 8 |
| J | Minimum (optional) | Owner decides (teal) | 4 |
| K | Teacher | Claude | Maya |
| L | Owner status | Owner decides (teal): Cancelled or blank | |
| M | Active sign-ups | **Formula**: sign-ups with a queue position | 3 |
| N | Booked | **Formula** | 3 |
| O | Seat offers open | **Formula**: Offer seat, Offer sent, Offer expired | 0 |
| P | Seats left | **Formula**: seats minus active sign-ups, never below 0 | 5 |
| Q | Waitlist | **Formula**: active sign-ups beyond the seats | 0 |
| R | Days to start | **Formula** | 9 |
| S | Status | **Formula**, rules below | Open |
| T | Attended | **Formula**: Attended = Yes | 0 |
| U | No-shows | **Formula**: Booked and Attended = No | 0 |
| V | Next on waitlist | **Formula**: first name of Waitlist 1 | |
| W | Sort helper | **Formula** (don't edit): feeds the "next 15 sessions" list | |

## Signups columns
| Col | Column | Who fills it | Example (fictional) |
|---|---|---|---|
| A | Sign-up # | Claude (S-001, S-002...) | S-012 |
| B | Session ID | Claude (dropdown from Sessions) | POT-01 |
| C | Class | **Formula** | Wheel throwing taster |
| D | Start date | **Formula** | 2026-12-05 |
| E | Days to start | **Formula** | 2 |
| F | Session status | **Formula** | Full |
| G | Signed up | Claude: the form or booking date | 2026-11-30 |
| H | First name | Claude (a child's first name for under 18s) | Lucy |
| I | Last initial | Claude | F |
| J | Email (a parent's email if under 18) | Claude | lucy@example.com |
| K | Under 18 | Owner or Claude from the form (teal): Yes or blank | |
| L | Parent or guardian first name | Claude, under 18s only | |
| M | Source | Claude | Google Form |
| N | Payment (from your own tool) | Claude, only what the tool's email or the owner says: Paid in my tool / Pay at the door / Free / Not paid yet / Refunded | Not paid yet |
| O | Joined as | Claude, once, when the row is added: Seat or Waitlist | Waitlist |
| P | Waitlist note sent | Claude, when really sent (C8) | 2026-11-30 |
| Q | Seat offer sent | Claude, when really sent (C8) | |
| R | Offer answer | Claude, from the reply: Yes / No / No answer | |
| S | Cancelled | Claude or owner: the date they cancelled | |
| T | Queue position | **Formula**: place in this session, in row order | 6 |
| U | Seat | **Formula**, rules below | Offer seat |
| V | Confirmation sent | Claude, when really sent (C8) | |
| W | 2-day reminder sent | Claude, when really sent (C8) | |
| X | 1-day reminder sent | Claude, when really sent (C8) | |
| Y | Attended | Owner or Claude from the owner's words (teal): Yes / No | |
| Z | Thank-you sent | Claude, when really sent (C8) | |
| AA | New class emails (Yes = said yes) | From the form's "tell me about new classes" box (teal) | Yes |
| AB | Opt-out | Yes = no more emails (teal; set on every row with that email) | |
| AC | Next step | **Formula**, rules below | Send seat offer |
| AD | Notes | Short notes; "see form" for anything the owner must read | see form |
| AE | Waitlist key | **Formula** (don't edit): feeds "Next on waitlist" | |
| AF | Active | **Formula** (don't edit): 1 when the row has a session and a name and isn't Cancelled or Passed; feeds the queue position | 1 |

## Seat rules (column U, in this order; `roster_tool.py` uses the same rules)
1. No session or no first name: blank.
2. Cancelled has a date: **Cancelled**.
3. Offer answer is No or No answer: **Passed**.
4. Session not on the Sessions tab, or the session has no seats: **Missing info**.
5. Queue position (column T) counts this row and every row above it for the same session that isn't Cancelled or Passed.
6. Position up to the seats:
   - joined as Waitlist and Offer answer isn't Yes: **Offer seat** (no offer sent yet), **Offer expired** (Today minus the offer date is at least the hold days), otherwise **Offer sent**;
   - otherwise **Booked**.
7. Position beyond the seats: **Waitlist n** (n = position minus seats).

## Session status rules (Sessions column S)
Cancelled (Owner status) · Missing info (no start date or no seats) · Finished (the end date, or the start date if there's no end date, is before Today) · Today or running (start date is Today or earlier) · Full (seats left = 0) · Under minimum (a minimum is set, active sign-ups are below it, and the class starts within the minimum check days) · Open.

## Next step rules (Signups column AC, in this order)
1. Opt-out = Yes: **Do not email**.
2. Seat Cancelled or Passed: blank.
3. Seat or session Missing info, or an unknown session: **Missing info**.
4. Session Cancelled: **Class cancelled: owner**.
5. No email: **No email: owner**.
6. Session Finished: Booked people: **Mark attendance** (Attended blank), **Send thank-you** (Attended = Yes, no thank-you yet), otherwise **Done**. Everyone else: **Done**.
7. Waitlist n: **Send waitlist note** (not sent yet) or **On waitlist**.
8. Offer seat: **Send seat offer**. Offer sent: **Waiting for answer**. Offer expired: **Offer expired: next**.
9. Booked without a confirmation: **Send confirmation**.
10. Session Today or running, or Days to start 0 or less: **Class today**.
11. Days to start up to the second reminder (default 1), 1-day reminder not sent, and the confirmation went out before that window: **Send 1-day reminder**.
12. Days to start above the second reminder and up to the first (default 2), neither reminder sent, and the confirmation went out before that window: **Send 2-day reminder**.
13. Otherwise: **Booked**.

## Never in the roster
Full message text, home addresses, phone numbers (unless the owner asks for a phone-only list), card or bank details, amounts owed, ID numbers, passwords, birth dates, schools, photos, health, allergy, support or pick-up details.

## Routes
- **Excel file** in the owner's Google Drive folder (Drive for desktop) or OneDrive, or `my-business/roster/Class_Roster.xlsx`. Filled with openpyxl from `my-business/.venv`; formulas stay in the file.
- **Google Sheets:** only if a tool in this session can edit Google Sheets cells (if available). Same tabs, columns and formulas.

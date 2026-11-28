# Donor sheet layout

File: `templates/Donor_Sheet_TEMPLATE.xlsx` (copy it, never edit the template itself). Sheets: START, GIFTS, DONORS, SUMMARY, LISTS. Headers on row 4, data from row 5 (GIFTS up to 1,000 gifts, DONORS up to 500 donors; add rows by copying the last formula row down if needed). **Teal headers** are typed by Claude or the organization. **Grey headers** are formulas: never type over them. Dates as real dates (shown YYYY-MM-DD).

## START (settings)
| Cell | Setting | Default |
|---|---|---|
| B4 | Organization | |
| B5 | Currency | |
| B6 | Approver(s) for every email | |
| B7 | Thank-you within (days) | 2 |
| B8 | Report date | `=TODAY()` |
| B9 | Statement year | `=YEAR(B8)` (type last year in January for statements) |
| B10 | Formal receipt letter for single gifts of at least (blank = every gift) | blank |
| B11 | Lapsed after (months with no gift) | 12 |

## GIFTS (one row per gift)
| Col | Column | Type | What goes in it / the rule | Example (fictional) |
|---|---|---|---|---|
| A | Gift # | typed | Running number, never reused | 12 |
| B | Date received | typed | Date of the completed gift | 2026-11-17 |
| C | Donor ID | typed | Must exist in DONORS | D008 |
| D | Donor name | formula | First + last name from DONORS, or "ID not in DONORS" | Tom Ashby |
| E | Amount | typed | The gift the donor gave; blank for in-kind goods | 25.00 |
| F | Gift type | dropdown | One-time · Monthly: first · Monthly: repeat · In-kind (goods) · Event or auction | One-time |
| G | Source | dropdown | PayPal · Stripe · Giving platform · Bank transfer · Cash · Cheque or check · Other | Stripe |
| H | Fund or campaign | typed | As donors see it | Winter appeal |
| I | Reference (last 6) | typed | Last 6 characters of the transaction ID, or the cheque number | ST90F3 |
| J | Thank-you due | formula | Date received + START B7 days | 2026-11-19 |
| K | Thank-you sent | typed | Date the thank-you appeared in Sent (or was posted) | |
| L | Thank-you status | formula | Sent (K filled) · Not needed (Monthly: repeat) · Skip: no contact (donor's Contact OK is No) · Overdue (report date after the due date) · Due | Overdue |
| M | Receipt letter | formula | No (donor's Receipt by is None) · Yes (in-kind) · Year-end only (Monthly: repeat) · Yes (no threshold set) · Yes if Amount is at least START B10, else Year-end only | Yes |
| N | Receipt # | typed | If the organization numbers receipts | 2026-011 |
| O | Receipt sent | typed | Date the receipt went out | |
| P | Receipt status | formula | Blank unless Receipt letter is Yes; then Sent (O filled) or To do | To do |
| Q | Year | formula | Year of Date received (used for statements) | 2026 |
| R | Notes | typed | Short: in-kind description, tribute name, "from email", "check: sponsorship" | |

## DONORS (one row per donor who gave)
| Col | Column | Type | What goes in it / the rule | Example (fictional) |
|---|---|---|---|---|
| A | Donor ID | typed | D001, D002... never reused. "ANON" row for loose cash | D008 |
| B | First name | typed | | Tom |
| C | Last name or organization | typed | | Ashby |
| D | Email | typed | Donor's own email, or blank | tom.a@example.com |
| E | Greeting | typed | How letters open | Hi Tom |
| F | Contact OK | dropdown | Yes / No. No = no thank-yous, notes or updates | Yes |
| G | Receipt by | dropdown | Email / Post / None | Email |
| H | Postal address | typed | **Only** if Receipt by is Post | |
| I | Gifts | formula | Number of GIFTS rows with this ID | 1 |
| J | First gift | formula | Earliest Date received (MINIFS) | 2026-11-17 |
| K | Last gift | formula | Latest Date received (MAXIFS) | 2026-11-17 |
| L | Total given | formula | Sum of Amount, all time | 25.00 |
| M | Given in statement year | formula | Sum of Amount where Year = START B9 | 25.00 |
| N | Status | formula | Do not contact (F is No) · No gifts yet · Lapsed (last gift before report date minus B11 months) · New (first gift in the last 90 days) · Active | New |
| O | Lapsed note sent | typed | Date of the last lapsed note | |
| P | Lapsed note | formula | Blank unless Lapsed; Note sent (O after the last gift) or Note to draft | |
| Q | Notes | typed | Short | First gift, winter appeal |

## SUMMARY
Report month (from START B8): gifts and total this month and last month, new donors this month, thank-yous overdue and due, receipt letters to do, active donors (incl. new), lapsed donors, lapsed with a note to draft, do not contact, total in the statement year, and a 12-month table (gifts, total) for the statement year.

**Never in the sheet:** card numbers or endings, bank account, routing, IBAN or sort code numbers, full transaction IDs, passwords, government ID or tax numbers, dates of birth, health or family details, phone numbers unless the owner asked, postal addresses for donors who don't get letters by post.

**Formulas need Excel 2019 or later, Microsoft 365, Google Sheets or LibreOffice** (MINIFS and MAXIFS). The kit's formulas were checked with a recalculation engine against the same rules worked out separately.
**Excel route:** created and updated with openpyxl from `my-org/.venv`. openpyxl writes values but doesn't recalculate, so Claude reads statuses by applying the rules above in Python (or after the owner opens and saves the file).
**Google Sheets route:** only if a tool in this session can edit Google Sheets cells (if available). Same columns and formulas.

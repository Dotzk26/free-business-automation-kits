# Customer working file layout

One row per customer (one email). File: `my-business/customers/customers.csv` (or `.xlsx` if the owner prefers to open it in Excel). Dates as YYYY-MM-DD in the owner's time zone. Written by W1, updated by W2, W3 and W7. The original export is never changed.

| Column | What goes in it | Example (fictional) |
|---|---|---|
| Customer # | Running number, never reused | 418 |
| First name | First name only (blank if unclear) | Priya |
| Email | Lower case | priya@example.com |
| First date | First visit or order | 2025-03-14 |
| Last date | Latest visit or order | 2026-08-02 |
| Visits | Number of visits or orders | 7 |
| Total spent | Optional, only if the owner wants VIPs by spend; never used in emails | 412.50 |
| Usually buys | Optional, a few words, only if the owner allows it in emails | Flat white, banana bread |
| Consent | yes / no / unknown | yes |
| Consent source | Where the yes came from | Shop checkout box |
| Source | Which export | Square customers 2026-11-03 |
| Email status | OK to email / Excluded / Do not email / No email address | OK to email |
| Segment | Active / One-time / Slipping / Lapsed / VIP quiet / Long gone | Slipping |
| Last win-back | Date of the last win-back email sent | 2026-11-04 |
| Win-backs (6 months) | 0, 1 or 2 | 1 |
| Last newsletter | Date of the last newsletter sent to them | 2026-11-04 |
| Came back | Date of a visit after a win-back email (counted, never claimed as caused) | 2026-11-19 |

**Never in this file:** phone numbers, street addresses, birthdays, card or bank details, ID numbers, passwords, health or allergy notes, staff notes, full order histories.

**do-not-email.csv:** `email, date added, how (app unsubscribe / reply / bounce / complaint / owner / export)`. Never remove rows unless the owner says the person opted back in themselves (note how).

**Segment CSVs (for the owner to import):** `first name, email` only.

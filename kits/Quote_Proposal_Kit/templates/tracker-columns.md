# Quote tracker layout

One row per quote (a new version updates the same row and the Version column). Sheet name: `Quotes`. Freeze the header row. Status as a dropdown. Dates as YYYY-MM-DD in the owner's time zone.

| Column | What goes in it | Example (fictional) |
|---|---|---|
| Quote # | Running number, never reused | Q-0015 |
| Version | v1, v2... | v2 |
| Date in | When the request arrived | 2026-11-20 09:12 |
| First name | First name only | Dana |
| Email or "paste" | The client's own email, or "paste" for app requests | dana@example.com |
| Channel | Email / Website form / [quote site] / Messenger / Instagram / WhatsApp / Phone / Site visit | Website form |
| Job | A few words, no private details | Bathroom refit, walk-in shower |
| Type | Quote / Proposal / Questions first | Quote |
| Total | The approved total, with currency (blank until calculated) | US$9,480 |
| Status | One of the statuses below | Sent |
| Sent | Date sent | 2026-11-21 |
| Viewed | Date if really known, else "not known" | not known |
| Valid until | From the price book's validity | 2026-12-21 |
| Check-in date | Sent date plus the owner's check-in days | 2026-11-26 |
| Check-in sent | Date, or blank | |
| Decision date | When accepted or declined | |
| Notes | Short; owner's notes welcome | Wants to start after Jan 10 |

**Statuses:** New · Waiting for info · Draft ready · Needs owner · Approved · Sent · Viewed · Accepted · Declined · No reply · Expired · Superseded · Do not contact

**Never in the tracker:** full message text, full street addresses (an area is enough), card or bank details, ID numbers, passwords, phone numbers unless the owner asked for them.

**Excel route:** `my-business/quotes/quotes.xlsx` (or in the owner's Drive or OneDrive folder). Created with openpyxl from `my-business/.venv`. Data validation list on Status. Column widths set so it reads well on a phone.
**Google Sheets route:** only if a tool in this session can edit Google Sheets cells (if available). Same columns.

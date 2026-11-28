# Lead sheet layout

One row per lead. Sheet name: `Leads`. Freeze the header row. Status as a dropdown. Dates as YYYY-MM-DD in the owner's time zone.

| Column | What goes in it | Example (fictional) |
|---|---|---|
| Lead # | Running number, never reused | 27 |
| Date in | When the inquiry arrived | 2026-11-20 09:12 |
| First name | First name only | Hannah |
| Email or "paste" | The lead's own email, or "paste" for app leads | hannah@example.com |
| Channel | Email / Website form / [booking site] / Messenger / Instagram / WhatsApp / SMS / Phone / Walk-in | Website form |
| Asked about | A few words, no private details | End of lease clean, 2 bed |
| Status | One of the statuses below | Draft ready |
| Last contact | Date of our last message (or theirs) | 2026-11-20 |
| Next step | One clear next action | Owner approves reply |
| Next date | When the next step is due | 2026-11-20 |
| Follow-ups sent | 0, 1 or 2 | 0 |
| Notes | Short, owner's notes welcome | Wants Saturday if possible |

**Statuses:** New · Draft ready · Replied · Follow-up 1 sent · Follow-up 2 sent · Replied by lead · Booked · Won · Lost · Gone quiet · Do not contact · Needs owner

**Never in the sheet:** full message text, health details, card or bank details, ID numbers, passwords, full street addresses (an area or suburb is enough), phone numbers unless the owner asked for them.

**Excel route:** `my-business/leads/leads.xlsx` (or in the owner's Drive or OneDrive folder). Created with openpyxl from `my-business/.venv`. Data validation list on Status. Column widths set so it reads well on a phone.
**Google Sheets route:** only if a tool in this session can edit Google Sheets cells (if available). Same columns.

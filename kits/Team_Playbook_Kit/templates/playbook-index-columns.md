# Playbook index layout

One row per document. Sheet name: `Index`. Freeze the header row. Status as a dropdown. Dates as YYYY-MM-DD in the owner's time zone.

| Column | What goes in it | Example (fictional) |
|---|---|---|
| # | Running number, never reused | SOP-03 |
| Type | SOP / Onboarding plan / Handbook / Other | SOP |
| Title | Short task name | Closing the kitchen |
| Role(s) | Who uses it | Cook, Kitchen porter |
| Version | 1.0, 1.1, 2.0 | 1.1 |
| Status | Draft / Waiting for OK / Approved / Retired | Approved |
| Approved by | Owner or named approver | Owner |
| Approved on | Date | 2026-11-20 |
| Last reviewed | Date of the last "still true? yes" or approval | 2026-11-20 |
| Next review | Last reviewed + 90 days (or the RULES cycle) | 2027-02-18 |
| Open questions | Number of "[owner to confirm]" points | 0 |
| Shared | Date and route (Staff copies / chat / printed) | 2026-11-21, printed |
| File | File name or link | SOP-03-closing-the-kitchen-v1.1.docx |
| Notes | Short, owner's notes welcome | New fryer from Dec |

**Statuses:** Draft · Waiting for OK · Approved · Retired

**Never in the index:** staff personal details, pay, codes, performance notes, quiz scores.

**Word route:** `Playbook Index.xlsx` in the playbook folder, created with openpyxl from `my-business/.venv`. Data validation list on Status. Column widths set so it reads well on a phone.
**Markdown route:** `Playbook Index.md`, the same columns as a table.

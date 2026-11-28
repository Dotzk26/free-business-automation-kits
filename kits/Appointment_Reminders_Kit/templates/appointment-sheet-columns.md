# Appointment sheet layout

One workbook, two tabs. Freeze the header rows. Status as a dropdown. Dates as YYYY-MM-DD and times in the owner's time zone.

## Tab 1: Appointments (one row per appointment)
| Column | What goes in it | Example (fictional) |
|---|---|---|
| Appt # | Running number, never reused | 118 |
| Date | Appointment date | 2026-11-21 |
| Time | Start time | 14:00 |
| First name | First name only | Ana |
| Contact | Client's email, or "paste" (app client), or "tool" (booking tool sends reminders) | ana@example.com |
| Service label | The label used in messages (clinics: neutral) | Cut and colour |
| Staff | Staff first name, if several | Leo |
| Source | Calendar / [booking tool] email / Export / Owner | Calendar |
| Reminder route | Claude / tool / paste | Claude |
| 48h | Date sent, "skipped (booked late)", or blank | 2026-11-19 |
| 24h | Date sent, "reschedule offer", or blank | 2026-11-20 |
| Confirmed | Yes / No / blank | Yes |
| Status | One of the statuses below | Confirmed |
| Next step | One clear next action | 24h reminder Nov 20 |
| Notes | Short, owner's notes welcome; "No reminders" goes here | Prefers window seat |

**Statuses:** Booked · Reminder 1 sent · Confirmed · Reminder 2 sent · Reschedule offered · Change requested · Rescheduled · Cancelled · Late cancel · No-show · Attended · Not marked · Check · Needs owner

## Tab 2: No-show log (one row per no-show or late cancel)
| Column | What goes in it | Example (fictional) |
|---|---|---|
| Log # | Running number | 9 |
| Date | Appointment date | 2026-11-18 |
| Appt # | Link to the Appointments row | 104 |
| First name | First name only | Sam |
| Type | No-show / Late cancel | No-show |
| Notice given | Hours before (late cancels only) | |
| Count in last 90 days | This client's entries in 90 days, including this one | 1 |
| Rebook drafted | Date, or "Needs owner", or "no" | 2026-11-19 |
| Rebooked | Date of the new appointment, or blank | 2026-11-26 |
| Notes | Owner only; no health reasons | |

**Never in the workbook:** symptoms, conditions, treatments or any health details, full message text, card or bank details, ID numbers, passwords, full street addresses (an area is enough for home visits), phone numbers unless the owner asked, fee amounts.

**Excel route:** `my-business/appointments/appointments.xlsx` (or in the owner's Drive or OneDrive folder). Created with openpyxl from `my-business/.venv`. Data validation list on Status and Type. Column widths set so it reads well on a phone.
**Google Sheets route:** only if a tool in this session can edit Google Sheets cells (if available). Same tabs and columns.

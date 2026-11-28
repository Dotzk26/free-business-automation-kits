# Onboarding tracker layout

File: a copy of `templates/Onboarding_TRACKER_TEMPLATE.xlsx` saved as `onboarding-tracker.xlsx`. Never edit the template itself. Tabs: **Start**, **Dashboard**, **Clients**, **Intake items**, **Messages**. Header row 4, data from row 5. Dates as dates (YYYY-MM-DD shown) in the owner's time zone. Works in Excel and in Google Sheets (if the owner imports it).

Claude updates it with `my-business/tracker/onboard_tool.py` (openpyxl can't calculate formulas, so the tool works out the formula columns with the same rules). Never type over the grey formula columns.

## Start tab (yellow cells, the owner's settings)
| Cell | Setting | Default |
|---|---|---|
| B4 | Business name | |
| B5 | Language for client emails | English |
| B6 | Today | `=TODAY()` (only change it to look ahead, then put it back) |
| B7 | Intake reminder every (days) | 3 |
| B8 | Max intake reminders | 3 (never more than 5) |
| B9 | Day-7 check-in after (days) | 7 |
| B10 | Day-30 check-in after (days) | 30 |

## Clients tab (one row per new client)
| Col | Column | Who fills it | Example (fictional) |
|---|---|---|---|
| A | Client ID | tool (C-001, C-002...; never reused) | C-007 |
| B | Client (name or business) | Claude | Rosa Bakery |
| C | Service or package | Claude | Small business website |
| D | Email | Claude | rosa@example.com |
| E | Yes date | Claude | 2027-03-01 |
| F | How the yes came | Claude: Owner told Claude · Signed or accepted email · Client email (owner confirmed) · Paste · Other | Signed or accepted email |
| G | Client folder link | Claude (O3) | drive link |
| H | Welcome sent | Claude after O8 | 2027-03-01 |
| I | Intake sent | Claude after O8 (usually with the welcome) | 2027-03-01 |
| J | Intake reminders sent | Claude after O8 | 1 |
| K | Last intake reminder | Claude after O8 | 2027-03-04 |
| L | Kickoff date | Claude after the owner approved the invite | 2027-03-05 |
| M | Kickoff confirmed? | Claude: Yes / No | Yes |
| N | Start date | **owner decides** (`--owner-words`) | 2027-03-08 |
| O | Day-7 check-in sent | Claude after O8 | |
| P | Day-30 check-in sent | Claude after O8 | |
| Q | Paused? | **owner decides**: Yes / blank | |
| R | Notes | Claude or owner | Started from e-sign email |
| S | Intake items | formula: items for this client, minus Not needed | 6 |
| T | Received | formula | 4 |
| U | Missing | formula: S minus T | 2 |
| V | Next intake reminder | formula: (Last intake reminder, or Intake sent) + gap, only if items are missing and reminders are left | 2027-03-07 |
| W | Day-7 check-in date | formula: Start date (or Kickoff date) + 7 | 2027-03-15 |
| X | Day-30 check-in date | formula: Start date (or Kickoff date) + 30 | 2027-04-07 |
| Y | Stage | formula (below) | Waiting on intake |
| Z | Next date | formula: the earliest of the next reminder and the next check-in | 2027-03-07 |
| AA | Days since yes | formula | 6 |

## Stage (checked in this order; the first that fits wins)
1. **Paused**: Paused? = Yes.
2. **Complete**: day-30 check-in sent.
3. **New: make folder**: no folder link yet.
4. **Welcome to send**: folder made, welcome not sent.
5. **Owner to call**: items still missing and all reminders used. Claude drafts no more reminders.
6. **Intake reminder due**: next intake reminder date is today or earlier.
7. **Day-7 check-in due**: day-7 date reached, not sent.
8. **Day-30 check-in due**: day-7 sent, day-30 date reached.
9. **Kickoff to book**: kickoff not confirmed.
10. **Waiting on intake**: items still missing, next reminder not due yet.
11. **Ready to start**: kickoff confirmed, intake complete, day-7 not due yet.
12. **Settling in**: day-7 sent, day-30 not due yet.

No Start date and no Kickoff date means no check-in is due yet.

## Intake items tab (one row per thing needed from a client)
| Col | Column | Notes |
|---|---|---|
| A | Client ID | must match the Clients tab |
| B | Item # | 1, 2, 3... per client (tool) |
| C | Client (looked up) | formula; shows "ID not found" if the ID is wrong |
| D | What we need | from the intake checklist, short ("Brand files (logo, colors, fonts)") |
| E | Secure route only? | Yes for sensitive items: owner's portal or private folder only |
| F | Status | Missing · Received · Not needed (owner only) |
| G | Date received | |
| H | How it arrived | Form · Email · Drive folder · Call or chat · Other |
| I | Notes | short; owner's words are added by the tool |

## Messages tab
Date · Client ID · Message (Welcome, Kickoff invite, Intake reminder 1 to 5, Day-7 check-in, Day-30 check-in, Other) · Approved with (owner's words) · Sent by (Owner / Claude) · Notes.

## Dashboard tab
Clients per stage, all clients, onboarding now, intake items missing and received, kickoffs in the next 7 days, actions due today or earlier, Owner to call.

**Never in the tracker:** passwords, ID, tax, card or bank numbers, health details, amounts owed, full message text or form answers, full street addresses, phone numbers unless the owner asked for them.

**Google Sheets route:** only if a tool in this session can edit Google Sheets cells (if available). Same tabs and columns; the formulas work in Google Sheets.

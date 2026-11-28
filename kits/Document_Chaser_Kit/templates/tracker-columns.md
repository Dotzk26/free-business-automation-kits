# Tracker layout (Chaser_TEMPLATE.xlsx)

One Excel file, which also opens in Google Sheets and on the phone. Dates as YYYY-MM-DD. Grey headers are formulas: never type over them. Teal headers are the owner's decisions. All writes go through `chaser_tool.py`.

## Tabs
| Tab | What it holds |
|---|---|
| Start | Practice name, client email language, Today (=TODAY()), default reminder gap (5 days) and maximum (4) |
| Dashboard | Clients by status, documents needed / received / to confirm / missing, % received, reminders due today, and the open clients list (nearest deadline first) |
| Clients | One row per client job |
| Items | One row per document needed from a client |
| To confirm | Files Claude couldn't match for sure, with the owner's answers |
| Reminders log | Every email that went out (number 0 = first request), with the owner's approval words |
| Lists | Dropdown values (add your services in column A) |

## Clients tab (row 4 headers, data from row 5)
| Column | What goes in it | Example (fictional) |
|---|---|---|
| Client ID | C-001, never reused | C-004 |
| Client (name or reference) | Name or the practice's own reference | Okafor household |
| Service | From the owner's services | Individual tax return |
| Checklist used | Which of the owner's checklists | Individual return (US) |
| Email | The client's own email for reminders | okafor.family@example.com |
| Upload route | Client portal / Shared Drive folder / Email / In person or post / Mixed | Client portal |
| Folder or portal link | The client's folder link, or "Owner's client portal" | Owner's client portal |
| Deadline for documents (owner) | Only if the owner set one | 2027-03-15 |
| First request sent | Date of reminder # 0 (set by log-reminder) | 2027-01-25 |
| Reminders sent | 0 to the maximum (set by log-reminder) | 3 |
| Last reminder sent | Date (set by log-reminder) | 2027-02-08 |
| Reminder every (owner) | Blank = Start tab | 7 |
| Max reminders (owner) | Blank = Start tab | |
| Paused? (owner) | Yes to stop drafts for this client | |
| Items needed (f) | Items rows for this client, minus Not needed | 7 |
| Received (f) | Items with status Received | 3 |
| To confirm (f) | Items with status To confirm | 1 |
| Missing (f) | Needed minus received minus to confirm (blank status counts as missing) | 3 |
| % received (f) | Received / needed | 43% |
| Days to deadline (f) | Deadline minus today | 28 |
| Next reminder date (f) | Last reminder (or first request) + gap; blank if nothing is missing, paused, not requested yet, or the maximum is used | 2027-02-15 |
| Reminder due? (f) | Yes when the next reminder date is today or earlier | Yes |
| Status (f) | See below | Reminder due |
| Notes | Short; co-client emails, client language, owner's notes | Spouse also sends files |

**Status (first match wins):** Paused · No checklist (no items, or all Not needed) · Complete (nothing missing, nothing to confirm) · Confirm files (only To confirm items left) · Not requested (first request not sent) · Overdue (deadline passed) · Owner to call (maximum reminders used) · Reminder due · Waiting.

## Items tab (row 4 headers, data from row 5)
| Column | What goes in it | Example (fictional) |
|---|---|---|
| Client ID | Same as on the Clients tab | C-004 |
| Item # | 1, 2, 3 within the client | 4 |
| Client (f) | Looked up from Clients ("ID not found" if the ID is wrong) | Okafor household |
| Document | The document's name | Form 1098 mortgage interest statement |
| Detail | Period or which account, in words; never numbers | Tax year 2026 |
| Required? | Required / If applicable | If applicable |
| Sensitive: portal or folder only | Yes = never ask for it by email | |
| Status | Missing / Received / To confirm / Not needed | To confirm |
| Date received | When it arrived | 2027-02-14 |
| Where it arrived | Drive folder / Gmail / Client portal / Paper / Other | Gmail |
| File name | Shortened; long numbers removed by the tool | IMG_scan.heic |
| Checked by | Claude match / Owner | |
| Notes | Short | See To confirm #1 |
| Outstanding? (f) | Yes unless Received or Not needed | Yes |

**Every Items row needs a Client ID and a Document name.** Only the owner marks an item Not needed, or moves a To confirm item to Received.

**Never in the tracker:** document contents, amounts, incomes, balances, ID numbers, account numbers, tax numbers, dates of birth, passwords, health details, full home addresses.

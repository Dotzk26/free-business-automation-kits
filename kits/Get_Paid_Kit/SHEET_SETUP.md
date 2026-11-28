# SHEET SETUP: the invoices sheet (core part of this kit)

**What the owner gets:** one clean sheet with every open invoice: who, how much, when it's due, what's been sent, and what happens next. It opens on the phone. Claude keeps it up to date; the owner can edit it too.

## Pick the format (ask the owner, in plain words)
| Option | When to pick it | How Claude edits it |
|---|---|---|
| **A. Excel file in a synced Google Drive folder (recommended)** | Most owners. Works on Windows and Mac, opens in Google Sheets or the Drive app on the phone, and Claude can edit it reliably. | `Invoices.xlsx` in `Get Paid/` inside the owner's Google Drive for desktop folder. Claude edits it locally with Python (`openpyxl`) in the kit's venv. |
| **B. Native Google Sheet** | The owner already lives in Google Sheets and wants to keep a native Sheet. | Only if this session has a tool that can **edit** Google Sheets cells (check in SETUP Stage 0.3). The Drive connector can read Sheets; reading alone isn't enough to keep it updated. If no edit tool is present, explain and use option A (the owner can still open it in Google Sheets). |
| **C. Excel file on this computer only** | The owner doesn't use Google Drive, or uses Excel / Microsoft 365 daily. | `Invoices.xlsx` in `my-business/` or the owner's OneDrive folder. Same Python editing as A. |
| **D. The owner's existing sheet** | They already track invoices in a sheet they like. | Back it up, then add only the missing columns at the right end (never reorder or rename theirs). Edited the same way as A, B or C depending on its type. |

**Excel and Google Sheets both work.** If the file is open on the owner's computer in Excel while Claude edits, Claude's save can fail or be overwritten: Claude checks for an Excel lock file (`~$Invoices.xlsx`) first and asks the owner to close it, or waits and tries at the next run.

## Tools (Claude does it; ask before each install)
- Python 3 (Windows: `python --version`; Mac: check `xcode-select -p` first, see SETUP.md). If missing on Windows: `winget install -e --id Python.Python.3.12` with the owner's OK. On Mac, Command Line Tools provide Python 3.
- A kit venv: Windows `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl`. Mac: `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl`.
- Optional, for reading invoice PDFs that the owner saved to a folder: `pypdf` in the same venv (`... -m pip install pypdf`). Scanned PDFs (pictures of paper) may not have readable text; Claude can look at the page as an image instead, or ask the owner.

## The columns (tab "Invoices")
| Column | What goes in it | Who fills it |
|---|---|---|
| Invoice no. | exactly as on the invoice (INV-104) | Claude from the source, owner checks |
| Client | company or person | Claude, owner checks |
| Billing contact | first name of the person who pays | Claude, owner checks |
| Email | the billing email the invoice went to | Claude from the sent email |
| Reminder language | default from the brief; change per client | Claude / owner |
| Issue date | | Claude |
| Due date | from the invoice; if missing, issue date + the owner's standard terms (flagged "due date estimated") | Claude, owner checks |
| Currency | USD, EUR, GBP, AUD, PHP... | Claude |
| Amount | total as on the invoice | Claude, owner checks |
| Paid so far | only what the owner confirms | Owner (Claude writes what the owner says) |
| Balance | formula: Amount minus Paid so far | formula |
| Days overdue | formula: today minus Due date when Balance is above 0, else blank | formula |
| Status | see the list below | Claude / owner |
| Last reminder | type and date (e.g. "Standard, 2026-11-20") | Claude |
| Next reminder | type and date from the ladder | Claude |
| Source | Gmail sent / owner's sheet / export file name | Claude |
| Link | Gmail message link or file path of the invoice | Claude |
| Notes | anything the owner says ("pays on the 1st", "PO number needed") | Owner / Claude |
| Checked by owner | yes / blank | Owner |

Second tab **"Reminders log"**: date, invoice no., client, reminder type, approved (time and the owner's words), sent by (owner / Claude), result.
Third tab **"Clients"** (optional): client, billing contact, email, language, tone (friendly / standard), "Stop" yes/no, notes.

## Statuses (use exactly these)
- **Check**: Claude added it; the owner hasn't confirmed the row yet. No reminders until the owner checks it.
- **Open**: not due yet.
- **Due soon**: due within the "before" days in the ladder.
- **Due today**
- **Overdue**
- **Final notice sent**: the ladder is finished; no more automated reminders.
- **Payment reported**: the client says they paid, or a payment email was seen; waiting for the owner to confirm. Reminders paused.
- **Part paid**: the owner confirmed a part payment; reminders continue for the balance only if the owner says so.
- **Paid**: the owner confirmed. Reminders stop. Row stays (never deleted); it can move to a "Paid" tab at month end if the owner wants.
- **On hold**: dispute, question, payment plan or the owner said wait. No reminders until the owner says so.
- **Stop**: the client asked to stop. No reminders ever, for that client.
- **Written off / Cancelled**: only when the owner says so.

## Look
- Freeze the header row, filter on, dates in the owner's format, currency columns with 2 decimals.
- Soft colors only on the Status column (Overdue light red, Due soon light yellow, Paid light green). No colors elsewhere unless the owner wants them.
- A small **"Summary"** tab: total owed by currency, overdue by currency, number of invoices per status. Formulas only; Claude doesn't overwrite them.

## Test
1. Make the sheet with 3 rows from the owner's real open invoices (or fictional rows in DRY RUN).
2. Ask the owner to open it on the phone (Drive app or Google Sheets) and on the computer.
3. Change one status together ("mark INV-104 paid") and check the Summary tab updates.
4. Record the sheet's full path (or Google Sheet link) in setup-status.md and RULES.md.

## Limits to tell the owner upfront
- Claude only knows a client paid when the owner says so (or a client email says so, which is still checked with the owner). It doesn't see the bank.
- The sheet is as right as the invoices it came from. Every new row starts as "Check" until the owner confirms it.
- If the owner edits the sheet at the same moment Claude saves it, one change can be lost. Claude backs up before saving and tells the owner if something didn't save.

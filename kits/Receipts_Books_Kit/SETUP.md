# SETUP: how Claude sets up the owner's receipts and books

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **3 test receipts read correctly, the sheet filled with a first batch, and the nightly run scheduled**, in about 60 minutes for a first-timer. The owner only answers questions, snaps a few receipts, and clicks Allow/Connect. They never write instructions.

Order: **0 Computer, 1 Google Drive and receipt folders, 2 The 3-receipt test, 3 Business brief and categories, 4 The sheet, 5 First real batch, 6 Schedule and wrap up**

Use the owner's **language** for talking, and their **currency** and **date style** everywhere. The examples in this kit use several currencies; adapt them.

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min). It provides Python 3 |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed; use official installers |
| Python packages (for the Excel sheet) | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl pillow` (add `pillow-heif` only if HEIC photos need converting) | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl pillow` |

Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your receipts and books helper. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your Drive and test with 3 receipts, I learn your business and make your sheet, then it runs every night). Note their **timezone**, **home currency** and **date style** (day/month or month/day). Ask if unsure; don't assume a country.

Say the two promises once, plainly: "I never pay or move money and never log in to your bank. And I record and summarize; your accountant decides categories and deductions."

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed. This kit is light: any working Windows or Mac is enough. Note free disk (receipts are small; 2 GB free is plenty) and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- your own file-reading tool can open local image files (it's how receipts are read; the real proof is the Stage 2 test);
- a Google Drive connector (search, links, creating folders; it skips images when reading, so it is a helper, not the reader);
- a Gmail connector (for e-receipts and month-end drafts; optional);
- a scheduled-tasks tool. **Required** for the nightly run. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the summary reaches their phone).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake at task times
Explain: the nightly run only works while the computer is on, awake, and the Claude app is open.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: keep the lid open and plugged in at task times (HELP.md, "Laptop lid closed or on battery").
- If the Claude app has a "keep computer awake" option, point them to it.
- Ask which **days and hours** the computer is usually on. The run takes a few minutes, so any regular time works (e.g. 10 PM, or lunch).

Mark Stage 0 done.

---

## Stage 1: Google Drive and the receipt folders (about 10 min)
Read `blocks/R1_receipt_inbox.md` and `READING_SETUP.md`, "Before the test".

1. **Phone:** the owner installs the **Google Drive** app (signed in to the business account) if they don't have it.
2. **Computer: Google Drive for desktop is required** for this kit (official, from google.com/drive/download), because receipts are read from the synced folder. Ask before installing. Windows: `winget install -e --id Google.GoogleDrive` (they click Yes on the admin prompt and sign in themselves); Mac: give them the official download link. Same Google account as the phone.
3. **Also connect the Google Drive connector** if they want (Claude app: Settings, Connectors, Google Drive, Connect, then Allow). It helps with receipt links and search. New tools often appear only in a **new chat**; if so, tell them to open a new chat in this folder and say "set me up".
4. **Ask about payers** (R1 question 2), then **create the folders** in the synced Drive folder:
   ```
   Receipts and Books/
     Receipts Inbox/   (+ payer subfolders if wanted)
     Income Inbox/
     Receipts Done/
     Income Done/
     Books/
       Summaries/
       Month-end/
       Backups/
     Quick entries     (an empty text file or Google Doc)
   ```
5. The owner makes `Receipts and Books` **available offline** (right-click, Google Drive, Available offline). Show where; they click.
6. On the phone, help them **star** `Receipts Inbox` or add it to the home screen (if their Drive app allows it), so snapping takes two taps.

Save the exact paths in setup-status.md. Mark Stage 1 done.

---

## Stage 2: The 3-receipt test (about 10 min, never skipped)
Follow `READING_SETUP.md`, "The 3-receipt test", exactly.
1. The owner snaps 2 paper receipts with the Drive app into `Receipts Inbox` and forwards or saves 1 e-receipt (if they have one).
2. Find them in the synced folder on the computer and open each with your own file-reading tool. Read date, vendor, total, tax shown, payment words, currency, confidence.
3. The owner confirms each field against the paper.
4. Passed: record **Route A** (and Route C if the e-receipt worked). Failed: "If images can't be read", one step at a time, then retest. Still failing: Route B (scan to PDF) and test again; then Route D.
5. Give the photo tips (READING_SETUP.md) once.
6. Write the result in setup-status.md: routes that passed, file types, what was corrected.

If nothing can be read on this computer, say so honestly before going on, and offer to continue with Route D or to stop (7-day setup guarantee in TERMS.md).

Mark Stage 2 done.

---

## Stage 3: The business brief and categories (about 15 min)
Copy `business-briefs/BLANK_business_brief.md` to `my-business/business-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form. You can show one of the fictional samples in `business-briefs/` if they want to see a finished brief (say it's a made-up example).

1. "What's your business, and how do customers pay you?"
2. "Where does money come in?" (R6 question 1; one row per day or per sale)
3. "What do you usually spend on?" Then show `categories/STARTER_categories.md`: keep, rename, add, remove. "Has your accountant given you a category list? If yes, I'll use theirs exactly." Remind once: "Your accountant decides categories and deductions."
4. "Which shops or companies do you buy from most, and what's each for?" (vendor rules)
5. "Who pays for business things, and how?" (payment nicknames in words, default, staff pay-backs; **no card or account numbers**)
6. "Do your receipts show tax (VAT, GST, sales tax)? Should I copy it when it's printed?"
7. "Any costs that repeat on purpose?" (repeats OK list)
8. "Do you sometimes buy personal things on the business card, or business things on a personal one?"
9. "Do you have an accountant? What do they like to receive, and which day of the month?" (R8)
10. "Nightly or weekly summary? How should it reach you? Any heads-up amounts?" (R7)
11. "How do you want to answer the Please check list?" (R5)

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: The sheet (about 10 min)
Read `blocks/R4_fill_the_sheet.md`.
1. Explain the two places the sheet can live (R4, "Where the sheet lives") and recommend **A, the Excel file in the synced folder**. If the owner already has a sheet they love, offer to use theirs instead: back it up first, map their columns, and add only the missing ones at the far right with their OK.
2. On a yes to install, create the venv and install `openpyxl` (commands table).
3. Copy `templates/Income_and_Expenses_TEMPLATE.xlsx` to `Receipts and Books/Books/Income_and_Expenses_<year>.xlsx`. With openpyxl, fill the **Start here** tab (business name, home currency, year) and replace the **Categories** tab rows with the owner's list and paid-by list from the brief (keep the tab's layout; the summary and dropdowns read from it).
4. Route B only: test whether the Drive connector can add one row to a Google Sheet. If not, stay on A and say so.
5. Open it with the owner on the phone (Drive app, tap the file; it opens in Google Sheets or Excel) and on the computer. Show the 4 tabs in one sentence each.
6. Copy `templates/books-RULES.md` to `my-business/books/RULES.md` and fill it from the brief (exact paths, routes, sheet location, categories, vendor rules, payers, repeats OK, summary mode, thresholds, accountant format, trust levels).

Mark Stage 4 done.

---

## Stage 5: The first real batch (about 10 min)
1. Add the 3 test receipts for real (R2 to R5), then move them (R1).
2. Ask the owner to snap **5 to 15 more receipts** from this month (or drop an income export). Run R1 to R6 once, by hand, while the owner watches.
3. Show the new rows, the Please check list and the Monthly Summary. Ask: "Is this right? What would you change?" Save every correction as a vendor rule or RULES.md note. Repeat until they're happy.
4. Practice answering one Please check item the way they'll do it later.
5. Run R7 once (summary through the chosen channel) and a TEST month-end pack (R8) so they see what the accountant would get.
6. Older receipts (earlier months or the whole year): plan a catch-up, a batch of about 30 per night until done, written into RULES.md. Don't do it all at once.

Mark Stage 5 done.

---

## Stage 6: Schedule and wrap up (about 5 min)
1. Fill `templates/nightly-run-task.md` into `my-business/books/TASK-1-nightly-run.md` (R1 to R7). Pick the time with the owner inside their computer-on hours (e.g. 10 PM). Check that no "[" placeholder remains.
2. Fill `templates/month-end-task.md` into `my-business/books/TASK-2-month-end.md` (R8), monthly on the chosen day (default the 3rd), at a time after the nightly run.
3. Fill `templates/weekly-check-task.md` into `my-business/books/TASK-3-weekly-check.md` (R9 plus the weekly summary if R7 is weekly).
4. **Tell the owner first:** "I'm about to schedule 3 tasks: the nightly run at [time], the month-end pack on the [day], and the weekly check on [day]. They only read receipts and update your own sheet; nothing is paid or sent. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local timezone, inside their computer-on hours.
5. Tell them the 5 things to remember:
   - snap receipts into `Receipts Inbox` the same day (thermal paper fades);
   - forward e-receipts the way we set up, or save the PDF to the inbox;
   - keep the computer on and the Claude app open at the nightly time;
   - answer the Please check list when it shows up (a few seconds each);
   - your accountant decides categories and deductions; say "change my categories" anytime.
6. Mention the 2 bonus automations (mileage and trip log, subscriptions and bills) and say you'll offer them after the first month-end pack.
7. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first month-end pack:** offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits best.
- **"Change my categories / add a vendor rule / new card"**: edit the Categories tab (rows only, keep the layout) and RULES.md; show the change; test with one receipt. Old rows keep their old category unless the owner asks to re-label specific rows.
- **"Summary weekly instead of nightly" / "change the time"**: update RULES.md and the TASK files, then the scheduled tasks.
- **"New year"**: copy the template to `Income_and_Expenses_<new year>.xlsx` with the same categories; the old file stays as it is.
- **"Make the month-end pack now"**: run R8 for the month the owner names.
- **"Let Claude send the pack"**: follow safety_rules.md, "Moving up". Confirm in plain words what will now happen.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

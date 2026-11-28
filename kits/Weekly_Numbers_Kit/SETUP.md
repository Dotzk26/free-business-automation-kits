# SETUP: how Claude sets up the owner's weekly numbers

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the KPI sheet filled with the last few weeks, the first 5-line report approved and the Monday run scheduled**, in about 45 to 60 minutes for a first-timer. The owner only answers questions, downloads a few exports, clicks Connect and Allow, and says what looks right. They never write instructions or formulas.

Order: **0 Computer, 1 Numbers folder and sheet, 2 Sources, 3 Numbers brief, 4 Backfill the last weeks, 5 First report, 6 Schedule and wrap up**

Use the owner's **language** for talking and reports. Use their **currency** and **time zone** everywhere (examples in this kit use US$, £ and A$; adapt them). The week runs **Monday to Sunday** unless the owner's business week is different (save it in RULES.md).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (recommended, so the sheet opens on the phone) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| OneDrive (alternative to Drive) | `Test-Path "$env:USERPROFILE\OneDrive"` | `ls ~/Library/CloudStorage/` (a `OneDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python packages for the sheet and exports | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl` |

Python and openpyxl are needed to write the KPI sheet and to read large exports reliably. Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your weekly numbers. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we find where your numbers live, I build your weekly sheet and fill the last few weeks with you, then every Monday you get 5 lines). Note their **time zone**, **currency** and **business week** (ask if unsure; don't assume any country).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. This kit is light: any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop, OneDrive and Excel are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (search and read mail; needed only to count inquiries or read emailed reports);
- a **Google Calendar** connector (list events; needed only to count bookings);
- a **Google Drive** connector (search and read files; helpful but not required when Drive for desktop is installed);
- any connector for a sales, payment, shop or ads tool (if available in this session, for example a store, payments or accounting connector). Note it; use it **read-only** in Stage 2;
- a **scheduled-tasks** tool. **Required** for the Monday run. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the report reaches their phone).
Record what's present. Don't connect or install anything yet.

### 0.4 Pick the run time
Explain: the Monday run only happens while the computer is on, awake, and the Claude app is open. If the computer is off at that time, the run happens at the next chance (HELP.md, "Task didn't run").
- Ask: "When is your computer usually on on Mondays?" Suggest a time after they normally drop the exports, for example 10 AM.
- Show where to change sleep if needed (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep.
  - Mac: System Settings, Battery (or Energy), Options.
  - Laptops: HELP.md, "Laptop lid closed or on battery".
- If the Claude app has a "keep computer awake" option, point them to it.

Mark Stage 0 done.

---

## Stage 1: The numbers folder and the KPI sheet (about 5 min)
Read `blocks/N1_numbers_inbox.md`, `blocks/N3_fill_kpi_sheet.md` and `templates/kpi-sheet-columns.md` now.

1. **Where should it live?** Offer in plain words:
   - **Google Drive folder** (recommended if Drive for desktop is installed): opens on the phone in the Drive or Sheets app.
   - **OneDrive folder**: opens on the phone in the Excel app.
   - **This computer only**: `my-business/numbers/`.
2. Ask before creating, then make this folder (names in the owner's language if they like):
   ```
   Weekly Numbers/
     Inbox/          <- the owner drops last week's exports here
     Done/           <- Claude moves read exports here, one folder per week (YYYY-MM-DD = the Monday)
     Reports/        <- weekly reports and month reviews (copies the owner can open on the phone)
     Backups/        <- dated copies of the KPI sheet
     Weekly_Numbers.xlsx
   ```
3. Ask before installing Python or openpyxl (the table above). Then copy `templates/Weekly_KPI_TEMPLATE.xlsx` to `Weekly Numbers/Weekly_Numbers.xlsx` and fill the **Start** tab: business name, currency, year, the "up or down" threshold (default 10%), and up to 2 custom numbers if they want them (for example "New reviews", "Website visits", "Covers", "Classes taught").
4. If they already keep a numbers sheet: **back it up first** (copy with the date in the name), then ask whether to keep using theirs (Claude adds a matching weekly row there instead) or switch to the kit's sheet. Never overwrite their data.
5. Show them the sheet: Start, Weeks, Dashboard, Months. One line each.

Save the folder and sheet paths in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Where the numbers come from (about 15 min)
Read `SOURCES.md` now. Go through the sources **one at a time**. Only set up the ones the owner really has. For each: name the app, pick the route, test it once, save it in the source table in setup-status.md.

1. **Sales:** "Where do you see your sales?" (POS or till app, online shop, marketplace, booking app with payments, invoices, a sheet). Route from SOURCES.md: drop folder export, the app's own scheduled email report, or a read-only connector (if available). Ask them to download **one** export of last week now and drop it in `Inbox/`. Read it together: which column is the date, which is the amount, which rows are refunds, fees or tips, which currency.
2. **Shop or booking dashboard** (if different from sales): orders, visits, bookings, conversion, if available in their export.
3. **Ad spend:** "Do you pay for ads?" Which platforms. The owner exports the spend report (date range = last week) or the platform emails it. Claude never logs in to ads accounts.
4. **Inquiries (Gmail):** only if they want inquiries counted. Connect Gmail (Claude app, Settings, Connectors, Gmail, Connect, Allow; they click, you never type the password). Agree on a **search rule** (for example form notification sender, "quote", "price", "booking") and test it on last week: show 3 to 5 subject lines (first names only) and ask "Are these inquiries?"
5. **Bookings (Google Calendar):** only if they want bookings counted. Connect Calendar the same way. Agree on **which calendar** and **what counts** (all events in the bookings calendar, or events with a word in the title). Test: count last week's bookings and ask "Does that sound right?"
6. **Staff hours:** "Do you keep staff hours somewhere?" (a sheet, a timesheet app export, the POS). Route: read their sheet (read-only) or an export in `Inbox/`. Totals only, no pay rates or wages in the KPI sheet unless the owner asks.
7. **Anything else** that matters to them (reviews, website visits, covers, classes, deliveries): a custom number. Route: an export, an email report, or the owner types it on Monday ("reviews 4").
8. New tools often appear only in a **new chat**. If a connector was just added, tell them to open a new chat in this folder and say "set me up".

Rules for this stage: never log in to any app for them; never ask for passwords; if an export holds customer names, emails or card digits, tell the owner Claude will read totals only and won't copy those details anywhere.

Save the source table in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The numbers brief (about 10 min)
Copy `business-briefs/BLANK_numbers_brief.md` to `my-business/numbers-brief.md` and fill it as you go. **One question at a time**, conversational. You can show one of the fictional samples in `business-briefs/` if they want to see a finished brief (say it's a made-up example).

1. "What does a good week look like for you?" (the 3 to 5 numbers they care about most; these lead the report)
2. **What counts as a sale** for them: before or after refunds, fees, tips, tax, delivery app commission (record exactly; never decide this for them). If unsure: "We'll show sales as your app shows them, and refunds separately."
3. **Normal ups and downs:** holidays, school terms, weather, paydays, launches, closed days. These go in the brief so the report can say "Public holiday Monday" instead of calling it a drop.
4. **What should never be in the report:** for example staff names next to hours, any wages, a partner who shouldn't see some numbers.
5. **Who reads it:** only the owner, or also a partner or manager (by Gmail draft the owner sends, Level 2), and whether the accountant gets the month-in-review (draft only).
6. **Suggestions:** do they want one practical suggestion each week (default yes)? Topics to avoid (for example "never suggest discounts").
7. **Targets** (optional): weekly or monthly goals they set themselves. Claude only reports against them; Claude never sets targets.

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: Backfill the last weeks (about 10 min)
Read `blocks/N2_read_sources.md`, `blocks/N3_fill_kpi_sheet.md` and `blocks/N4_compare_and_flag.md`.
1. Copy `templates/numbers-RULES.md` to `my-business/numbers/RULES.md` and fill it from the brief and the source table (exact folder paths, file name patterns, column mappings, Gmail search rule, calendar, what counts as a sale, report day and time, trust level 1, report channel).
2. Ask for exports covering the **last 2 to 4 full weeks** (one export with a longer date range is fine). Gmail and Calendar counts are read for the same weeks.
3. Run N2 and N3 for each week, oldest first, while the owner watches: one row per week. Every blank gets a reason in "Sources and gaps".
4. Show the Weeks tab and the Dashboard on the computer and on the phone. Ask: "Do these match what your apps show?" Check one number together against the app (for example last week's sales total). Fix the column mapping in RULES.md until it matches. Save each correction.
5. The owner types "Yes" in "Checked by owner" for the weeks they agree with (or says "weeks 1 to 3 are right" and Claude writes Yes for exactly those).

Mark Stage 4 done.

---

## Stage 5: The first report (about 5 min)
Read `blocks/N5_five_line_report.md` and `templates/WEEKLY_REPORT-template.md`.
1. Write the report for the latest full week (N4 and N5). Save it to `my-business/numbers/reports/<Monday date>.md` and a copy in `Weekly Numbers/Reports/`.
2. Show it. Ask: "Is this useful? Too long, too short, the wrong numbers first?" Adjust the order of numbers and the wording in RULES.md ("Report notes"). Repeat until they're happy.
3. Practice the phone notification once (send the short version through the notification tool), and show where the full report is on the phone.
4. If they want a partner or manager to get it: show a Gmail **draft** of the report to that person; the owner sends it themselves. Claude never sends it.

Mark Stage 5 done.

---

## Stage 6: Schedule and wrap up (about 5 min)
1. Fill `templates/weekly-run-task.md` into `my-business/numbers/TASK-1-weekly-numbers.md` (N1 to N5 plus the N7 health check). Default schedule: Monday at the time from Stage 0 (for example cron `0 10 * * 1`). Check that no "[" placeholder remains.
2. Fill `templates/month-review-task.md` into `my-business/numbers/TASK-2-month-review.md` (N6). Default: the 2nd of each month, after the weekly exports usually arrive (for example cron `0 11 2 * *`).
3. **Tell the owner first:** "I'm about to schedule 2 tasks: the weekly numbers every [Monday at 10 AM], and the month-in-review on [the 2nd]. They only read your files and write your sheet and report; nothing is sent to anyone, and I never log in to your money apps. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone.
   **Usage:** each run uses some Claude usage, more with big exports. If they see limit messages, HELP.md, "Usage limit messages".
4. Tell them the 5 things to remember:
   - drop last week's exports in `Inbox/` before the Monday run (or let your apps email them);
   - keep the computer on and the Claude app open at run time;
   - a blank means "not available", not zero; tell Claude if a number was really zero;
   - type "Yes" in "Checked by owner" when a week looks right (or tell Claude);
   - say "do last week again", "add my ads", "change my report" or "stop everything" anytime.
5. Mention the 2 bonus automations (best sellers and slow movers, busy times vs staff hours) and say you'll offer them after the first 2 reports.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first 2 weekly reports**: offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their questions best.
- **"Do last week again"**: re-run N2 to N5 for that week (N3 updates that week's row in place, after a backup), and say what changed.
- **"Add a source / a custom number"**: SOURCES.md for that source, test it on last week, update RULES.md, the brief and the TASK file.
- **"Change my report"** (order, length, day, language): edit RULES.md "Report notes" and the TASK file schedule; show the next report.
- **"A number was really zero"**: write 0 in that week's cell and note "owner confirmed 0".
- **"Share with my partner / accountant"**: Gmail draft each time (Level 2); the owner sends. See safety_rules.md.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

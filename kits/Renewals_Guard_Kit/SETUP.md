# SETUP: how Claude sets up the owner's renewals guard

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **every known deadline in the sheet, checked by the owner, with reminders set and the weekly check running**, in about 45 to 60 minutes for a first-timer (longer if they have many documents; it's fine to finish the document reading over two sessions). The owner only answers questions, clicks Connect and Allow, points to documents and checks dates. They never write instructions.

Order: **0 Computer, 1 Connections, 2 Where the documents are (reading test), 3 Business brief and the list of everything that renews, 4 Deadlines sheet, 5 First pass (read, verify, reminders, one draft), 6 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **vendor email language** for drafts. Use their **currency**, **date style** (day/month or month/day) and **time zone** everywhere (examples in this kit use US$, £ and €; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Kit Python packages | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl pypdf` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl pypdf` |

`openpyxl` edits the deadlines sheet (with `templates/deadlines_tool.py`); `pypdf` reads text from PDFs saved on the computer. Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your renewals and deadlines guard. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your Gmail, Drive and Calendar, I read your papers and put every deadline in one sheet, you check each date, then I set reminders and a monthly summary). Say once, plainly: "I never pay, renew or cancel anything, and I'm not a lawyer. You check every date against your own document." Note their **time zone**, **currency** and **date style** (ask; don't assume any country).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. Any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop and Excel are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (search and read mail, create drafts);
- a **Google Drive** connector (search and read files);
- a **Google Calendar** connector, and whether it can **create events** (if available; some setups can only read the calendar);
- whether any tool can **edit Google Sheets cells** (if available; many setups can only read Sheets);
- a **scheduled-tasks** tool. Needed for the weekly check and the monthly summary. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so summaries reach their phone).
Record what's present. Don't connect or install anything yet.

### 0.4 Computer on for the checks
Explain: the weekly check and monthly summary only run while the computer is on, awake, and the Claude app is open. If it's off, the check runs the next time they say "check my renewals now". Ask which **day and time** the computer is usually on (for example Monday 9 AM). Show where sleep settings are if they want (they click; you never change system settings): Windows: Settings, System, Power. Mac: System Settings, Battery or Energy.

Mark Stage 0 done.

---

## Stage 1: Connections (about 10 min)
1. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in with the business Google account, Allow. They click; you never type the password.
2. **Connect Google Drive** the same way (if their documents are in Drive).
3. **Connect Google Calendar** the same way, with the calendar they look at every day. If the connector can't create events in this session, that's fine: reminders come as a calendar file they import once (D5).
4. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
5. **Test, read-only:** search Gmail for the last 18 months for likely renewal emails ("renewal", "expires", "expiry", "policy", "your plan renews", "invoice" from known vendors, "license", "permit", "registration", "domain"). Show 5 to 10 subject lines and senders and ask "Which of these matter?" Don't create anything yet.

Save the accounts and calendar name in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Where the documents are, and the reading test (about 10 min)
Read `DOCUMENTS.md` now.
1. "Where do you keep your papers?" Go through the routes one by one: Google Drive folders, Gmail (policy emails, receipts, renewal notices), a folder on this computer (Desktop, Documents, Downloads), phone photos of paper permits and certificates, a drawer of paper (then: photos, see DOCUMENTS.md).
2. Suggest one simple home for new documents: a Drive folder `Renewals Guard/Inbox` (or a local folder) where they drop new permits, policies and certificates from now on. Ask before creating it.
3. **The 3-document reading test** (DOCUMENTS.md): pick 3 real documents as different as possible (a PDF policy, a photo or scan of a paper permit, an email). Read each, write down the item, the expiry date, any notice period clause (exact words and page), and how sure you are. The owner checks each against the paper. Record which routes passed.
4. If photos fail through the Drive connector, use the synced folder or local route (DOCUMENTS.md, "Photos and scans"). Never promise a route that didn't pass the test.

Save the routes in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The business brief and "everything that renews" (about 10 min)
Copy `business-briefs/BLANK_business_brief.md` to `my-business/business-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. You can show one of the fictional samples in `business-briefs/` (food business, trades contractor, online business) if they want to see a finished brief (say it's a made-up example).

1. "What does your business do, and where?" (country and city or region only; it decides which permits are normal, but **you don't tell them what they legally need**).
2. **The memory walk.** Go through the categories one at a time and ask "Do you have any...?": business permits and registrations; trade or professional licenses; insurance policies (liability, property, vehicle, workers or employers, professional, cyber, health and safety); leases (shop, kitchen, yard, office, storage, equipment); supplier and service contracts (waste, cleaning, security, maintenance, phone and internet); client contracts with end dates; domains, hosting and email; software and app subscriptions; vehicle registrations and inspections; staff certificates (food handler, first aid, safety cards, trade tickets); filings with a yearly due date (annual reports, licence returns). Note each item, even with no document yet.
3. For each item: who handles it (owner, manager, accountant, broker), and whether they already know it auto-renews.
4. **Reminder days:** default 60, 30 and 7 days before each act-by date. Ask if that suits them (some like 90 for leases).
5. **Vendor emails:** language, greeting, sign-off and name; who signs (owner or manager); any vendors they always call instead of emailing.
6. **Never:** things Claude must never mention or suggest (for example a vendor they're in a dispute with).

Read the list back as a short summary ("I have 14 things to track; 3 have no document yet") and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: The deadlines sheet (about 5 min)
Read `blocks/D3_deadlines_sheet.md` and `templates/deadlines-sheet-columns.md`.
1. Offer the choice in plain words:
   - **Excel file in their Google Drive folder** (recommended; opens in the Google Sheets and Drive apps on the phone): `Renewals Guard/Deadlines.xlsx` inside the synced Drive folder.
   - **Native Google Sheet:** only if a tool in this session can edit Google Sheets cells (if available). Otherwise explain and use the Excel route.
   - **Excel on this computer:** `my-business/guard/Deadlines.xlsx` (or their OneDrive folder).
2. Ask before installing Python, openpyxl and pypdf (the table above). Then **copy** `templates/Deadlines_TEMPLATE.xlsx` to the chosen place (never edit the template itself), and copy `templates/deadlines_tool.py` to `my-business/guard/`.
3. Fill the Start tab with them: business name, currency, vendor email language, reminder days. Leave Today as `=TODAY()`.
4. If they already keep a list (a sheet, a notebook photo), **back it up first** (copy with the date in the name), then add its items as rows. Never overwrite their data.
5. Show them where it is and how to open it on the phone.

Save the sheet location in setup-status.md. Mark Stage 4 done.

---

## Stage 5: The first pass (about 15 min, more with many documents)
1. Copy `templates/guard-RULES.md` to `my-business/guard/RULES.md` and fill it (documents routes, search rules, sheet path, reminder days, calendar route, weekly and monthly times, vendor email notes, report channel).
2. **Read the documents (D1, D2, D3, D4):** for each item from Stage 3, find its document, read the dates and notice period, and add a row with `deadlines_tool.py add`. Anything unclear goes to Please check (`deadlines_tool.py please`), never a guess. With many documents, do the 10 most important first (insurance, permits, licenses, leases) and continue at the next session or the weekly check.
3. **Owner verification (D4):** show the new rows in a numbered list: item, expiry, notice period, act-by date, source and page or the exact words. Ask them to check each against the document. Only their words make a row Verified (`update --owner-words`). Unverified rows stay "Check date".
4. **Reminders (D5):** list the 60, 30 and 7 day reminders for the verified rows (future dates only) and ask "OK reminders?" Then create them in Google Calendar (if the connector can create events), or write the calendar file with `deadlines_tool.py ics` and walk them through importing it once (HELP.md, "Importing the calendar file"). Log each one (`log-reminder`).
5. **One draft (D6):** if any item is within its window, write one Gmail draft (renewal quote request, or the notice they asked for) and show it with the REVIEW (D7). They read it and, if they want, tap Send themselves. If nothing is due, show a practice draft in the chat only.
6. Save the owner's corrections in RULES.md and the brief.

Mark Stage 5 done.

---

## Stage 6: Schedule and wrap up (about 5 min)
1. Fill `templates/weekly-check-task.md` into `my-business/guard/TASK-1-weekly-check.md` (new documents, Please check, reminders for newly verified rows, drafts for items entering their window, health check). Pick the day and time with the owner, inside their computer-on hours (for example cron `0 9 * * 1` for Monday 9 AM). Check that no "[" placeholder remains.
2. Fill `templates/monthly-summary-task.md` into `my-business/guard/TASK-2-monthly-summary.md` (D8), for the 1st working day of each month (for example cron `0 9 1 * *`).
3. **Tell the owner first:** "I'm about to schedule 2 tasks: the weekly check on [day, time] and the monthly summary on the 1st. They read your documents and sheet, write drafts and lists, and never send, pay, renew or cancel. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone.
4. Tell them the 5 things to remember:
   - drop new permits, policies and certificates in `Renewals Guard/Inbox` (or forward the email to yourself with the word "renewal");
   - when you renew, cancel or apply, tell Claude ("I renewed the insurance") so the row shows Handled and the new date gets added;
   - check the Please check list when the summary says so; nothing is guessed;
   - every vendor email is a Gmail draft; you read it and tap Send;
   - say "check my renewals now", "add this document" or "stop everything" anytime.
5. Mention the 2 bonus automations (subscription cost review, proof pack for clients and inspectors) and say you'll offer them after the first monthly summary.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first monthly summary:** offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits them best.
- **"Read this document" / "I got a new policy":** D1 to D4 for that document; if it replaces a row, update the date only after the owner confirms, then offer new reminders.
- **"I renewed / cancelled / applied for X":** `update --json '{"Handled this term":"Yes"}' --owner-words "..."`. When the new document arrives, update the date (Verified is cleared until they check it) and clear Handled.
- **"Change my reminder days":** Start tab and RULES.md; offer to redo future reminders (old calendar events stay unless the owner removes them; Claude never deletes events).
- **"Draft the renewal email for X" / "Tell them we won't renew":** D6, then D7.
- **"Pause / stop":** disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke:** SUPPORT.md.

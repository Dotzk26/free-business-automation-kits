# SETUP: how Claude sets up the owner's Get Paid Kit

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **a checked invoices sheet, the first reminders approved, and the daily check running**, in about 45 to 60 minutes for a first-timer. The owner only answers questions, checks the sheet, and clicks Allow/Connect. They never write instructions.

Order: **0 Computer, 1 Gmail and Drive, 2 Find the invoices, 3 Invoices sheet, 4 Business brief and reminder ladder, 5 First test batch, 6 Daily schedule and wrap up**

Use the owner's **language** for talking and the brief's **reminder language** for client emails. Use the invoice's own **currency** for every amount; never convert currencies.

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min). It provides Python 3 |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python packages | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl pypdf` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl pypdf` |

Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 5 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your Get Paid Kit. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your email and find your open invoices, I build one invoices sheet you check, we draft your first reminders together; nothing is ever sent without your OK). Note their **timezone**, their **country** and their main **currency** (ask; don't assume).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. This kit is light: any computer that runs the Claude app is fine. Note free disk and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (search, read, create drafts, send). **Required** for the email route;
- a Google Drive connector (search, read; create files), and whether any tool can **edit Google Sheets cells** (needed only for SHEET_SETUP option B);
- a scheduled-tasks tool. **Required** for the daily run. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake at task times
Explain: the daily check only works while the computer is on, awake, and the Claude app is open. It's a short job, so a time when they're usually at the computer is perfect (for example 8 AM).
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep.
  - Mac: System Settings, Battery (or Energy), Options.
  - Laptops: HELP.md, "Laptop lid closed or on battery".
- Ask which **days and hours** the computer is usually on. Save them.

Mark Stage 0 done.

---

## Stage 1: Gmail and Google Drive (about 10 min)
1. **Gmail connector:** "In the Claude app: Settings, Connectors, Gmail (or Google Workspace), Connect, then sign in and click Allow." They sign in themselves. New tools often appear only in a **new chat**; if so, tell them to open a new chat in this folder and say "set me up".
2. **Which address?** Ask which email address they send invoices from. If it's more than one, note each. If they use Outlook or another email, explain the fallback (safety_rules.md, "Email and connectors") and note it.
3. **Test:** search their Sent mail for one recent invoice email ("invoice" in the subject, or an attachment named like an invoice). Read only the subject, date and recipient, and say what you found. If nothing shows: HELP.md, "Gmail connector isn't finding invoices".
4. **Google Drive** (only if they choose sheet option A or B, see Stage 3):
   - **Google Drive for desktop** (official, google.com/drive/download) syncs a Drive folder to the computer so Claude can edit the sheet file directly. Ask before installing. Windows: `winget install -e --id Google.GoogleDrive` (they click Yes on the admin prompt and sign in themselves); Mac: give them the official download link.
   - The **Google Drive connector** (Settings, Connectors) is optional; it helps find and read files.
5. **Create the folder** (in their Drive through the synced folder, or in `my-business/` for option C):
   ```
   Get Paid/
     Invoices.xlsx        (made in Stage 3)
     Invoice PDFs/        (optional: invoice PDFs the owner saves here for Claude to read)
     Exports/             (optional: CSV or Excel exports from their invoicing tool)
     Weekly/              (the weekly "who owes what" summaries)
   ```
6. **Report channel:** phone notification through the Claude mobile app (best), or an email to themselves. If phone: ask them to install the **Claude** mobile app (same account) and allow notifications. Send a test if you have a push-notification tool.

Save the email address(es), paths and the report channel in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Find the open invoices (about 10 min)
Read `blocks/P1_find_invoices.md` now. Ask one question at a time:
1. "How do you make your invoices today?" (Word or Docs, a PDF tool, a sheet, an invoicing tool like QuickBooks, Xero, FreshBooks, Wave, Zoho, Stripe, PayPal or Square, or by hand)
2. "Where can I find the ones that aren't paid yet?" Offer the three routes:
   - **Sent invoices in Gmail:** Claude searches the Sent folder (default: last 120 days), reads each invoice email, and lists invoice number, client, amount, due date.
   - **Your own sheet:** they tell you where it is (file path, or a Google Sheet link the Drive connector can read).
   - **An export from your invoicing tool:** they export "open invoices", "unpaid invoices" or "aged receivables" as CSV or Excel themselves (Claude never logs in) and save it in `Get Paid/Exports/`. If they don't know where the export is, help them find the tool's own help page; don't guess menu names.
3. "Which ones are already paid?" Anything they're not sure about stays "Check".
Run P1 and show the list as a short table. **Nothing goes into the sheet as "Open" until the owner checks it.**

Mark Stage 2 done.

---

## Stage 3: The invoices sheet (about 10 min)
Read `SHEET_SETUP.md` now.
1. Explain the four options (A recommended) in two plain lines each, and let them choose.
2. With their OK, install Python and `openpyxl` if missing (SHEET_SETUP.md, "Tools").
3. Build the sheet (P2) with the list from Stage 2; every row starts as **Check**.
4. Walk through it together: "Does row 1 look right? Amount, due date, email?" They can also open it on the phone and fix things themselves. Mark each confirmed row **Open / Due soon / Overdue** and "Checked by owner: yes".
5. Test once: "Tell me one invoice that's paid" and mark it Paid together.

Save the sheet path in setup-status.md. Mark Stage 3 done.

---

## Stage 4: The business brief and the reminder ladder (about 15 min)
Copy `business-briefs/BLANK_business_brief.md` to `my-business/business-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form. You can show one of the fictional samples in `business-briefs/` if they want to see a finished brief (say it's a made-up example).

1. "What's your business, and who are your clients?" (companies, homeowners, other businesses; countries)
2. "What are your normal payment terms?" (due on receipt, 7, 14, 30 days, deposit and balance, milestones)
3. "How do clients pay you?" Payment methods in words only (bank transfer, card through your payment link, PayPal, check). **If they want a payment link in reminders, they paste it into the brief themselves.** Claude never writes bank account or card numbers into the brief or reminders; reminders say the details are on the invoice.
4. **Fees:** "Do your contracts or invoices include a late fee or interest?" If no: none, ever. If yes: they type the exact wording and confirm it's in the client's terms. Say: "Check local rules and your contract. I won't add or mention anything you haven't written here."
5. "How do you want to sound?" Show the three tone templates in `templates/reminders/` (friendly, standard, final). Ask for 1 or 2 emails they sent before that felt right, words to use and avoid.
6. **The reminder ladder** (show the default and let them change it; save it in the brief):
   | Step | When | Tone |
   |---|---|---|
   | 1 | 3 days before the due date | Friendly |
   | 2 | On the due date | Friendly |
   | 3 | 7 days after | Standard |
   | 4 | 14 days after | Standard |
   | 5 | 21 days after (only with a second OK) | Final notice (firm but kind) |
   Ask: "Any clients who should get only the friendly ones, or none at all?" (big or sensitive clients, family, government buyers with fixed payment runs)
7. "When is it OK to send?" (days and hours in their time zone; default weekdays 9 AM to 5 PM; avoid public holidays they name)
8. "Who signs the emails?" (their name, business name, a real accounts address if they have one)
9. "What should I never say?" Always add the defaults from safety_rules.md, "The never-say list".
10. "When do you want your weekly 'who owes what' summary?" (default Monday 8 AM)

Read the brief back as a short summary and ask "Did we miss anything?" Then add: "Reminders are polite and factual. For anything beyond that (fees, interest, disputes, collections), check local rules and your contract." Mark Stage 4 done.

---

## Stage 5: The first test batch (about 10 min)
1. Copy `templates/getpaid-RULES.md` to `my-business/getpaid/RULES.md` and fill it from the brief (exact paths, ladder, OK hours, tone per client, trust level 2, report channel, approval method).
2. Run P3 (due date check) and P4 (drafts) by hand while the owner watches. If no invoice is due for a reminder today, draft 2 or 3 from the nearest due dates as **practice only** and label them "PRACTICE, not due yet".
3. Run P5: write the REVIEW file and show it. Ask: "Is this how you'd say it? What would you change?" Save every correction in RULES.md and the brief. Repeat until they're happy.
4. Practice the approval once, the way they'll do it daily (e.g. "OK 1" from the phone).
5. Run P6 at **Level 2** once for a real due reminder (if there is one): put the approved reminder in Gmail Drafts and ask the owner to open Drafts and tap Send themselves. If there's nothing due yet, skip sending; the first real one goes through Level 2 the same way.

Mark Stage 5 done.

---

## Stage 6: Daily schedule and wrap up (about 10 min)
1. Fill `templates/daily-run-task.md` into `my-business/getpaid/TASK-1-daily-check.md` (P1 new invoices, P3, P4, P5, P7). Pick the time with the owner, inside their computer-on hours (for example 8 AM on weekdays). Check that no "[" placeholder remains.
2. Fill `templates/send-after-approval-task.md` into `my-business/getpaid/TASK-2-send-approved.md` (P6). It runs at 2 or 3 set times inside the OK sending hours (for example 10 AM, 1 PM, 4 PM) and only acts if today's approval is written down. The owner can also say "send today's approved reminders" anytime in Claude.
3. Fill `templates/weekly-summary-task.md` into `my-business/getpaid/TASK-3-weekly-summary.md` (P8 plus a short health check), once a week.
4. **Tell the owner first:** "I'm about to schedule 3 tasks: the daily check at [time], the approved-reminder check at [times], and the weekly summary on [day]. The daily check only prepares drafts. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local timezone, inside their computer-on hours.
5. Tell them the 5 things to remember:
   - when you send a new invoice, it's picked up from Gmail the next morning (or say "add invoice" and give the details);
   - when someone pays, tell Claude "INV-104 paid" (or change the Status in the sheet to Paid);
   - approve the REVIEW from your phone ("OK all", "OK 1, 3", "skip 2", or your changes);
   - if a client replies, Claude pauses that invoice and tells you; you decide what's next;
   - say "change my reminder days", "softer for [client]", or "pause reminders" anytime.
6. Mention the 2 bonus automations (deposit requests, thank-you plus review ask) and say you'll offer them after the first week.
7. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first full week** (7 daily runs in the log): offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their business best.
- **"Add invoice ..." / "new invoice"**: add the row (status Check), read it back, and mark Open when they confirm.
- **"INV-104 paid" / "paid half of INV-104"**: update Paid so far and Status, stop or adjust that invoice's reminders, log it.
- **"Change my reminder days / tone / OK hours"**: edit the brief and RULES.md, show the change, test with one draft.
- **"Softer for [client]" / "no reminders for [client]"**: update the Clients tab and RULES.md.
- **"Add my export"**: run P1 on the new file; new rows start as Check; never overwrite rows the owner already checked.
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what P6 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

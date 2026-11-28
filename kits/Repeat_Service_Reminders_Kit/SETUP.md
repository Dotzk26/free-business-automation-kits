# SETUP: how Claude sets up the owner's repeat service reminders

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **a full customer and service sheet, the first real due emails approved, and the weekly due check running**, in about 60 to 75 minutes for a first-timer. The owner only answers questions, exports a file or points to their invoices, clicks Connect and Allow, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Gmail and Calendar, 2 Job history, 3 Business brief, 4 Email rules and opt-out, 5 Service sheet, 6 First test batch, 7 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **customer email language** for drafts. Use their **currency**, **date format** and **time zone** everywhere (examples in this kit use US$, A$ and C$; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (optional, for the sheet) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python package for the sheet | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl` |

Python and openpyxl are needed to read export files and to fill the sheet template (Stages 2 and 5). Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your repeat service reminders. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we load your past jobs, I work out when each customer is due again, we draft a few "your service is due" emails together, then I set up the weekly check). Note their **country**, **time zone**, **currency** and **date format** (day/month or month/day; ask, don't assume).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. Note the OS, free disk, whether Google Drive for desktop, Excel and Python are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (search and read mail, create drafts, send);
- a **Google Calendar** connector (list events or check free/busy);
- a Google Drive connector, and whether any tool can **create and edit Google Sheets cells** (if available; many setups can only read Sheets);
- a **scheduled-tasks** tool. **Required** for the weekly due check. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone);
- browser tools named like `claude-in-chrome` (not needed for this kit's regular runs).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake in work hours
Explain: the checks only run while the computer is on, awake, and the Claude app is open. A missed weekly check runs at the next chance.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: HELP.md, "Laptop lid closed or on battery".
- Ask which **days and hours** the computer is usually on. Save them.

Mark Stage 0 done.

---

## Stage 1: Gmail and Google Calendar (about 10 min)
Read `blocks/R4_open_times.md` and `blocks/R5_due_email_drafts.md` now.

1. **Which email?** "Which email address do you send invoices and customer emails from?" If it's Gmail or Google Workspace: good. If not, HELP.md "My business email isn't Gmail". Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in, Allow. They click; you never type the password.
3. **Connect Google Calendar** the same way, with the calendar that holds their real jobs. If they use a booking page instead (their field service app's online booking, Calendly or similar), note its **public booking link**.
4. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
5. **Test, read-only:** read the calendar for the next 14 days and say how many free blocks you see in their work hours. Search Gmail for one recent invoice or job email (if invoices go through Gmail) and show the subject line, first name only. Don't create anything yet.

Save the email address, calendar name and booking link in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Job history (about 15 min)
Read `JOB_HISTORY.md` and `blocks/R1_job_history_import.md` now.

1. "Where is the list of the jobs you've done?" Offer the routes in plain words:
   - **Field service app export** (Jobber, ServiceM8, Housecall Pro, or similar): "Most of these apps can export clients and jobs to a spreadsheet file. I'll help you find the export button; you click it and save the file into `my-business/job-history/`."
   - **Your own spreadsheet** (Excel or Google Sheets): they save or download a copy into the same folder.
   - **Invoices in Gmail** (sent from Gmail, or copies the app emails to them): Claude searches Gmail with them for invoice emails and reads date, customer, email and service.
   - **Paper or memory:** they type or paste a list ("Mike, AC tune-up, March 2026, mike@...").
   More than one is fine. Ask how far back to go (default: 3 years, or the longest service interval plus 1 year).
2. **Back up first:** never edit their original file. Copy it to `my-business/job-history/originals/` with the date in the name, and work from the copy.
3. **Read it (R1):** find the columns for customer name, email, area, service, job date. Show the owner what you found: number of jobs, date range, the service names you see, how many customers have no email. Ask about anything unclear (date format, which column is the completed date).
4. **Service names:** list every distinct service name and its count. Ask the owner to group them ("AC Tune Up", "A/C tune-up" and "Spring AC service" are one service). Mark one-off jobs that never repeat (repairs, installs) as "no reminder".
5. **Opt-outs and exclusions:** "Is there anyone who must never get an email from you?" (asked not to be contacted, complaints, moved away, commercial accounts you handle yourself). Note them.

Save the sources, date range, service mapping and exclusions in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The business brief (about 15 min)
Copy `business-briefs/BLANK_business_brief.md` to `my-business/business-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. You can show one of the fictional samples in `business-briefs/` if they want to see a finished brief (say it's a made-up example).

1. **Intervals:** for each repeating service from Stage 2: "How often should a customer have this done?" (in months; for example AC tune-up 12, quarterly pest 3, full detail 6). Note seasons ("tune-ups in spring, furnace in autumn") and how long each job takes.
2. **When to remind:** default: the first email goes out 4 weeks before the due date, and customers who are due within 2 weeks are flagged as late. Ask if that suits them (they can pick 2 to 6 weeks).
3. **Prices:** "Do you want prices in the reminder?" If yes, the exact price list, dated. Only prices from that list. Default: no price in the reminder. Never "same price as last time" unless the owner confirms it.
4. **Booking:** offer 2 times from the calendar, send the booking link, or both. Work days and hours, minimum notice, job length plus travel buffer, how far ahead to offer.
5. **What happens next:** "When a customer says yes, what's the next step?" (Claude adds it to the calendar after the owner's OK and drafts a confirmation; or the owner books it in their field service app).
6. **Voice:** "Show me 2 or 3 emails to customers you liked." Tone, greeting, sign-off, name to sign with.
7. **Never say:** no scare tactics ("your system could fail", "pests are coming") unless the owner gives a true, specific reason they stand behind; no warranty claims unless the owner confirms the exact warranty rule; no invented discounts or deadlines; no "best/cheapest".
8. **Who needs the owner:** replies Claude must never answer alone (complaints, refunds, damage, warranty questions, price arguments, commercial accounts). These become "Needs owner" with a summary, no draft.
9. **Follow-up:** default one follow-up 7 days after the due email if no reply, then stop for this cycle. Ask if that suits them (5 to 14 days; never more than one).

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: Email rules and opt-out (about 5 min)
Read `EMAIL_RULES.md` now.
1. Confirm the country (or countries) their customers are in.
2. Go through the matching row of the "Common rules" table in plain words. Say clearly: "This is a summary, not legal advice. Please check the official page I link if you're unsure."
3. Fill the **business details footer** in the brief: business name, a contact email, and a postal address if their rules ask for one (the US rules do).
4. Fill the **opt-out line** (default: "Prefer not to get these reminders? Reply 'stop' and I'll take you off the list.").
5. If their rules need consent they don't have for some customers (EMAIL_RULES.md explains when), mark those customers "Check first" in the Notes and leave them out of drafts until the owner decides.

Save the country, footer and opt-out line in setup-status.md and the brief. Mark Stage 4 done.

---

## Stage 5: The service sheet (about 10 min)
Read `blocks/R2_service_sheet.md` and `templates/service-sheet-columns.md`.
1. Offer the choice in plain words:
   - **Excel file in their Google Drive folder** (opens on the phone in the Drive and Sheets apps) through Google Drive for desktop;
   - **Excel on this computer:** `my-business/service-due/Service_Due.xlsx` (or in OneDrive);
   - **Google Sheets** only if a tool in this session can create and edit Google Sheets cells (if available). Keep the same columns and formulas.
2. Ask before installing Python or openpyxl (the table above). Copy `templates/Service_Due_TEMPLATE.xlsx` to the chosen place as `Service_Due.xlsx`. Never write over an existing file.
3. Fill the **Start** tab (business name, customer email language, reminder days, follow-up days) and the **Services** tab (every repeating service and its interval in months, from Stage 3).
4. Fill the **Customers** tab from the job history: one row per customer and service, with the **most recent** job date for that service as "Last service date". First name, last initial, email, area (suburb or postcode only). Keep formula columns untouched. Add the opt-outs from Stage 2 with Opt-out = Yes.
5. Open it with the owner (or show a summary): how many customers, how many are due in the next 4 weeks, how many are overdue, how many have no email. Spot-check 3 customers the owner knows: "Mike's last tune-up was March 2026, so the next one is due March 2027. Right?"
6. Show them where it is and how to open it on the phone.

Save the sheet location in setup-status.md. Mark Stage 5 done.

---

## Stage 6: The first test batch (about 15 min)
1. Copy `templates/reminder-RULES.md` to `my-business/service-due/RULES.md` and fill it from the brief, the email rules and the sheet (sheet path, reminder days, follow-up days, send hours, daily limit, trust level 2, report channel, approval method).
2. Pick 3 customers with status "Remind now" (or the 3 the owner chooses). Run R3 to R6 once, by hand, while the owner watches: R3 (due list), R4 (2 open times), R5 (due email drafts), R6 (REVIEW). Create the drafts in Gmail as **drafts only** (not sent).
3. Show the REVIEW and one draft in Gmail. Ask: "Is this how you'd write it? What would you change?" (tone, length, times offered, price or no price, sign-off, footer). Save every correction in RULES.md ("Approved examples") and the brief. Repeat until they're happy.
4. Practice the approval once, the way they'll do it every week (they reply "OK 1" from the phone, or open the Gmail draft on the phone and tap Send themselves).
5. Run R7 at **Level 2**: the approved draft stays in Gmail Drafts and **the owner taps Send**.
6. Show R8 on one example: what the follow-up would look like, and how "booked", "not this year" and "stop" are logged. Do not send.
7. Show the "call or text yourself" list for customers with no email (EMAIL_RULES.md, "Other channels").

Mark Stage 6 done.

---

## Stage 7: Schedule and wrap up (about 10 min)
1. Fill `templates/weekly-due-check-task.md` into `my-business/service-due/TASK-1-weekly-due-check.md` (R1 to R6 and R8 follow-ups). Default: once a week, Monday 8 AM in their time zone (cron `0 8 * * 1`), inside their computer-on hours.
2. Fill `templates/daily-reply-check-task.md` into `my-business/service-due/TASK-2-daily-reply-check.md` (replies, bookings, opt-outs, approvals). Default: work days at 9 AM and 3 PM (cron `0 9,15 * * 1-5`).
3. Fill `templates/monthly-summary-task.md` into `my-business/service-due/TASK-3-monthly-summary.md` (R9 plus a health check). Default: the 1st of each month at 8 AM (cron `0 8 1 * *`); if the 1st is a day the computer is off, the next run catches up.
4. Check that no "[" placeholder remains in any TASK file.
5. **Tell the owner first:** "I'm about to schedule 3 tasks: the weekly due check on [Monday 8 AM], a reply check on [work days at 9 AM and 3 PM], and the monthly summary on [the 1st]. They only write drafts, your sheet and your list; nothing is sent without you. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone.
   **Usage:** each run uses some Claude usage. If they see limit messages, run the reply check once a day.
6. Tell them the 5 things to remember:
   - keep the computer on and the Claude app open in work hours;
   - approve from your phone ("OK all", "OK 1, 3", or your changes), or tap Send on the Gmail draft yourself;
   - tell Claude about new jobs ("done: Mike, AC tune-up today") or drop a fresh export into `my-business/job-history/` each month;
   - tell Claude about phone or in-person answers ("Sara booked Tuesday", "Ken said not this year", "Lee stop");
   - say "who's due?", "pause reminders" or "stop everything" anytime.
7. Mention the 2 bonus automations (an after-job "next service due" note, and an area day planner) and say you'll offer them after the first month.
8. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first monthly summary:** offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits best.
- **"I have a new export" / "done: [customer], [service] [date]"**: R1 and R2. Update the last service date for that customer and service (only if newer), clear Outcome, keep the owner's notes.
- **"Add a service" / "change an interval"**: update the Services tab and the brief, show which customers' due dates move, and confirm.
- **"Remind earlier / later"**: change the reminder days on the Start tab and in RULES.md (2 to 6 weeks).
- **"Change my voice / footer / opt-out line"**: edit the brief and RULES.md, show the change, test with one draft.
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what R7 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

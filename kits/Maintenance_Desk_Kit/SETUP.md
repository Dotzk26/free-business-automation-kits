# SETUP: how Claude sets up the owner's maintenance desk

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the first real acknowledgment and job request approved, preventive reminders on the calendar, and the desk check running**, in about 60 to 75 minutes for a first-timer. The owner only answers questions, clicks Connect and Allow, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Gmail and Calendar, 2 Request channels and the form, 3 Property brief, 4 Maintenance sheet, 5 First test batch, 6 Preventive reminders, 7 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **message language** for drafts. Use their **currency** and **time zone** everywhere (examples in this kit use US$, A$ and £; adapt them).

**At any stage:** if the owner mentions something that might be an emergency happening now, stop setup and follow `EMERGENCIES.md` first.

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

Python and openpyxl run `maintenance_tool.py`, which reads and updates the maintenance sheet safely (Excel route, Stage 4). Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your maintenance desk. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your Gmail and Calendar, I learn your properties and your contractors, we handle a few real repairs together, then I set up the regular check). Note their **time zone** and **currency** (ask if unsure; don't assume any country).

Say one more line now, plainly: "This desk is not an emergency line. For gas, fire, smoke, flooding, sparks or someone hurt, call your local emergency services first. I'll always tell you that the moment I see one."

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. Any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop and Excel are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (search and read mail, create drafts, send);
- a **Google Calendar** connector (list events and **create events**; needed for preventive reminders);
- a Google Drive connector, and whether any tool can **read or edit Google Sheets cells** (if available; many setups can only read Sheets);
- a **scheduled-tasks** tool. **Required** for the regular desk check. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so REVIEW reminders and emergency alerts reach their phone);
- browser tools (not needed for this kit; never used on rental platforms or Meta apps).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake in work hours
Explain: the desk check only runs while the computer is on, awake, and the Claude app is open. Requests that arrive while it's off are picked up at the next check. That's one more reason emergencies always go to emergency services first.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep. "When plugged in, PC goes to sleep after": Never or a long time.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: keep the lid open and plugged in during work hours (HELP.md, "Laptop lid closed or on battery").
- If the Claude app has a "keep computer awake" option, point them to it.
- Ask which **days and hours** the computer is usually on. Save them. The desk check runs inside those hours.

Mark Stage 0 done.

---

## Stage 1: Gmail and Google Calendar (about 10 min)
Read `blocks/M1_request_inbox.md` and `blocks/M9_preventive_reminders.md` now.

1. **Which inbox?** "Which email address do tenants, guests, staff and contractors write to?" If it's Gmail or Google Workspace: good. If it's another provider: explain they can set up **forwarding** of repair emails to a Gmail address in their provider's own settings (they do it; you show where, HELP.md "My email isn't Gmail"). Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in with the right Google account, Allow. They click; you never type the password.
3. **Connect Google Calendar** the same way. Ask which calendar the reminders should go on (their main calendar, or a new calendar called "Maintenance" that they create themselves in Google Calendar; creating a calendar is their click, not yours).
4. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
5. **Test, read-only:** search the inbox for the last 30 days of likely repair messages (leak, broken, not working, repair, fix, heater, aircon, lock, pest, mould) and contractor emails. Show 3 to 5 subject lines (first names only) and ask "Are these repair requests?" Then list the next 7 days on the chosen calendar. Don't create anything yet.

Save the inbox address and calendar name in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Request channels and the form (about 15 min)
Read `CHANNELS.md` and `templates/request-form-template.md` now.
1. "How do repair requests reach you today?" Go through the list one by one: email, a form, Airbnb or Booking.com messages, WhatsApp, texts, calls, staff or cleaners, your own inspections.
2. For each channel, set the route from CHANNELS.md and tell the owner in one line what they do and what Claude does:
   - **Email:** fully covered. Claude finds it in Gmail.
   - **Rental platforms, WhatsApp, Messenger, texts, calls:** the **paste route**. Claude never opens Airbnb, Booking.com or Meta apps, because their terms ban automated access. The owner pastes the message (or says "repair by phone: Tom, 2B, heater noise"), Claude logs it and drafts, the owner sends in the app.
3. **The repair request form (recommended):** offer to set up the Google Form now. Show the form text from the template, adapted to their properties and language. Guide them click by click to create it in their own Google account (Google Forms, Blank form, paste each question). Then:
   - Option A: guide them to paste the "email me each response" script into the form's script editor and add the trigger (template, step by step). They click Allow themselves. Then they send one test response and you find the email in Gmail together.
   - Option B: if a tool can read Google Sheets, link the form to a response sheet (their click) and test reading it.
   - If they'd rather not use a form, skip it; email and paste still work.
4. **Where tenants and guests learn about it:** offer the short "how to report a repair" text from the template for their welcome message, house manual or lease pack, with the emergency line first. They decide where to put it.

Save the channel table and the form details in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The property brief (about 15 min)
Copy `business-briefs/BLANK_property_brief.md` to `my-business/property-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form. You can show one of the fictional samples in `business-briefs/` if they want to see a finished brief (say it's a made-up example).

1. "Tell me about your properties." Each property and unit, the type (long-term rental, short-term rental, shop, office, common area) and the address (the address only goes into job requests to contractors).
2. **Emergencies:** "What's the emergency number where your properties are?" Also their own emergency contacts (gas or power company emergency line, after-hours plumber), and anything they want treated as an emergency beyond `EMERGENCIES.md` (for example "no heat in winter"). Ask if they have their own written instructions (like where the water shut-off is) they want copied into emergency replies, word for word. Never suggest instructions yourself.
3. **Contractors, cleaners and staff:** for each trade they use (plumber, electrician, heating and cooling, appliances, locksmith, handyman, cleaner, pest control): name, company, how to reach them (email, WhatsApp, text, phone), which properties they cover, and any terms the owner wants mentioned. These go in the sheet's Contacts tab with "Owner approved" = Yes. Never suggest contractors.
4. **Who does what:** which jobs the owner does personally, which go to which contractor by default, and any job size or cost where the owner wants to decide first ("anything over [amount]: ask me").
5. **Response promises:** what the owner is comfortable promising in acknowledgments ("we'll be in touch within 1 working day", or no time at all). Claude never promises a time that isn't here.
6. **Quiet hours and send hours:** when messages to tenants and guests may go out, and when to contractors.
7. **Access and privacy:** may contractors get the tenant's or guest's first name and phone? (default no: "contact me to arrange access"). Remind them: Claude never puts door, lockbox or alarm codes in messages; they add access details themselves when sending.
8. **Voice:** "Show me 2 or 3 messages you sent to a tenant or contractor that you liked." Tone, greeting, sign-off, name to sign with.
9. **Never say:** things they never promise. Always add the defaults: no legal statements, no "we'll pay for it", no repair or safety instructions, no promised dates or times the owner didn't approve.
10. **Needs the owner:** which requests Claude should never draft a full answer for (complaints, disputes about who pays, deposits, rent, legal letters, accessibility requests, insurance claims, anything with a lawyer or official). These become "Needs owner" with a neutral acknowledgment only.
11. **Costs:** where invoices and receipts arrive (Gmail, paper, a Drive folder), and whether the owner wants Claude to suggest a cost from an invoice email for their OK (never typed in without it).

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: The maintenance sheet (about 10 min)
Read `blocks/M2_maintenance_sheet.md` and `templates/maintenance-sheet-columns.md`.
1. Offer the choice in plain words:
   - **Excel file in your Google Drive folder** (recommended when Google Drive for desktop is installed): opens on the phone in the Google Sheets or Drive app, and Claude updates it safely with the tool.
   - **Excel on this computer:** `my-business/desk/Maintenance.xlsx` (or in OneDrive).
   - **Google Sheets:** only if a tool in this session can edit Google Sheets cells (if available). Same tabs and columns.
2. For the Excel route, ask before installing Python or openpyxl (the table above). Copy `templates/Maintenance_TEMPLATE.xlsx` to the chosen place as `Maintenance.xlsx`, and copy `templates/maintenance_tool.py` to `my-business/desk/maintenance_tool.py`.
3. Fill the **Start** tab (business name, currency, language) and the **Units** tab (every property and unit from the brief, spelled exactly as you'll use them). Fill the **Contacts** tab from the brief. Leave the follow-up days at the defaults (Emergency 1, Urgent 1, Normal 3, Low 7) unless the owner wants others.
4. If they already keep a list of repairs, **back it up first** (copy with the date in the name), then ask which columns map to ours. Never overwrite their data.
5. Add the real requests you found in Stage 1 (after the owner said which are real), using `maintenance_tool.py add`.
6. Show them where it is, open it on the phone together, and point out the Follow-up column and the Cost per unit tab.

Save the sheet location in setup-status.md. Mark Stage 4 done.

---

## Stage 5: The first test batch (about 15 min)
1. Copy `templates/desk-RULES.md` to `my-business/desk/RULES.md` and fill it from the brief, channels and sheet (exact inbox, search rules, sheet and tool paths, follow-up days, send hours, quiet hours, trust level 2, report channel, approval method).
2. Pick 2 or 3 real recent requests (from Stage 1, or ask the owner to paste a WhatsApp or Airbnb one). Run blocks M1 to M6 once, by hand, while the owner watches: M1 (find), M3 (emergency check; say what you checked), M2 (sheet rows), M4 (acknowledgment), M5 (job request to their own contractor), M6 (REVIEW list). Email drafts are created in Gmail as **drafts only** (not sent).
3. Show the REVIEW, one acknowledgment and one job request. Ask: "Is this how you'd say it? What would you change?" (tone, length, what you promise, what the contractor needs to know). Save every correction in RULES.md ("Approved examples") and the brief. Repeat until they're happy.
4. **Emergency practice (no message sent):** show the owner what an emergency alert and the emergency acknowledgment would look like, using a clearly made-up example ("TEST ONLY: a guest says they smell gas"). Ask them to confirm the emergency number in it is right.
5. Practice the approval once, the way they'll do it daily (they reply "OK 1" from the phone, or open the Gmail draft on the phone and tap Send themselves).
6. Run M7 at **Level 2**: the approved draft stays in Gmail Drafts and **the owner taps Send**. If it's an old request already handled, they can delete that draft themselves instead (Claude never deletes).
7. Show M8 on one open job: what "Follow up" means in the sheet, and draft (don't send) one contractor follow-up.

Mark Stage 5 done.

---

## Stage 6: Preventive reminders (about 10 min)
Read `blocks/M9_preventive_reminders.md`.
1. "Which regular jobs do you do, or want to start doing?" Offer common ones as questions, not advice: aircon or heating filters, aircon cleaning or service, smoke and carbon monoxide alarm tests and batteries, fire extinguisher checks, gutters, water heater, pest control, dryer vents, deep cleans. For **how often**, use the owner's answer, the maker's manual or their contractor's advice; Claude never sets a safety interval on its own.
2. Fill the **Preventive** tab (task, property and unit or "All", every N months, last done, who does it). Unknown last done: leave it blank (the sheet shows "Set last done").
3. Show the list of calendar reminders you'd create (date, title, calendar, how many days before), and ask for OK. Only after "OK reminders": create the events on the chosen Google Calendar, note them in the Preventive tab's "Calendar reminder" column, and log them. (No Calendar event tool: give them a `.ics` calendar file to import themselves, HELP.md "Calendar events can't be created".)

Mark Stage 6 done.

---

## Stage 7: Schedule and wrap up (about 10 min)
1. Fill `templates/desk-run-task.md` into `my-business/desk/TASK-1-desk-check.md` (M1 to M9). Pick the frequency with the owner: every hour or every 2 hours, only inside their computer-on hours (for example `0 8-18 * * *` for hourly checks 8 AM to 6 PM every day; rental hosts often want weekends too). Check that no "[" placeholder remains.
2. Fill `templates/monthly-summary-task.md` into `my-business/desk/TASK-2-monthly-summary.md` (M10 plus a health check), on the 1st (or 2nd) of each month at a time the computer is on.
3. **Tell the owner first:** "I'm about to schedule 2 tasks: the desk check [every hour from 8 AM to 6 PM], and the monthly cost summary on the [1st]. The desk check only logs, drafts and writes your list; nothing is sent without you. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone, inside their computer-on hours.
   **Usage:** each check uses some Claude usage, more on busy days. If they see limit messages, check every 2 hours instead of every hour.
4. Tell them the 6 things to remember:
   - **emergencies: call local emergency services first**, every time; the desk is not an emergency line;
   - keep the computer on and the Claude app open in work hours;
   - approve from your phone ("OK all", "OK 1, 3", or your changes), or tap Send on the Gmail draft yourself;
   - paste Airbnb, Booking.com, WhatsApp and text requests to Claude ("repair from Airbnb: ...");
   - tell Claude what happened ("Ray is coming Thursday", "J-0036 done, invoice 140") so the sheet stays right; Claude also reads contractor replies in Gmail;
   - say "add a unit", "new plumber" or "stop everything" anytime.
5. Mention the 2 bonus automations (a daily task list for staff and cleaners, and quote side by side) and say you'll offer them after the first week.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first full week** (7 days of desk checks in the log): offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their pain best.
- **"Add a unit / property"**: add it to the brief and the Units tab (same spelling everywhere), test one request.
- **"New contractor / remove a contractor"**: update the brief and the Contacts tab ("Owner approved" = Yes, or clear it). Never delete their rows; mark them "not used" in Notes.
- **"Change the follow-up days"**: change the Start tab and RULES.md (never more than 2 contractor follow-ups per job).
- **"Add a preventive task"**: Stage 6 for that task, with the owner's OK for the calendar reminders.
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what M7 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

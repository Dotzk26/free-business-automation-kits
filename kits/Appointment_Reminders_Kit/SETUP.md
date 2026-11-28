# SETUP: how Claude sets up the owner's appointment reminders

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the first real reminders approved and the morning run scheduled**, in about 60 minutes for a first-timer. The owner only answers questions, clicks Connect and Allow, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Gmail and Calendar, 2 Appointment sources, 3 Business brief, 4 Appointment sheet, 5 First test batch, 6 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **client message language** for drafts to clients. Use their **currency**, **time zone** and **date format** everywhere (examples in this kit use US$, £, A$ and C$; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (optional, for the sheet and exports) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python package for the Excel sheet | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl` |

Python and openpyxl are only needed for the Excel route of the appointment sheet (Stage 4) and for reading booking tool exports in `.xlsx` format. CSV exports can be read as text. Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your appointment reminders. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your Gmail and Calendar, I learn your services and policies, we draft reminders for a few real appointments together, then I set up the morning run). Note their **time zone**, **currency** and **date format** (ask if unsure; don't assume any country).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. This kit is light: any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop and Excel are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (tools to search and read mail, create drafts, send);
- a **Google Calendar** connector (tools to list events, read event details, check free/busy);
- a Google Drive connector, and whether any tool can **create and edit Google Sheets cells** (if available; many setups can only read Sheets);
- a **scheduled-tasks** tool. **Required** for the morning run. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the morning summary reaches their phone);
- browser tools named like `claude-in-chrome` (rarely needed; never for Meta apps, see SOURCES.md).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake at the right times
Explain: the morning run only happens while the computer is on, awake, and the Claude app is open. If the computer is off at the morning run time, the run happens at the next start (or the owner says "today's schedule").
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep. "When plugged in, PC goes to sleep after": Never or a long time.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: keep the lid open and plugged in during work hours (HELP.md, "Laptop lid closed or on battery").
- If the Claude app has a "keep computer awake" option, point them to it.
- Ask: **what time is the computer on every morning**, and which days and hours is it on? Save them. The morning run must fall inside those hours (for example 7:30 AM, before the first client).

Mark Stage 0 done.

---

## Stage 1: Gmail and Google Calendar (about 10 min)
Read `blocks/A1_appointment_reader.md` now.

1. **Which inbox sends reminders?** "Which email address do you want reminders to come from?" If it's Gmail or Google Workspace: good. If it's another provider: explain that the kit sends from Gmail, and Gmail's "Send mail as" can show their business address if they set it up themselves (HELP.md, "My business email isn't Gmail"). Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in with the business Google account, Allow. They click; you never type the password.
3. **Connect Google Calendar** the same way, if their appointments are in Google Calendar (or their booking tool syncs into it). If more than one calendar holds appointments (one per staff member or room), note each one.
4. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
5. **Test, read-only:** read the next 7 days of the appointment calendar(s). Show 3 to 5 appointments (day, time, first name, service only) and ask "Are these client appointments?" Note how a client's email appears (as an event guest, in the description, or not at all). Also search Gmail for booking confirmation emails from the last 14 days. Don't create anything yet.

Save the inbox address and calendar names in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Appointment sources and existing reminders (about 10 min)
Read `SOURCES.md` now.
1. "Where do your appointments live?" Set one main source, plus any extras:
   - **Google Calendar** (events with the client's name and email): read directly.
   - **A booking tool** (any booking or scheduling app): does it email the owner a confirmation for each booking, change and cancellation? Then Claude reads those emails. Or can the owner export bookings as a CSV or Excel file into a folder each day or week? Then Claude reads the newest export. Does it sync into Google Calendar? Then read the calendar.
   - **Paper diary, phone bookings, Messenger, Instagram or WhatsApp bookings:** the **paste route**. The owner adds them to Google Calendar themselves, or tells Claude in one line ("booked: Ana, cut and colour, Fri 2 PM, ana@example.com").
2. **Where does each client's contact come from?** Reminders need the client's email. Find it in the event guest list, the event description, the booking email or the export. Clients with no email: their reminder is drafted for the owner to paste into the app they use with that client, or the booking tool handles it.
3. **Does your booking tool already send reminders or texts?** This matters. Clients must not get two reminders for one appointment. For each source pick one:
   - **Tool keeps its reminders** (including any SMS the tool sends): Claude skips reminders for those bookings and still does the morning schedule, confirmations it can see, reschedule offers, the no-show log and rebook drafts.
   - **Claude's reminders replace the tool's email reminders:** the owner turns off the tool's email reminders themselves in the tool's own settings (Claude shows where it usually is, never changes it). Any SMS stays with the tool.
   - **Split:** the tool sends the 24h text, Claude drafts the 48h email with prep notes. Write the split in RULES.md.
   Claude never sends SMS. Texts only come from the owner's booking tool, if it offers them.
4. **Export test (if used):** ask the owner to export this week's bookings into `my-business/exports/` (or a Drive folder) and read it together: which columns hold date, time, client, email, service, staff and status.

Save the source table and the reminder split in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The business brief (about 15 min)
Copy `business-briefs/BLANK_business_brief.md` to `my-business/business-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form. You can show one of the fictional samples in `business-briefs/` if they want to see a finished brief (say it's a made-up example).

1. "What kind of appointments do you run, and who comes?"
2. **Health setting check:** "Do clients ever share health details with you, or are your services health related (physio, massage, therapy, nutrition, beauty treatments with medical questions)?" If yes, turn on **Health settings** in the brief (safety_rules.md): neutral service labels in messages, minimum data, no health details anywhere. Tell them plainly: "Please check your local privacy rules for client reminders. This kit keeps data to a minimum, but it isn't a certified medical system."
3. **Services and prep:** for each service: the name to use in messages (clinics: a neutral label such as "your appointment" or "follow-up session"), how long it takes, and **what the client should do before**: arrive 10 minutes early, wash hair, no caffeine, wear comfortable clothes, bring a referral letter or homework, patch test 48 hours before, park at the back. Prep notes must never mention a condition or treatment detail in health settings.
4. **Where:** the address or "online, link in your calendar invite", parking, entry notes. For home visits: "at your place" only, never the full address in a message.
5. **Cancellation and late policy:** the exact wording they already use (notice needed, late arrival rule). Claude may quote it, never enforce it. Ask: "Should reminders mention your policy, and should rebook messages after a no-show mention it?" Default: the 48h reminder mentions the notice period once, the rebook message doesn't mention fees at all.
6. **Reminder timing:** default 48 hours and 24 hours before. Ask if that suits them (some prefer 72h plus same morning; early appointments may need the reminder the afternoon before). Ask the **send hours** (for example 8 AM to 7 PM).
7. **Confirmation:** "Do you want clients to confirm?" Default yes: the 48h reminder asks "Reply YES to confirm, or reply to change". Unconfirmed by the deadline (default 12 hours before the 24h reminder is due, or noon the day before) means a reschedule offer is drafted instead of a plain 24h reminder.
8. **Rescheduling:** offer 2 or 3 times from their calendar (work hours, minimum notice, service length plus buffer), their booking link, or "reply and I'll find a time". Get the booking link if they use one.
9. **No-shows and late cancels:** how long counts as a late cancel (for example under 24 hours); whether to draft a rebook message after a no-show (default yes, the next morning); after how many no-shows the client becomes "Needs owner" (default 2 in 90 days). The owner decides any fee in their own tool; Claude never mentions money owed.
10. **Voice:** "Show me a reminder or message to a client you liked." Tone, greeting, sign-off, name to sign with.
11. **Never say:** things they never promise. Always add the defaults: no fees or money owed, no health details, no invented availability, no guilt or shaming language.
12. **Who needs the owner:** which replies Claude should never answer alone (complaints, refund or fee disputes, health questions, anything about children's safety, angry replies). These become "Needs owner" with no draft, only a summary.

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: The appointment sheet and no-show log (about 5 min)
Read `blocks/A2_appointment_sheet.md` and `templates/appointment-sheet-columns.md`.
1. Offer the choice in plain words:
   - **Google Sheets** (open it on your phone anywhere): use it if a tool in this session can create and edit Google Sheets cells (if available). Otherwise the sheet is an Excel file saved in their Google Drive folder through Google Drive for desktop, which also opens in the Google Sheets and Drive apps on the phone.
   - **Excel** on this computer: `my-business/appointments/appointments.xlsx` (or in their OneDrive or Drive folder so they can open it on the phone).
2. For the Excel route, ask before installing Python or openpyxl (the table above), then create the workbook with two tabs, **Appointments** and **No-show log**, the columns in the template, a Status dropdown and frozen headers.
3. If they already keep a client or no-show list, **back it up first** (copy with the date in the name), then ask which columns map to ours. Never overwrite their data.
4. Add the next 7 days of appointments found in Stage 1 or 2 (first names, emails, neutral service labels only).
5. Show them where it is and how to open it on the phone.

Save the sheet location in setup-status.md. Mark Stage 4 done.

---

## Stage 5: The first test batch (about 15 min)
1. Copy `templates/appt-RULES.md` to `my-business/appointments/RULES.md` and fill it from the brief, sources and sheet (exact calendars, booking emails or export folder, reminder split, timing, confirmation deadline, send hours, trust level 2, report channel, approval method, health settings on or off).
2. Read `message-templates/README.md` and adapt each template to the brief's voice and language. Save the adapted versions in RULES.md, "Message wording". In health settings, start from the clinic-safe versions.
3. Run blocks A1 to A6 once, by hand, while the owner watches: A1 (read the next 3 days), A2 (sheet rows), A3 (today's schedule summary, shown in the chat), A4 (48h and 24h drafts for 2 or 3 real appointments), A5 (one reschedule offer, if anyone is unconfirmed; otherwise a sample), A6 (REVIEW list). Create Gmail drafts as **drafts only** (not sent).
4. Show the REVIEW and one draft in Gmail. Ask: "Is this how you'd remind them? What would you change?" (tone, length, prep notes, policy line, sign-off). Save every correction in RULES.md ("Approved examples") and the brief. Repeat until they're happy.
5. Practice the approval once, the way they'll do it daily (they reply "OK 1" from the phone, or open the Gmail draft on the phone and tap Send themselves).
6. Run A7 at **Level 2**: the approved draft stays in Gmail Drafts and **the owner taps Send**. If it's a reminder they don't want to send, they can delete that draft themselves (Claude never deletes).
7. Show A8 once: ask "Did anyone not show up in the last week?" Log one example (or a made-up one marked TEST) and draft the rebook message. Do not send.

Mark Stage 5 done.

---

## Stage 6: Schedule and wrap up (about 10 min)
1. Fill `templates/morning-run-task.md` into `my-business/appointments/TASK-1-morning-run.md` (A1 to A8). One run each work morning at the time the computer is reliably on (for example `30 7 * * 1-6` for 7:30 AM Monday to Saturday). Check that no "[" placeholder remains.
2. Fill `templates/reply-check-task.md` into `my-business/appointments/TASK-2-reply-check.md` (confirmations, change requests, sending approved items). Default: twice a day inside work hours (for example `0 12,16 * * 1-6`). Owners with many appointments can choose every 2 hours.
3. Fill `templates/weekly-check-task.md` into `my-business/appointments/TASK-3-weekly-check.md` (A9 plus a short health check), once a week.
4. **Tell the owner first:** "I'm about to schedule 3 tasks: the morning run at [7:30 AM], the reply check at [noon and 4 PM], and the weekly report on [day]. They only write drafts, your schedule summary and your REVIEW list; nothing is sent without you. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone, inside their computer-on hours.
   **Usage:** each run uses some Claude usage, more on busy days. If they see limit messages, run the reply check once a day.
5. Tell them the 5 things to remember:
   - keep the computer on in the morning and the Claude app open;
   - approve from your phone ("OK all", "OK 1, 3", or your changes), or tap Send on the Gmail draft yourself;
   - tell Claude about no-shows and late cancels ("Sam no-show", "all attended"); Claude asks in the morning summary too;
   - add phone, walk-in and DM bookings to your calendar, or tell Claude in one line;
   - say "change my prep notes", "pause reminders" or "stop everything" anytime.
6. Mention the 2 bonus automations (waitlist gap filler, rebooking-due nudges) and say you'll offer them after the first week.
7. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first full week** (7 days of morning runs in the log): offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their pain best.
- **"Add a service / change prep notes / change my policy wording"**: edit `my-business/business-brief.md` and RULES.md, show the change, test with one draft.
- **"Remind 72 hours before / same morning / no 48h"**: change the timing in RULES.md and the TASK file; keep at most 2 reminders per appointment (plus one reschedule offer if unconfirmed).
- **"My booking tool now sends reminders"**: update the reminder split in RULES.md so clients don't get two.
- **"Add a calendar / a staff member / an export"**: SOURCES.md for that source, test one read, update RULES.md and the TASK files.
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what A7 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

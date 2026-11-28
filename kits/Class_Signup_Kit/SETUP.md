# SETUP: how Claude sets up the owner's class sign-ups

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **a roster with every upcoming session, the first real confirmations and reminders approved, and the checks running**, in about 60 to 75 minutes for a first-timer. The owner only answers questions, builds or points to their sign-up form, clicks Connect and Allow, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Gmail and Calendar, 2 Sign-up sources and form, 3 Business brief and sessions, 4 Email rules, minors and payments, 5 Roster, 6 First test batch, 7 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **attendee email language** for drafts. Use their **currency**, **date format** and **time zone** everywhere (examples in this kit use £, A$ and US$; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (optional, for the roster) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python package for the roster | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl` |

Python and openpyxl are needed to fill the roster template and read exported lists (Stages 2 and 5). Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your class sign-ups. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your Gmail, we set up where sign-ups come in, I build a roster with seats and a waitlist for each class, we draft a few confirmations and reminders together, then I set up the regular checks). Note their **country**, **time zone**, **currency** and **date format** (day/month or month/day; ask, don't assume).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. Note the OS, free disk, whether Google Drive for desktop, Excel and Python are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (search and read mail, create drafts, send);
- a **Google Calendar** connector (list events; used to show class dates and spot clashes);
- a Google Drive connector, and whether any tool can **read Google Forms responses** or **create and edit Google Sheets cells** (if available; many setups can only read files);
- a **scheduled-tasks** tool. **Required** for the regular checks. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone);
- browser tools named like `claude-in-chrome` (not needed for this kit's regular runs).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake in work hours
Explain: the checks only run while the computer is on, awake, and the Claude app is open. A sign-up that arrives while it's off is picked up at the next check. Reminders are drafted at the daily class run, so the computer should be on most mornings.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: HELP.md, "Laptop lid closed or on battery".
- Ask which **days and hours** the computer is usually on. Save them.

Mark Stage 0 done.

---

## Stage 1: Gmail and Google Calendar (about 10 min)
Read `blocks/C1_signup_intake.md` and `blocks/C4_confirmation_drafts.md` now.

1. **Which email?** "Which email address do you use with your students or customers?" If it's Gmail or Google Workspace: good. If not, HELP.md "My business email isn't Gmail". Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in, Allow. They click; you never type the password.
3. **Connect Google Calendar** the same way (optional but useful): the calendar where they keep their classes. Claude uses it to check class dates and spot clashes, and (only with the owner's OK) to add a new session.
4. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
5. **Test, read-only:** search Gmail for the last 30 days of sign-up emails (form notifications, booking or ticket confirmations, "I'd like to join", "is there space"). Show 3 to 5 subject lines (first names only) and ask "Are these sign-ups?" Read the calendar for the next 4 weeks and list the classes you see. Don't create anything yet.

Save the email address and calendar name in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Sign-up sources and the form (about 15 min)
Read `SIGNUP_SOURCES.md`, `SIGNUP_FORM_TEMPLATE.md` and `blocks/C1_signup_intake.md` now.

1. "How do people sign up for your classes today?" Go through the routes one by one in plain words:
   - **A Google Form** (the kit's form, or one they already have): the owner builds it from `SIGNUP_FORM_TEMPLATE.md` in their own Google account (Claude walks them through each question; they click). Turn on **response email notifications** so each sign-up lands in Gmail, and (optional) link the form to a Google Sheet of responses. Claude reads the notification emails, or the responses sheet if a tool can read it.
   - **A booking or ticket tool** (class booking apps, event ticket sites, a website booking plugin, a payment tool that sends a receipt): Claude reads its **confirmation emails** in Gmail. Find 2 real ones together and note the sender, subject and where the name, class and date appear. If the tool can export a list, the owner can drop the file into `my-business/signups/` instead.
   - **A pasted or typed list**: the owner pastes names ("Saturday taster: Ana ana@..., Ben ben@...") or drops a spreadsheet.
   - **Messages and calls** (Messenger, Instagram, WhatsApp, SMS, phone, walk-ins): the **paste route**. The owner tells Claude "new sign-up: ...". Claude never reads these apps.
   More than one is fine.
2. **Form test:** if they use the form, ask them to fill it once as a test now and find the notification email together. Mark it as a test so it never counts.
3. **Children:** "Do any of your classes have people under 18?" If yes, the form uses the under-18 version (parent fills it in, parent email only). See `EMAIL_RULES.md`, "Minors".
4. **Payments:** "How do people pay?" (online through their booking tool, a payment link the owner sends, at the door, free). Note it. Claude only copies what the tool's email or the owner says into the Payment column, never asks anyone for money, never makes payment links.

Save the sources, the sender and subject patterns, and the form link (not any password) in setup-status.md. Mark Stage 2 done.

---

## Stage 3: Business brief and sessions (about 15 min)
Copy `business-briefs/BLANK_business_brief.md` to `my-business/business-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. You can show one of the fictional samples in `business-briefs/` if they want to see a finished brief (say it's a made-up example).

1. **Classes:** "Which classes or workshops do you run?" For each: name, how long, where (address or room, or "online" and how the link is shared), how many seats, a minimum to run (optional), what to bring, what to wear, who teaches, ages if it's for children.
2. **Dates:** the next 4 to 8 weeks of sessions: date, start time, end date for multi-day workshops or courses (for example "Sat and Sun", "6 Thursdays"). These become the Sessions tab.
3. **Arrival and practical notes:** when to arrive, parking, entrance, accessibility, rain plan for outdoor classes, pick-up time for children.
4. **Cancel and waitlist rules:** how late can someone cancel? Refund or credit (the owner decides and does it in their own tool)? How long does a waitlisted person have to accept a freed seat? (Default 1 day; on the last day before the class, Claude flags it to the owner instead.)
5. **Reminders:** default 2 days and 1 day before. Ask if that suits them. Single-day classes get both; multi-day workshops and courses get them before the first day (later days only if the owner asks).
6. **After the class:** the feedback form link (a short Google Form they own, or "just reply to this email"), and which class to invite people to next. Ask if the thank-you should go the day after (default).
7. **Prices:** "Do you want prices in emails?" If yes, the exact price list, dated. Default: no prices; the confirmation says how payment works, in the owner's words.
8. **Voice:** "Show me 2 or 3 messages you sent to students that you liked." Tone, greeting, sign-off, name to sign with.
9. **Never say:** no invented discounts or deadlines, no "only 2 seats left" unless the roster shows it and the owner allows it, no health or results promises ("lose weight", "cure back pain"), no "best/cheapest".
10. **Who needs the owner:** replies Claude must never answer alone (health or injury questions, allergies, accessibility needs, complaints, refund requests, safeguarding or anything about a child's welfare, price arguments). These become "Needs owner" with a summary, no draft.

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: Email rules, minors and payments (about 5 min)
Read `EMAIL_RULES.md` now.
1. Confirm the country (or countries) their attendees are in.
2. Explain the two kinds of email in plain words: **booking emails** (confirmation, waitlist note, reminders, seat offer, class changes) are about a class the person signed up for; the **thank-you with the next class** also promotes a class, so it always carries the opt-out line and footer. Go through the matching row of the "Common rules" table. Say clearly: "This is a summary, not legal advice. Please check the official page I link if you're unsure."
3. Fill the **business details footer** in the brief: business name, a contact email, and a postal address if their rules ask for one (the US rules do for promotional email).
4. Fill the **opt-out line** (default: "Prefer not to hear about future classes? Reply 'stop' and I won't email you about them.").
5. **Minors:** if they teach children, confirm: parent or guardian contact only; the child's first name and last initial; nothing else about the child in the roster, drafts or logs; the owner reads health, allergy and pick-up notes in the form themselves. Some countries have child data rules; the owner checks them.
6. **Payments:** confirm Claude never handles money, and how the confirmation should mention payment ("Paid, thank you" only when the tool's email or the owner says so; "Payment at the door" or the owner's own payment wording otherwise).

Save the country, footer, opt-out line and minors choice in setup-status.md and the brief. Mark Stage 4 done.

---

## Stage 5: The roster (about 10 min)
Read `blocks/C2_roster_sheet.md`, `blocks/C3_seats_and_waitlist.md` and `templates/roster-sheet-columns.md`.
1. Offer the choice in plain words:
   - **Excel file in their Google Drive folder** (opens on the phone in the Drive and Sheets apps) through Google Drive for desktop;
   - **Excel on this computer:** `my-business/roster/Class_Roster.xlsx` (or in OneDrive);
   - **Google Sheets** only if a tool in this session can create and edit Google Sheets cells (if available). Keep the same tabs, columns and formulas.
2. Ask before installing Python or openpyxl (the table above). Copy `templates/Class_Roster_TEMPLATE.xlsx` to the chosen place as `Class_Roster.xlsx`. Never write over an existing file.
3. Fill the **Start** tab (business name, attendee email language, time zone, reminder days, seat offer hold days, minimum check days).
4. Fill the **Sessions** tab from Stage 3: one row per session, with a short Session ID (for example `POT-01`), class name, start date, start time, end date for multi-day, schedule note, location, what to bring, seats, minimum, teacher.
5. If they already have sign-ups (form responses, booking emails, a paper list): **back up first** (copy any file they give you to `my-business/signups/originals/` with the date in the name), then add them to the **Signups** tab **in the order people signed up**, with "Joined as" Seat or Waitlist by that order. First name, last initial, email (a parent's email for under 18s), source, payment as the tool or owner says.
6. Open it with the owner (or show a summary): sessions, seats left, waitlists, who still needs a confirmation. Spot-check one session the owner knows: "Saturday taster: 6 seats, 6 booked, 2 waiting. Right?"
7. Show them where it is and how to open it on the phone.

Save the roster location in setup-status.md. Mark Stage 5 done.

---

## Stage 6: The first test batch (about 15 min)
1. Copy `templates/class-RULES.md` to `my-business/roster/RULES.md` and fill it from the brief, the sources, the email rules and the roster (roster path, sources and search rules, reminder days, hold time, send hours, daily limit, trust level 2, report channel, approval method).
2. Pick a few real rows (or the owner's choice): run C1 to C7 once, by hand, while the owner watches: C1 (log a new sign-up), C2 and C3 (seat or waitlist), C4 (confirmation), C5 (a reminder for a class in the next 2 days, if any), C7 (REVIEW). Create the drafts in Gmail as **drafts only** (not sent).
3. Show the REVIEW and one draft in Gmail. Ask: "Is this how you'd write it? What would you change?" (tone, length, time and place, what to bring, payment wording, sign-off, footer). Save every correction in RULES.md ("Approved examples") and the brief. Repeat until they're happy.
4. Practice the approval once, the way they'll do it every day (they reply "OK 1" from the phone, or open the Gmail draft on the phone and tap Send themselves).
5. Run C8 at **Level 2**: the approved draft stays in Gmail Drafts and **the owner taps Send**.
6. Show C6 on one example: what a seat offer would look like when someone cancels, and how "yes", "no" and no answer are logged. Do not send.
7. Show C9 on one example: the thank-you with the feedback link and the next class, and how attendance is marked ("all came except Mia"). Do not send.

Mark Stage 6 done.

---

## Stage 7: Schedule and wrap up (about 10 min)
1. Fill `templates/signup-check-task.md` into `my-business/roster/TASK-1-signup-check.md` (C1 to C4, C6 to C8: new sign-ups, cancellations, waitlist offers and answers, approvals). Default: 3 times a day on work days, 9 AM, 1 PM and 5 PM (cron `0 9,13,17 * * 1-6`), inside their computer-on hours. Busy studios can pick every 2 hours.
2. Fill `templates/daily-class-run-task.md` into `my-business/roster/TASK-2-daily-class-run.md` (C5 reminders, C6 offer expiry, C9 thank-yous, minimum check, today's class list). Default: every day at 8 AM (cron `0 8 * * *`), or work days only if the computer is off at weekends (then Friday's run also drafts Sunday's and Monday's reminders; RULES.md notes it).
3. Fill `templates/monthly-summary-task.md` into `my-business/roster/TASK-3-monthly-summary.md` (C10 plus a health check). Default: the 1st of each month at 8 AM (cron `0 8 1 * *`); if the 1st is a day the computer is off, the next run catches up.
4. Check that no "[" placeholder remains in any TASK file.
5. **Tell the owner first:** "I'm about to schedule 3 tasks: the sign-up check [3 times a day], the daily class run [every morning at 8], and the monthly attendance summary [on the 1st]. They only write drafts, your roster and your list; nothing is sent without you. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone.
   **Usage:** each run uses some Claude usage. If they see limit messages, run the sign-up check twice a day.
6. Tell them the 5 things to remember:
   - keep the computer on and the Claude app open in work hours, and on most mornings;
   - approve from your phone ("OK all", "OK 1, 3", or your changes), or tap Send on the Gmail draft yourself;
   - paste sign-ups and cancellations from messages and calls ("new sign-up: ...", "Ben cancelled Saturday");
   - after each class, say who came ("all came except Mia") so the thank-yous and the monthly summary are right;
   - say "add a date", "who's coming Saturday?", "pause emails" or "stop everything" anytime.
7. Mention the 2 bonus automations (a low sign-up alert, and a class pack counter) and say you'll offer them after the first month.
8. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first monthly summary:** offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits best.
- **"Add a class / add dates"**: new rows on the Sessions tab (and in the brief if it's a new class), a calendar event only with the owner's OK. If the form lists class dates, remind the owner to add the new date to the form's options themselves.
- **"Change the seats"**: change Seats on that session. If seats go **down** below the people already booked, never remove anyone: tell the owner who would move to the waitlist and let them decide. If seats go **up**, the waitlist gets seat offers in order (C6).
- **"Cancel a class / move a class"**: Owner status = Cancelled (or new date and time), then draft the change email for every booked and waitlisted person from `message-templates/07_class_change_or_cancel.md`, for the owner's OK. Refunds or credits: the owner does them in their own tool.
- **"Change what to bring / location / reminder days / hold time"**: edit the Sessions tab, the brief and RULES.md, show the change, test with one draft.
- **"Change my voice / footer / opt-out line / feedback form"**: edit the brief and RULES.md, show the change, test with one draft.
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what C8 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

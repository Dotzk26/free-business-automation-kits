# SETUP: how Claude sets up the owner's new client onboarding

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **one client taken through the whole flow (folder, welcome draft, intake, kickoff times) and the onboarding check running**, in about 60 to 75 minutes for a first-timer. The owner only answers questions, clicks Connect and Allow, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Gmail, Calendar and Drive, 2 How a "yes" arrives, 3 Onboarding brief, 4 Folder template and intake checklist, 5 Tracker, 6 First client, 7 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **client language** for emails to clients. Use their **currency**, **date format** and **time zone** everywhere (examples in this kit use US$, £ and A$; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (helps with folders and the tracker) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python package for the tracker | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl` |

Python and openpyxl are needed for the Excel tracker (Stage 5) and its helper `onboard_tool.py`. Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your new client onboarding. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your Gmail, Calendar and Drive, I learn how you welcome new clients, we take one client through it together, then I set up the regular check). Note their **time zone**, **currency** and **date format** (ask if unsure; don't assume any country).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. Any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop and Excel are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (search and read mail, create drafts, send);
- a **Google Calendar** connector (list events or check free/busy; create events);
- a **Google Drive** connector: can it **create folders**, **copy files** and **create Google Docs**? (if available; many setups can only search and read);
- whether any tool can **create and edit Google Sheets cells** (if available);
- a **scheduled-tasks** tool. **Required** for the regular onboarding check. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone);
- browser tools named like `claude-in-chrome` (rarely needed in this kit; never for Meta apps).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake in work hours
Explain: the onboarding check only runs while the computer is on, awake, and the Claude app is open. A "yes" that arrives while it's off is picked up at the next check.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep. "When plugged in, PC goes to sleep after": Never or a long time.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: keep the lid open and plugged in during work hours (HELP.md, "Laptop lid closed or on battery").
- If the Claude app has a "keep computer awake" option, point them to it.
- Ask which **days and hours** the computer is usually on. Save them. The onboarding check runs inside those hours.

Mark Stage 0 done.

---

## Stage 1: Gmail, Calendar and Drive (about 10 min)
Read `blocks/O3_client_folder.md` and `blocks/O6_kickoff_invite.md` now.

1. **Which inbox?** "Which email address do you use with clients?" Gmail or Google Workspace: good. Another provider: explain this kit is written and tested for Gmail; the owner can forward signed or accepted quote emails to a Gmail address in their provider's own settings (they do it; HELP.md, "My business email isn't Gmail"). Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in with the business Google account, Allow. They click; you never type the password.
3. **Connect Google Calendar** the same way, with the calendar they really use for calls and sessions. If they use a booking app (Calendly, Acuity, Square, Fresha or similar), note its **public booking link**; the welcome email can share the link instead of times.
4. **Connect Google Drive** the same way. Then pick the **folder route** (O3): A, the Drive connector can create folders (and copy files); B, Google Drive for desktop is on this computer, so Claude makes folders inside the synced Drive folder; C, neither, so Claude writes the folder list and the owner makes the folder in a minute. Tell the owner which route you'll use in one line.
5. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
6. **Test, read-only:** search the inbox for the last 30 days of likely "yes" emails (signed, accepted, "let's go ahead", e-sign completed, deposit paid notifications from their own tools). Show 3 to 5 subject lines (first names only) and ask "Are these new clients saying yes?" Then read the calendar for the next 7 days and say how many free blocks you see in their work hours. Don't create anything yet.

Save the inbox address, calendar name and folder route in setup-status.md. Mark Stage 1 done.

---

## Stage 2: How a "yes" arrives (about 5 min)
Read `CHANNELS.md` now.
1. "When a client says yes, how do you usually find out?" Go through: they tell you (call, in person), a reply email, a signed proposal or e-sign notification, an accepted quote in a quote tool, a deposit paid notification, a booking confirmation, Messenger, Instagram, WhatsApp, text.
2. For each, set the route from CHANNELS.md and tell the owner in one line what they do and what Claude does:
   - **Owner tells Claude:** always works: "new client: Rosa, website package, rosa@example.com" in this chat (computer or phone).
   - **Signed or accepted emails from the owner's own tools:** Claude watches for those senders (saved in RULES.md) and starts the client automatically, flagged in the REVIEW.
   - **A client's own "yes" email:** Claude asks the owner first ("Is Rosa a new client? OK yes 2").
   - **Messenger, Instagram, WhatsApp, texts:** the **paste route**. The owner pastes the message or types one line; Claude never reads those apps.
3. **Quote and Proposal Kit owners:** if `Quote_Proposal_Kit` runs on this computer, ask whether its "Accepted" status should start onboarding here (CHANNELS.md). If they used its client welcome bonus, switch it off for new clients so they don't get two welcome emails (the owner decides).

Save the yes-routes table in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The onboarding brief (about 15 min)
Copy `business-briefs/BLANK_onboarding_brief.md` to `my-business/onboarding-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form. You can show one of the fictional samples in `business-briefs/` if they want to see a finished brief (say it's a made-up example).

1. "What services or packages do new clients buy?" (one onboarding flow per service if they differ a lot; most owners need 1 to 3)
2. **Next steps, in order:** "After someone says yes, what happens, step by step?" (their own agreement or engagement letter, deposit or first invoice from their own tool, kickoff call, intake, start date). Write the owner's own words. Claude never writes these documents.
3. **Your own terms and links:** "Which of your own documents or links does a new client get?" (agreement, terms page, policies, payment page, booking link, client portal, welcome guide). Save the exact link or file name and **the exact sentence** the owner wants in the email (for example "Your agreement comes from me through DocuSign today"). Claude quotes, never rewrites or summarises terms.
4. **What we need from you:** per service, the 4 to 12 things they always need from a new client (information, answers, files, access, choices). Mark anything sensitive (ID, tax or bank papers, health information) as **secure route only**: the owner's portal or a folder shared only with that client, or the Client Document Chaser Kit; account access only through the platform's own invite feature.
5. **What happens when:** the usual timeline in the owner's words ("Week 1: kickoff and intake. Week 2: first draft..."). Fixed dates only when the owner confirms them per client.
6. **Kickoff:** call or first session? Length, buffer, video link or place (the owner's own meeting link), work days and hours, minimum notice, how far ahead to offer, times never offered. Offer times from the calendar, a booking link, or both?
7. **Intake format:** a free **Google Form** (best: one form per service, the owner creates it from text Claude writes), a **checklist doc** in the client folder, or simply the list in the welcome email. How should a reminder go: every how many days (default 3), how many at most (default 3)?
8. **Check-ins:** day 7 and day 30 after the start date (or the kickoff if there's no start date). What should they ask? (default: "How is it going so far? Anything unclear or anything you need from us?") Any client types who skip them?
9. **Voice:** "Show me a welcome or first email you sent and liked." Tone, greeting, sign-off, name to sign with.
10. **Never say:** promises they never make (results, launch dates, "guaranteed"), plus the defaults: no invented dates, prices, terms or promises; no legal, tax, medical or financial advice.
11. **Needs the owner:** which situations Claude never handles alone (a client wants to change the scope or price, a complaint, a refund or cancellation, anything legal, a client who sounds unhappy). These become "Needs owner" in the REVIEW with a summary, no draft.

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: Folder template and intake checklist (about 10 min)
Read `blocks/O3_client_folder.md`, `blocks/O5_intake_checklist.md`, `templates/client-folder-template.md` and the files in `templates/intake/`.

1. **Folder template:** "Do you already have a client folder you copy for each new client?" If yes, find it in Drive together (read-only) and note its name and subfolders. If not, offer the default in `templates/client-folder-template.md` and adjust it with the owner. Save the template, the **parent folder** (for example `Clients`) and the **naming rule** (default `[Client name] [YYYY-MM]`) in RULES.md. Ask before creating any folder.
2. **Intake checklist per service:** fill `templates/intake/intake-checklist-template.md` from the brief (one per service) into `my-business/intake/[service]-checklist.md`.
3. **Google Form route:** write the form text with `templates/intake/google-form-text.md` into `my-business/intake/[service]-form-text.md`. If a tool in this session can create Google Forms (if available), offer to create it, with the owner's yes. Otherwise the owner creates it: forms.google.com, Blank form, paste each question (about 5 minutes; Claude stays with them). Then the owner turns on **"Get email notifications for new responses"** (Responses tab, the three dots menu) so answers reach Gmail, and gives Claude the form's **share link**. Never put questions asking for passwords, ID numbers, card or bank numbers in a form.
4. **Doc route:** the checklist is saved in each client folder as a Google Doc (if a Drive tool can create Docs) or a Word file (python-docx in `my-business/.venv`, only after the owner says yes to installing), named `Intake checklist - [Client name]`. Or the list simply goes in the welcome email.

Mark Stage 4 done.

---

## Stage 5: The onboarding tracker (about 5 min)
Read `blocks/O2_onboarding_tracker.md` and `templates/tracker-columns.md`.
1. Offer the choice in plain words:
   - **Excel tracker** (recommended): a copy of `templates/Onboarding_TRACKER_TEMPLATE.xlsx` saved as `onboarding-tracker.xlsx` in their Google Drive folder (through Google Drive for desktop, so it opens in the Drive and Sheets apps on the phone) or in `my-business/tracker/`. It has a Dashboard, a Clients tab, an Intake items tab and a Messages log, with the stage worked out by formulas.
   - **Google Sheets:** only if a tool in this session can edit Google Sheets cells (if available). Same tabs and columns; the owner can also import the Excel file into Google Sheets themselves (the formulas work there too).
2. For the Excel route, ask before installing Python or openpyxl (the table above). Copy the template (never edit the template itself), and copy `templates/onboard_tool.py` to `my-business/tracker/onboard_tool.py`. Fill the Start tab: business name, client language, reminder gap and maximum, check-in days.
3. If they already keep a client list, **back it up first** (copy with the date in the name), then ask which clients are still onboarding and add only those (first name or business name, email). Never overwrite their data.
4. Show them where it is and how to open it on the phone. Explain the stages in one line each (tracker-columns.md).

Save the tracker location in setup-status.md. Mark Stage 5 done.

---

## Stage 6: The first client (about 15 min)
1. Copy `templates/onboarding-RULES.md` to `my-business/onboarding/RULES.md` and fill it from the brief, routes, folder template, intake and tracker (exact inbox, yes senders, Drive parent folder and naming rule, calendar, form links, tracker path, reminder gap and maximum, check-in days, send hours, trust level 2, report channel, approval method).
2. Pick one real client who said yes recently (from Stage 1), or a **practice client** using the owner's own second email address. Run O1 to O7 once, by hand, while the owner watches: O1 (the yes), O2 (tracker row and intake items), O3 (client folder, after the owner says "yes, make it"), O4 (welcome draft), O5 (intake link or doc), O6 (2 or 3 kickoff times), O7 (REVIEW). Create the welcome email as a Gmail **draft only** (not sent).
3. Show the REVIEW, the folder and the draft. Ask: "Is this how you'd welcome a client? What would you change?" (tone, length, the next steps, the checklist, the times). Save every correction in RULES.md ("Approved examples") and the brief. Repeat until they're happy.
4. Practice the approval once, the way they'll do it daily (they reply "OK 1" from the phone, or open the Gmail draft on the phone and tap Send themselves).
5. Run O8 at **Level 2**: the approved draft stays in Gmail Drafts and **the owner taps Send** (or deletes it themselves if it was practice; Claude never deletes).
6. Show what O9 and O10 will look like: one intake reminder draft listing only missing items, and a day-7 check-in draft. Don't send them.
7. **Sharing:** show the owner how to share the new client folder with the client in Drive (Share, the client's email, Viewer or Editor as they choose). They click; Claude never changes sharing.

Mark Stage 6 done.

---

## Stage 7: Schedule and wrap up (about 10 min)
1. Fill `templates/onboarding-run-task.md` into `my-business/onboarding/TASK-1-onboarding-check.md` (O1 to O10). Pick the frequency with the owner: 3 times a work day is plenty for most (for example `0 9,13,17 * * 1-5`), or every 2 hours if yeses come in fast, only inside their computer-on hours. Check that no "[" placeholder remains.
2. Fill `templates/weekly-check-task.md` into `my-business/onboarding/TASK-2-weekly-check.md` (tracker report plus a short health check), once a week.
3. **Tell the owner first:** "I'm about to schedule 2 tasks: the onboarding check [3 times a day on work days], and the weekly report on [day]. They only make folders, drafts and your list; nothing is sent without you. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone, inside their computer-on hours.
   **Usage:** each check uses some Claude usage. If they see limit messages, check twice a day instead.
4. Tell them the 5 things to remember:
   - keep the computer on and the Claude app open in work hours;
   - say "new client: [name], [service], [email]" the moment someone says yes on a call, in person or in a DM;
   - approve from your phone ("OK all", "OK 1, 3", or your changes), or tap Send on the Gmail draft yourself;
   - share each new client folder with the client yourself (Claude makes it, you share it);
   - tell Claude when something arrives outside Gmail ("Rosa sent her logo", "kickoff done") and say "stop everything" anytime.
5. Mention the 2 bonus automations (a welcome packet in each client folder, a team handoff brief) and say you'll offer them after the first 2 clients.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **"New client: ..."**: run O1 to O7 for that client now, then add the REVIEW items.
- **After the first 2 clients went through** (or 2 weeks): offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their pain best.
- **"Change my welcome email / next steps / checklist / voice"**: edit `my-business/onboarding-brief.md`, RULES.md and the intake files, show the change, test with one draft.
- **"Add a service"**: Stage 3 questions for that service, a new intake checklist (and form text), test once.
- **"Slower / fewer reminders"**: change the gap or maximum in RULES.md and the tracker's Start tab (never more than 5 reminders).
- **"Rosa sent everything" / "kickoff done" / "start date is March 3"**: update the tracker (O2) with the owner's words.
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what O8 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md. One client only: tracker Paused = Yes.
- **Something broke**: SUPPORT.md.

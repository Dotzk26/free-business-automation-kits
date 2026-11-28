# SETUP: how Claude sets up the owner's document chaser

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **real clients with checklists in the tracker, the first reminder drafts approved, and the arrivals check running**, in about 60 to 75 minutes for a first-timer. The owner only answers questions, clicks Connect, Allow and Share, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Gmail and Drive, 2 Intake and privacy, 3 Practice brief and checklists, 4 Tracker, 5 First test batch, 6 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **client language** for emails to clients. Use their **time zone** and **date style** everywhere (examples in this kit come from the US, the UK and the Philippines; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (optional, helps with scans and photos) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python package for the tracker | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl` |

Python and openpyxl run `chaser_tool.py`, which keeps the tracker right (Stage 4). Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your client document chaser. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your Gmail and Drive, I learn your services and checklists, we build a tracker with a few real clients, then I set up the regular check and reminder drafts for your OK). Note their **time zone** and **date style** (ask if unsure; don't assume any country).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. Any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop and Excel are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (search and read mail, create drafts, send);
- a **Google Drive** connector (list folders and files, read file text; some setups can also create folders);
- whether any tool can **create and edit Google Sheets cells** (if available; many setups can only read Sheets);
- a **scheduled-tasks** tool. **Required** for the regular arrivals check. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake in work hours
Explain: the arrivals check only runs while the computer is on, awake, and the Claude app is open. Files that arrive while it's off are picked up at the next check.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: HELP.md, "Laptop lid closed or on battery".
- Ask which **days and hours** the computer is usually on. Save them.

Mark Stage 0 done.

---

## Stage 1: Gmail and Google Drive (about 10 min)
Read `blocks/C3_arrivals_watch.md` now.

1. **Which inbox?** "Which email address do clients send documents to?" If it's not Gmail or Google Workspace: HELP.md, "My practice email isn't Gmail". Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in with the practice Google account, Allow. They click; you never type the password.
3. **Connect Google Drive** the same way, with the account that holds the client folders.
4. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
5. **Test, read-only:** search the inbox for the last 14 days of emails with attachments from clients (first names only on screen). Show 3 to 5 and ask "Are these client documents?" Then list the top level of their Drive: "Where do you keep client folders?" Don't open any client file yet.

Save the inbox address and the client folder location in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Intake and privacy (about 10 min)
Read `INTAKE.md` and the Privacy section of `safety_rules.md` now.
1. "How do clients send you documents today?" Go through: client portal, Drive folders, email attachments, paper or post, in person, messaging apps.
2. **Secure route:** set the route for each from INTAKE.md and tell the owner in one line what they do and what Claude does:
   - **Portal:** Claude doesn't log in to portals. It reads the portal's notification emails ("Maria uploaded 2 files") if the portal sends them, and the owner tells Claude about the rest, or the portal syncs files to a Drive folder.
   - **Drive folder per client, shared only with that client:** fully covered. Claude can make the folders if a tool allows it (with a yes); **the owner shares each folder** with the client's email (Share, add the email, Editor or "can add files"; never "anyone with the link").
   - **Email attachments:** covered, but Claude won't suggest email for sensitive documents if a portal or shared folder exists.
   - **Paper, post, in person, messaging apps:** the owner says "Maria dropped off her P60" and Claude marks it.
3. **Sensitive documents:** "Which documents should only come through the portal or the shared folder, never by email?" (default: photo ID, bank statements, tax forms showing ID numbers, payslips). Save the list in the brief.
4. **Check your rules (say this plainly):** privacy laws (for example GDPR, UK GDPR, the Philippines Data Privacy Act of 2012) and professional confidentiality rules apply to client documents. When Claude reads an email or a file, the text is processed by Anthropic's Claude service under their plan. Ask the owner to check their own rules, client agreements and Claude plan settings before going live; offer to mark any client "Manual only". Record their answer ("checked", "will check", "manual only for: ...") in setup-status.md. Don't give legal advice; don't say whether it's allowed.
5. **Gmail labels (if available):** propose `Docs/Received` and `Docs/To confirm`. Ask before creating. If labels aren't available, the tracker alone is fine.

Save the intake table in setup-status.md. Mark Stage 2 done.

---

## Stage 3: Practice brief and checklists (about 15 min)
Copy `business-briefs/BLANK_practice_brief.md` to `my-business/practice-brief.md` and fill it as you go. **One question at a time**, conversational. You can show one of the fictional samples in `business-briefs/` (say it's a made-up example).

1. "What services do you chase documents for?" (for example individual tax returns, monthly books, mortgage applications, visa files, new hires)
2. **Checklists, one service at a time:** "Do you already have a list of what you ask clients for?" If yes, ask them to paste it, or point to the file in Drive (read it). If no, show the matching example in `checklists/` and go through it **line by line with them**: keep, remove, rename, add. Say clearly: "These examples are a starting point, not a list of what any tax office, lender or authority requires. Your list is yours." Save each as `my-business/checklists/<service>.md` from `checklists/BLANK_service_checklist.md`: document names, the detail to ask for (period, which account), required or "if applicable", sensitive yes or no, and the owner's own questions that switch items on (for example "Did you sell any investments?").
3. **Reminders:** "How often should a client get a reminder, and how many before you'd rather call?" Default: every 5 days, maximum 4, then "Owner to call". Send hours (for example 9 AM to 6 PM, Monday to Friday).
4. **Deadline line:** "Do you give clients a date to send everything by? How do you say it?" Save their exact wording (for example "To get your return done on time, please send these by [date]."). If they mention consequences (late fees, missing a lender's deadline), use **only their exact words**; never add your own.
5. **Voice:** "Show me 1 or 2 emails you've sent asking for documents." Tone, greeting, sign-off, name.
6. **Needs owner:** what Claude should never answer alone (fee questions, "do I need to file?", "will I qualify?", complaints, a client who is upset or unwell). These pause that client's drafts and come to the owner.
7. **Weekly summary:** day and time (for example Monday 8 AM), and how (phone notification, plus optionally an email to their own address).

Read the brief and the checklists back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: The tracker (about 10 min)
Read `blocks/C5_chase_tracker.md` and `templates/tracker-columns.md`.
1. Offer the choice in plain words:
   - **Excel file in their Google Drive folder** (through Google Drive for desktop): opens in the Google Sheets and Drive apps on the phone. Usually best.
   - **Excel on this computer:** `my-business/chaser/Chaser.xlsx` (or in OneDrive).
   - **Google Sheets** only if a tool in this session can edit cells; same tabs and columns.
2. Ask before installing Python or openpyxl (the table above). Copy `templates/Chaser_TEMPLATE.xlsx` to the chosen place as `Chaser.xlsx` and `templates/chaser_tool.py` to `my-business/chaser/`. Fill the Start tab (practice name, client language, reminder gap and maximum).
3. If they already keep a client list or chase list, **back it up first** (copy with the date in the name), then ask which columns map to ours. Never overwrite their data.
4. **Add 3 real clients** the owner picks (Clients tab: name or reference, service, checklist, email, upload route, folder link, deadline if any). Use `chaser_tool.py add-client` and `add-items` (items from that service's checklist; the owner switches off what doesn't apply, or marks "If applicable").
5. Show where it is and how to open it on the phone.

Save the tracker location in setup-status.md. Mark Stage 4 done.

---

## Stage 5: The first test batch (about 15 min)
1. Copy `templates/chase-RULES.md` to `my-business/chaser/RULES.md` and fill it from the brief, intake and tracker (inbox, client folders, matching rules, reminder gap and maximum, send hours, daily limit, trust level 2, report channel, approval method).
2. **Client folders (C2):** for each of the 3 clients, check a folder exists. If not, offer to create it (if a tool allows; ask first) or show the owner how. **The owner shares it** with the client; you never change sharing.
3. **Arrivals (C3 and C4):** run one check by hand on the 3 clients while the owner watches. Show what you marked Received and what went to To confirm, with reasons. Ask the owner to answer the To confirm items. Adjust the matching rules in RULES.md.
4. **First request or reminder (C6):** draft one email for a client who is missing items, in their thread, as a **Gmail draft only**. It lists only the missing items, points to the secure route, has the deadline line if set, and asks for no numbers in email. Show the REVIEW and the draft. Ask "Is this how you'd ask? What would you change?" Save every correction in RULES.md ("Approved examples") and the brief.
5. Practice the approval once, the way they'll do it daily (reply "OK 1" on the phone, or open the Gmail draft and tap Send).
6. Run C7 at **Level 2**: the approved draft stays in Gmail Drafts and **the owner taps Send**. Then log it (`chaser_tool.py log-reminder`). If it's a test they don't want sent, they can delete the draft themselves (Claude never deletes).
7. Show the Dashboard tab.

Mark Stage 5 done.

---

## Stage 6: Schedule and wrap up (about 10 min)
1. Fill `templates/chase-run-task.md` into `my-business/chaser/TASK-1-arrivals-and-reminders.md` (C3 to C7). Pick the frequency with the owner: once or twice a day inside their computer-on hours is usually enough (for example `0 9,15 * * 1-5` for 9 AM and 3 PM, Monday to Friday). Check that no "[" placeholder remains.
2. Fill `templates/weekly-summary-task.md` into `my-business/chaser/TASK-2-weekly-summary.md` (C8 plus a short health check), once a week.
3. **Tell the owner first:** "I'm about to schedule 2 tasks: the arrivals check [at 9 AM and 3 PM on weekdays], and the weekly summary on [day]. The check only updates your tracker and writes drafts; nothing is sent without you. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone.
   **Usage:** each check uses some Claude usage, more with many clients and files. If they see limit messages, check once a day.
4. Tell them the 5 things to remember:
   - keep the computer on and the Claude app open in work hours;
   - approve from your phone ("OK all", "OK 1, 3", or your changes), or tap Send on the Gmail draft yourself;
   - answer the To confirm list when it comes (a few words is enough: "2 is fine, 3 wrong month");
   - tell Claude about paper and portal documents ("Maria dropped off her P60", "Tom uploaded everything to the portal");
   - say "add a client", "slower reminders", "pause Tom" or "stop everything" anytime.
5. Mention the 2 bonus automations (season kickoff letters, complete file index) and say you'll offer them after the first weekly summary.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first weekly summary:** offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their season.
- **"Add a client" / "new job for Maria"**: ask the service, deadline, upload route and folder; `add-client`, then `add-items` from that service's checklist; ask which items don't apply; draft the first request for approval.
- **"New service checklist" / "change my tax checklist"**: edit or create `my-business/checklists/<service>.md` with the owner, line by line. Existing clients keep their items unless the owner says to add the new line to them.
- **"Maria sent everything" / "Tom dropped off the P60"** (or any client): mark those items Received with "Checked by: Owner" and the owner's words.
- **"Slower / faster reminders", "max 3"**: change RULES.md and the Start tab (or one client's row). Never more often than every 2 days.
- **"Pause Tom" / "Tom is done for now"**: Paused? = Yes on that client. Un-pausing needs the owner's words.
- **"New round" (next month or next year)**: add a new client row for the new job (don't reuse the old one), so history stays.
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what C7 will now do.
- **"Pause / stop everything"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

# SETUP: how Claude sets up the owner's job progress updates

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the first real progress update approved and the weekly run scheduled**, in about 60 to 75 minutes for a first-timer. The owner only answers questions, clicks Connect and Allow, takes a few photos, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Drive for desktop and Gmail, 2 Photo test, 3 Business brief, 4 Jobs and folders, 5 Job Sheet, 6 First update, 7 Schedule and wrap up**

Use the owner's **language** for talking and each job card's **update language** for client updates. Use their **date style** and **time zone** everywhere (examples in this kit use US, UK and Australian styles; adapt them). Costs appear in updates only if the owner's notes give them, in the owner's currency.

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (**required**) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python packages for the PDF, photo check and Job Sheet | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl pillow reportlab` (add `pillow-heif` only if HEIC photos fail, PHOTO_READING.md) | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl pillow reportlab` |

Python and the 3 packages are needed for the PDF (`tools/make_update_pdf.py`), the photo check (`tools/photo_check.py`) and the Excel Job Sheet. Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your job progress updates. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect Drive and Gmail, I test reading a few of your site photos, I learn your jobs, we write a first update together, then I set up the weekly run). Note their **time zone** and **date style** (ask if unsure; don't assume any country).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. Note the OS, free disk (photos take space: at least 5 GB free is comfortable), whether Google Drive for desktop and Excel are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (search and read mail, create drafts, send; note whether draft creation can **attach a file**, if available);
- a **Google Drive** connector (useful for reading Google Docs notes as text; it does **not** read photos, see PHOTO_READING.md);
- your own **file-reading tool** for local images (needed for the photo test);
- a **scheduled-tasks** tool. **Required** for the weekly run. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake on the update day
Explain: the weekly run only works while the computer is on, awake, and the Claude app is open. If it's off, the run happens when they say "do this week's updates now".
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: keep the lid open and plugged in at the run time (HELP.md, "Laptop lid closed or on battery").
- Ask which **days and hours** the computer is usually on. Save them.

Mark Stage 0 done.

---

## Stage 1: Google Drive for desktop and Gmail (about 10 min)
Read `blocks/P1_job_folders.md` now.

1. **Google Drive for desktop.** If it's missing, explain why it's needed (photos must be real files on this computer for Claude to see them) and, with a yes, show the official download (google.com/drive/download). The owner installs it and signs in with the **same Google account the crew's phones will upload to** (or a shared account the owner controls). Never type the password.
2. **Find the synced path** (Windows: usually `G:\My Drive\`; Mac: `~/Library/CloudStorage/GoogleDrive-<account>/My Drive/`). Save it in setup-status.md.
3. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in with the business account, Allow. They click; you never type the password. If they email clients from another provider, note it (HELP.md, "My business email isn't Gmail").
4. **Optional: connect Google Drive** the same way (for Google Docs site notes, CHANNELS.md).
5. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
6. **Test, read-only:** list the top of the synced Drive folder (folder names only). Search Gmail sent mail for 1 or 2 past client emails the owner points to, so you can learn their tone later. Don't create anything yet.

Mark Stage 1 done.

---

## Stage 2: The 3-photo test (about 10 min)
Read `PHOTO_READING.md` now and follow its test exactly. In short: create `Job Updates/_Test/Photos/` in the synced folder (ask first), the owner takes 3 different real photos on the phone and uploads them with the Google Drive app, you open the local files with your own file-reading tool, describe each one, and run `tools/photo_check.py` on them. The owner confirms you saw what they shot.

Also install the venv packages here (with a yes, commands table above), because the photo check needs Pillow.

Record the route that passed (A, B or C in PHOTO_READING.md) in setup-status.md. **Never skip the test.** If nothing passes, say so honestly and remind them of the 7-day setup guarantee (TERMS.md).

Mark Stage 2 done.

---

## Stage 3: The business brief (about 10 min)
Copy `job-cards/BLANK_business_brief.md` to `my-business/business-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. You can show one of the fictional samples in `samples/` if they want to see a finished brief (say it's a made-up example).

1. "What kind of jobs do you do, and who are your clients?" (homeowners, landlords, property owners abroad, businesses)
2. **Update rhythm:** "Which day should clients get their update?" (default Friday) and "Do you also want an update at big milestones?" (for example demo done, frame up, cabinets in, handover). Default: weekly plus milestones the owner calls out.
3. **Voice:** "Show me 1 or 2 messages you sent a client that you liked" (or read the ones found in Stage 1). Tone, greeting, sign-off, name to sign with.
4. **What a good update says:** default 5 parts: done this week, next week, decisions the client must make, schedule status, a thank-you or sign-off line. Ask if they want anything else (for example a "site access" line for property managers).
5. **Never say or promise:** dates the owner hasn't confirmed, costs or extras not agreed in writing, blame on suppliers or the client, "guaranteed", legal or insurance opinions. Add the owner's own items.
6. **Who needs the owner:** complaints, disputes, money owed, variations not yet priced, safety incidents, damage, anything legal or insurance related. These get **no client draft**, only a note to the owner.
7. **Photo consent:** do crew or clients ever appear in photos? Default rule: faces are left out unless the owner confirms consent for that named person (saved in the job card). Some owners prefer "never any people at all". Ask which.
8. **Delivery:** email with a PDF of photos (default), photos inside the email, or paste for WhatsApp or Messenger clients (CHANNELS.md).

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: Jobs, job cards and folders (about 15 min)
Read `blocks/P1_job_folders.md` and `blocks/P2_read_photos_and_notes.md`.
1. "Which jobs are active right now?" For each job (start with the one most likely to need an update this week):
   - copy `job-cards/BLANK_job_card.md` to `my-business/job-cards/J-<number>.md` and fill it with the owner: client name and how to address them, client email (or "paste" and which app), update language, site area (suburb only), scope in the owner's words, start date, target finish **as the owner gave it to the client**, milestones, open client decisions, people on site, consent records, anything the client is sensitive about;
   - create the job folder in the synced Drive folder (ask first): `Job Updates/J-<number> <short name>/` with subfolders `Photos/`, `Notes/`, `Updates/` and `Not for client/`;
   - if the job uses a Google Doc for notes, create or find it and note its name (CHANNELS.md, route B).
2. **The crew's phones:** explain how to upload into the right job's `Photos/` folder with the Google Drive app (CHANNELS.md, "Getting photos in"). The owner decides who gets access and shares the folder with crew accounts themselves (Claude never changes sharing).
3. **Notes:** agree the note route (tell Claude in the phone app, a Google Doc per job, or both). Default: one line per day or per visit, typed or dictated.
4. Save the jobs list in setup-status.md. Mark Stage 4 done.

---

## Stage 5: The Job Sheet (about 5 min)
Read `blocks/P8_job_sheet.md`.
1. Offer the choice in plain words:
   - **Excel file in the synced Drive folder** (default): `Job Updates/Job_Sheet.xlsx`, copied from `templates/Job_Sheet_TEMPLATE.xlsx`. It opens in the Google Sheets and Drive apps on the phone.
   - **Excel on this computer only**: `my-business/Job_Sheet.xlsx`.
   - **Google Sheets**: only if a tool in this session can create and edit Google Sheets cells (if available).
2. Copy the template (never build a new one from scratch), set "Business name", "Year", "Days between updates" (7 for weekly) and "Update day" on the Start here tab.
3. Add one Jobs row per active job from Stage 4. Add any open client decisions to the Decisions tab.
4. Check the formulas show values after you save (open the file, look at the teal columns). Show them where it is and how to open it on the phone.

Save the sheet location in setup-status.md. Mark Stage 5 done.

---

## Stage 6: The first real update (about 15 min)
1. Copy `templates/update-RULES.md` to `my-business/RULES.md` and fill it from the brief, jobs, photo route and sheet (exact folders, update day, delivery per client, trust level 2, report channel, approval method).
2. Pick 1 real job with photos from the last week (if none, the owner uploads 4 to 8 photos from their camera roll into that job's `Photos/` and gives a one-line note for each recent day).
3. Run blocks P2 to P6 once, by hand, while the owner watches: P2 (read photos and notes), P3 (pick 3 to 6 photos, show why each was picked or left out), P4 (write the update from `templates/update-weekly-TEMPLATE.md`), P5 (build the PDF with `tools/make_update_pdf.py`, save it in `Updates/`, create the Gmail **draft only**), P6 (the REVIEW list).
4. Show the REVIEW, the PDF and the Gmail draft. Ask: "Is this how you'd tell this client? What would you change?" (tone, length, photo choice, wording of any delay). Save every correction in RULES.md ("Approved examples") and the brief. Repeat until they're happy.
5. Practice the approval once, the way they'll do it weekly (they reply "OK 1" from the phone, or open the Gmail draft on the phone and tap Send themselves).
6. Run P7 at **Level 2**: the approved draft stays in Gmail Drafts and **the owner taps Send** (or, for a paste client, copies the text and photos into the app). If they'd rather not send this test update, they can delete the draft themselves (Claude never deletes).
7. Update the Job Sheet (P8): Updates row, Decisions rows.

Mark Stage 6 done.

---

## Stage 7: Schedule and wrap up (about 10 min)
1. Fill `templates/weekly-update-task.md` into `my-business/TASK-1-weekly-updates.md` (P1 to P8). Pick the time with the owner: the afternoon **before** they want to approve (for example Thursday 3 PM so they approve Friday morning), inside their computer-on hours, for example cron `0 15 * * 4`. Check that no "[" placeholder remains.
2. Fill `templates/monthly-task.md` into `my-business/TASK-2-monthly-summary.md` (P9 plus a short health check), on the first work day of each month, for example cron `0 9 1 * *` (if the 1st is a weekend, the owner can say "do the monthly summary now" on Monday).
3. **Tell the owner first:** "I'm about to schedule 2 tasks: the weekly updates on [Thursday at 3 PM], and the monthly summary on the [1st]. They only write drafts, PDFs and your list; nothing is sent without you. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone.
   **Usage:** reading photos uses more Claude usage than text. Picking from up to about 40 new photos per job per week is normal; if they see limit messages, HELP.md, "Usage limits".
4. Tell them the 5 things to remember:
   - drop site photos into the right job's `Photos/` folder from the phone (the Drive app), ideally the same day;
   - add a one-line note when something happens (typed or dictated): what got done, what's next, any delay and why, any decision the client must make;
   - keep the computer on and the Claude app open at the run time;
   - approve from your phone ("OK all", "OK 1, 3", or your changes), or tap Send on the Gmail draft yourself;
   - say "milestone: [job] [what]" for a milestone update, "new job", "job finished" or "stop everything" anytime.
5. Mention the 2 bonus automations (handover pack at the end of a job, client decision reminders) and say you'll offer them after the first 2 weekly runs.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first 2 weekly runs:** offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their pain best.
- **"New job"**: Stage 4 for that job (job card, folders, Jobs row), then tell the crew which folder to use.
- **"Milestone: [job] [what]"**: run P2 to P6 for that job only, with `templates/update-milestone-TEMPLATE.md`. Ask for the owner's one-line note if none exists.
- **"Job finished"**: set Job status Finished in the Job Sheet, stop weekly updates for it, offer the handover pack bonus if it's set up. Never delete the folder.
- **"Change the update day / voice / delivery"**: edit `my-business/business-brief.md`, RULES.md and the TASK file, show the change, update the scheduled task.
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what P7 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

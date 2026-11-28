# SETUP: how Claude sets up the owner's tender and grant finder

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the first real alerts scored, one shortlist approved and the daily check running**, in about 75 minutes for a first-timer. The owner answers questions, subscribes to alerts in their own browser, clicks Connect and Allow, and decides Go or No. They never write instructions.

Order: **0 Computer, 1 Gmail and Calendar, 2 Alert sources, 3 Bidder profile and scoring rules, 4 Proof library, 5 Opportunity sheet, 6 First test run, 7 Schedule and wrap up**

Use the owner's **language** for talking. Use their **currency** and **time zone** everywhere (examples in this kit use US$, £, A$, € and ₱; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (optional, for the sheet and proof library) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python packages for the Excel sheet and reading Word or PDF files | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl python-docx pypdf` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl python-docx pypdf` |

Python and the packages are needed for the Excel route of the sheet (Stage 5) and to read `.docx` and `.pdf` files in the proof library and bid folders. Ask before installing. Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your tender and grant finder. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 4 short lines what will happen: you subscribe to free official alerts, I learn what you bid for, we gather your past material, then I check the alerts every day and shortlist the best fits. Say plainly: "I never submit anything, never sign anything and never make up experience. You stay in charge of every bid." Note their **country or countries**, **time zone** and **currency** (ask; don't assume).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. Any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop and Excel are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (search and read mail);
- a **Google Calendar** connector (create and list events);
- a Google Drive connector, and whether any tool can **create and edit Google Sheets cells** (if available; many setups can only read Sheets);
- a **scheduled-tasks** tool. **Required** for the daily check. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the shortlist reminder reaches their phone);
- browser tools named like `claude-in-chrome`. **Not used on portals** in this kit (see safety_rules.md). Note whether present; that's all.
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake
Explain: the daily check only runs while the computer is on, awake and the Claude app is open. Alerts that arrive while it's off are picked up at the next check; that's fine, because most deadlines are weeks away.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
- Ask which **days and hours** the computer is usually on. Save them. The daily check runs inside those hours.

Mark Stage 0 done.

---

## Stage 1: Gmail and Google Calendar (about 5 min)
Read `blocks/T1_alert_inbox.md` and `blocks/T5_deadline_calendar.md` now.

1. **Which inbox?** "Which email address should the alerts go to?" Gmail or Google Workspace is best. If the owner's usual mail is another provider, they can either subscribe to alerts with a Gmail address, or forward alert emails to Gmail in their provider's own settings (they do it; HELP.md "My email isn't Gmail"). Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in, Allow. They click; you never type the password.
3. **Connect Google Calendar** the same way. Ask which calendar should hold bid deadlines (their main one, or a new calendar called "Bids" that **they** create in Google Calendar).
4. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
5. **Test, read-only:** search the inbox for existing alert emails (words like tender, contract opportunity, notice, grant, funding, saved search, alert). Show what you find (sender and subject only). Many owners have none yet; that's normal.

Save the inbox address and calendar name in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Alert sources (about 15 min)
Read `SOURCES.md` now.
1. Ask: "Which countries, states or regions do you bid in? Tenders, grants, or both?"
2. From SOURCES.md, show **only the sources for their countries**, at most 5 to start: name, what it covers, and one line on how its alerts work. Say clearly: "These are official free services. Please check each web address yourself before signing up; addresses change. I can't sign you up, and I never will."
3. For each source they choose, the **owner** opens the site in their own browser, creates their own account if needed (they type their own details and password), and sets up a saved search or email alert. You guide them in plain words from SOURCES.md, one source at a time. Suggest **broad keywords** first (portals warn that narrow filters miss opportunities); your scoring narrows it later.
4. Note any fee before they pay it (some portals charge for membership or documents). Claude never pays; the owner decides.
5. Ask them to forward or wait for **one alert email** from each source. When it arrives, find it in Gmail and save the **sender address and subject pattern** in RULES.md. If an alert doesn't arrive within a day, HELP.md "No alert emails arriving".
6. Other sources they already get by email (a council newsletter, a foundation's funding list, a trade association bulletin, a paid tender service they already pay for): add them the same way, by sender. Email newsletters are fine; the rule is email in, no scraping.
7. **Manual links:** if a source has no email alerts, the owner can paste a link or notice text to Claude any time ("new tender: [paste]"). It's handled like an alert.

Save the source table in setup-status.md. Mark Stage 2 done.

---

## Stage 3: Bidder profile and scoring rules (about 15 min)
Copy `profiles/BLANK_bidder_profile.md` to `my-business/bidder-profile.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Show one fictional sample from `profiles/` if they want to see a finished one (say it's made up).

1. "What do you do, in one or two sentences, and who are your usual clients or funders?"
2. **Sectors and keywords:** the work they want, in their own words, and the words buyers use (for example "facilities management", "cleaning services", "IT support", "managed services", "community health", "youth programs"). Also the **classification codes** if they know them (CPV in the EU and UK, NAICS in the US, UNSPSC in Australia and elsewhere). Don't guess codes; mark "owner to confirm".
3. **Size:** the smallest and largest contract value or grant amount worth their time, and the most they can deliver (team size, cash flow). Also annual turnover limits they know buyers ask for (owner's own figure).
4. **Location:** where they can deliver (cities, regions, remote), and where they never go.
5. **Deadlines:** the minimum working days they need to prepare a bid (default 10), and busy periods to avoid.
6. **Eligibility:** legal form (company, sole trader, charity, nonprofit), registrations held (only what they tell you), certificates and insurance held with expiry dates, set-aside categories they qualify for (small business, women-owned, veteran, social enterprise; owner's word only), and things they can't meet.
7. **Never bid:** buyers, sectors or contract types they never want (and why, briefly).
8. **Partners:** do they ever bid with a partner or subcontractor? (Note only; no contact is made.)
9. **Capacity:** how many bids or applications can they realistically do a month?

Then copy `templates/scoring-rules.md` to `my-business/scoring-rules.md` and fill it from the profile with the owner: weights for **sector, size, location, deadline and eligibility** (defaults 30, 20, 15, 15, 20), the score guide for each, the **knockout rules** (any one means No-go: required certificate not held, outside eligible area, deadline shorter than minimum prep days, value above capacity, on the never-bid list, legal form not eligible), and the thresholds (default: 70 and above Shortlist, 50 to 69 Maybe, under 50 Skip; top 3 per day on the shortlist). If they like spreadsheets, also fill `templates/Scoring_Rules_Template.xlsx` into `my-business/Scoring_Rules.xlsx`. Read it back as 5 short lines and ask "Is this how you'd judge one yourself?" Mark Stage 3 done.

---

## Stage 4: Proof library (about 15 min, more later)
Read `proof-library/README.md` and `blocks/T7_answer_drafts.md`.
1. Explain: "I can only write answers from things you've really done. Your proof library is a folder with your real past material. The more it holds, the more I can draft. Anything missing, I flag."
2. Ask where to keep it: inside this kit (`my-business/proof-library/`) or a folder in their Google Drive for desktop (so it's backed up). Create the subfolders from the README there, with their OK.
3. Ask them to drop in what they have now (it can grow later): past proposals and applications (won or lost), case studies, a capability statement, company facts, certificates and insurance, policies (quality, health and safety, environment, data protection, safeguarding), CVs or team bios **they have permission to use**, and references **who agreed to be named**.
4. Read what they added (read-only; convert Word or PDF to text in `my-business/proof-library/_index/` only with the packages from the table). Build `my-business/proof-library/_index/PROOF_INDEX.md`: one line per fact you can use (fact, file, date, any expiry), plus a "Known gaps" list (for example "no case study for a contract over US$100,000", "insurance certificate expires in March").
5. Show the index and gaps. Ask "Is everything here true and still current?" Remove anything they say is out of date.

Save the proof library path in setup-status.md. Mark Stage 4 done.

---

## Stage 5: Opportunity sheet (about 5 min)
Read `blocks/T3_opportunity_sheet.md`.
1. Offer the choice in plain words:
   - **Google Sheets** (opens on the phone): if a tool in this session can create and edit Google Sheets cells (if available). Otherwise an Excel file saved in their Google Drive folder through Google Drive for desktop, which also opens in the Google Sheets and Drive apps on the phone.
   - **Excel** on this computer: `my-business/opportunities/Opportunity_Sheet.xlsx` (or in their OneDrive or Drive folder).
2. For the Excel route, ask before installing Python or packages, then copy `templates/Opportunity_Sheet.xlsx` and set the weights on its **Weights** tab to match `my-business/scoring-rules.md`. Write a small helper, `my-business/sheet_tool.py` (openpyxl, run with the kit's `.venv`), that adds a row and updates a row by Opp # without touching formula columns or the owner's edits; test it once on a copy.
3. If they already keep a bid tracker, **back it up first** (copy with the date in the name), then map its columns to ours. Never overwrite their data.
4. Show where it is and how to open it on the phone.

Save the sheet location in setup-status.md. Mark Stage 5 done.

---

## Stage 6: First test run (about 10 min)
1. Copy `templates/finder-RULES.md` to `my-business/RULES.md` and fill it (alert senders, search rules, scoring file, sheet path, calendar, proof library path, bid folders, trust levels, report channel, decision method).
2. Use real alert emails from Stage 2 (or, if none have arrived yet, ask the owner to paste 2 or 3 notices they've seen; mark them "pasted"). Run T1 to T4 once, by hand, while the owner watches: find and read alerts, score each, log in the sheet, write the shortlist REVIEW.
3. Show the shortlist. Ask: "Would you have picked the same ones? What did I score wrong?" Adjust the scoring rules, keywords or knockouts and re-score until it matches their judgment. Save each correction in the scoring rules' change log.
4. Practice the decision once ("Go 1", "No 2", "Maybe 3: open the link and send me the documents").
5. For one Go (or a past opportunity as practice): T5 (propose the deadline and question-deadline events; create them only after the owner's OK), T6 (checklist from the documents the owner saved in the bid folder), and T7 (draft one answer section from the proof library, with sources and gap flags). Show the draft and ask: "Is every fact true?"

Mark Stage 6 done.

---

## Stage 7: Schedule and wrap up (about 5 min)
1. Fill `templates/finder-run-task.md` into `my-business/TASK-1-daily-finder.md` (T1 to T6). Pick the time with the owner: once a day (or twice on busy days) inside their computer-on hours, for example cron `0 9 * * 1-5` for 9 AM on weekdays. Check that no "[" placeholder remains.
2. Fill `templates/weekly-digest-task.md` into `my-business/TASK-2-weekly-digest.md` (T8 plus a short health check), once a week.
3. **Tell the owner first:** "I'm about to schedule 2 tasks: the daily finder at [9 AM on weekdays] and the weekly digest on [day]. They only read your alerts and write to your sheet, your bid folders and your shortlist. Nothing is submitted and nothing is sent to anyone. Claude may ask you to approve this. Please click Allow." Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone. If scheduling is blocked: HELP.md, "Scheduling was blocked".
   **Usage:** each run uses some Claude usage, more when many alerts arrive or when drafting long answers. If they see limit messages, draft answers on request instead of in the daily run.
4. Tell them the 5 things to remember:
   - keep the computer on and the Claude app open on work days;
   - decide from your phone ("Go 1", "No 2", "Maybe 3");
   - for a Go, open the link yourself and save the tender or grant documents into the bid folder I name;
   - keep adding real material to your proof library; every gap you fill makes the next draft better;
   - **you** read every page, fill the declarations and submit in the portal yourself.
5. Mention the 2 bonus automations (capability statement from your proof library, result debrief and lessons) and say you'll offer them after the first week.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first full week** (7 days of finder runs in the log): offer the 2 bonuses in `bonus/`, one at a time.
- **"Add a portal / country"**: SOURCES.md for that place, the owner subscribes, then add the sender to RULES.md and test with one alert.
- **"Change my scoring"**: edit `my-business/scoring-rules.md` (and the Weights tab), re-score the last 10 opportunities, show what changed.
- **"Draft answers for #12"**: T6 and T7 for that opportunity (documents must be in its bid folder).
- **"I won / lost / submitted #12"**: update the sheet; offer the debrief bonus if set up.
- **"New proof"**: add the file to the proof library and update PROOF_INDEX.md; check whether it closes any open gaps.
- **"Level up"**: follow safety_rules.md, "Moving up". Confirm in plain words what changes.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

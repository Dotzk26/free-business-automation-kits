# SETUP: how Claude sets up the owner's team playbook

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the first real SOP approved, one onboarding plan drafted and the staff task list scheduled**, in about 60 minutes for a first-timer. The owner only answers questions, explains one task, clicks Connect or Allow, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Playbook home, 2 Inputs and sharing, 3 Team profile, 4 First SOP, 5 First onboarding plan, 6 Task list, review and wrap up**

Use the owner's **language** for talking and the team profile's **staff language(s)** for documents. Use their **time zone** and **date format** everywhere (examples in this kit use several countries; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Word present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"` | `ls "/Applications/Microsoft Word.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python packages for Word and Excel files | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install python-docx openpyxl` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install python-docx openpyxl` |

Python and the two packages are only needed for the **Word file route** (Stage 1). The Markdown route needs no installs. Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your team playbook. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we pick where your playbook lives, I learn about your team, you explain one real task and I turn it into a guide, checklist and quiz, then I set up your staff task list and the 90-day check). Note their **time zone** (ask if unsure; don't assume any country).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. This kit is light: any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop and Word are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Google Drive** connector (reading Docs and files the owner points to), and whether any tool can **create or edit Google Docs** (if available; many setups can only read);
- a **Google Calendar** connector (optional, for new-hire check-in events);
- a **scheduled-tasks** tool. **Required** for the staff task list and the 90-day review. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone);
- browser tools named like `claude-in-chrome` (not needed for this kit; never used on a schedule).
Record what's present. Don't connect or install anything yet.

### 0.4 Computer-on times
Explain: the scheduled task list and the monthly review only run while the computer is on, awake, and the Claude app is open. Ask **when** the computer is usually on (for example weekday evenings). The staff task list for tomorrow is best drafted in the evening, so the owner can approve it before the shift.
- Show where to change sleep if needed (they click; you never change system settings): Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep. Mac: System Settings, Battery (or Energy), Options.
- Laptops: HELP.md, "Laptop lid closed or on battery".

Mark Stage 0 done.

---

## Stage 1: The playbook's home (about 10 min)
Read `INPUTS_AND_SHARING.md`, section "Where the playbook lives".

1. **Where?** Offer the choice in plain words:
   - **Google Drive folder** (recommended if Google Drive for desktop is installed): a folder named `Team Playbook` inside their synced Drive folder. Opens in the Drive app on their phone, and they can share it with staff themselves.
   - **Folder on this computer:** `my-business/playbook/` (or any folder they choose, for example in OneDrive).
   If they want Drive but Google Drive for desktop isn't installed: explain it's Google's free app (official download from Google), ask before they install it, and they sign in themselves.
2. **Which file type?**
   - **Word files (.docx):** open in Word, Google Docs and the Drive app on the phone. Needs Python and two small packages (ask before installing; the table above). Claude writes a small helper `my-business/doc_tool.py` once.
   - **Google Docs directly:** only if a tool in this session can create Google Docs (if available).
   - **Markdown files (.md):** no installs, open in any text app and preview in the Drive app. Plainer to look at.
3. **Create the folder structure** (ask first):
   - `Team Playbook/SOPs/` (one SOP per task, each with its checklist and quiz)
   - `Team Playbook/Onboarding/` (one plan per role, plus one per new hire)
   - `Team Playbook/Task lists/` (daily or weekly lists)
   - `Team Playbook/Staff copies/` (approved files only; the folder the owner may share with staff, P8)
   - `Team Playbook/Archive/` (retired versions; nothing is ever deleted)
   - `Team Playbook/Playbook Index.xlsx` (Word route) or `Playbook Index.md` (Markdown route), columns from `templates/playbook-index-columns.md`.
4. If they already have staff docs (a manual, a Google Doc, photos of laminated sheets), **don't move or change them.** Note where they are; Stage 4 reads them.

Save the playbook path, file type and index location in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Inputs and sharing (about 5 min)
Read `INPUTS_AND_SHARING.md` in full now.
1. "How would you like to explain tasks to me?" Go through the options one by one and test the one they pick:
   - **Typing** in this chat.
   - **Talking:** the Claude app's voice dictation if their app has it (if available), Windows dictation (Windows key + H), Mac dictation (press the dictation key or Fn twice), or a voice memo on the phone, transcribed by the phone, then pasted.
   - **Photos:** phone photos of the task, equipment or an existing laminated sheet, saved into `my-business/inbox/` (or a Drive folder Claude can read).
   - **Existing notes and documents:** files they drop in `my-business/inbox/`, or Google Docs they point to by name (Drive connector).
2. "How do staff get documents today?" (group chat, printed on the wall, a shared folder, email). Set the sharing route from `INPUTS_AND_SHARING.md`, section "How staff get approved copies". **The owner always shares or sends.** Claude never messages staff.
3. **Approval method:** how they want to approve (reply "OK 1, 3" in the Claude app, on the computer or phone; or open the file and say "approved").

Save the input and sharing choices in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The team profile (about 10 min)
Copy `team-profiles/BLANK_team_profile.md` to `my-business/team-profile.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form. You can show one of the fictional samples in `team-profiles/` if they want to see a finished profile (say it's a made-up example).

1. "What does your business do, and how many people work with you?"
2. **Roles:** "What roles do you have?" (for example server, cook, dishwasher; cleaner, team lead; cashier, stock). For each: shifts, who they report to.
3. **Top tasks:** "Which 5 to 10 tasks do new staff get wrong most, or ask you about again and again?" Write them as the playbook backlog, most painful first.
4. **Staff languages:** "Which language(s) do your staff read best?" (one, or bilingual documents). Note reading level: "short sentences, simple words" by default.
5. **Tone:** friendly and direct by default. Words they use for things (the "pass", "the van", "the back room").
6. **Safety sources:** "Do you have your own safety rules or official sheets?" (food safety plan, chemical safety data sheets, equipment manuals, first aid steps). Note where they are. Claude copies safety steps only from these.
7. **Never write:** things that must never appear in staff documents (codes, supplier prices, personal phone numbers, anything else).
8. **Who decides:** who approves documents (the owner, or a manager they name). Only those people's written OK counts.
9. **Recurring work:** daily and weekly duties per role, and what changes day to day (bookings, deliveries, events, jobs list). This feeds the task list (P6).

Read the profile back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: The first SOP (about 15 min)
Read `blocks/P1_capture_task.md`, `P2_write_sop.md`, `P3_checklist_and_quiz.md` and `P4_index_and_approval.md`.
1. Copy `templates/playbook-RULES.md` to `my-business/playbook-RULES.md` and fill it from the profile and Stages 1 and 2 (paths, file type, languages, approvers, trust level 2, review cycle 90 days, report channel).
2. Pick the **most painful task** from the backlog. Ask the owner to explain it the way they would to a new hire on day one, using their chosen input. Ask 3 to 6 short follow-up questions (P1) until every step is clear.
3. Run P2 and P3: write the SOP, the checklist and 3 to 5 quiz questions with answers. Mark any missing fact "[owner to confirm]". Safety steps only from the owner's sources.
4. Show it (P4: REVIEW item, the file in the playbook folder). Ask: "Is this how you do it? What would you change?" Save every correction in the SOP and in RULES.md ("Writing notes"). Repeat until they say it's right.
5. On "approved": set status Approved, version 1.0, last reviewed today, next review in 90 days, in the index.
6. If they want, do a second task now. Otherwise the rest of the backlog waits for later chats ("let's do the next task").

Mark Stage 4 done.

---

## Stage 5: The first onboarding plan (about 10 min)
Read `blocks/P5_onboarding_plan.md` and `templates/onboarding-plan-template.md`.
1. "Which role do you hire for most often?"
2. Build the role plan: Day 1, Days 2 to 7, Week 2, Weeks 3 and 4, Day 30 check-in. Link only approved SOPs; tasks without an SOP yet are listed as "shown by [trainer], SOP coming".
3. Ask about the owner's own Day 1 basics (where to park, uniform, breaks, who to ask) and paperwork reminders ("owner handles contract and tax forms"; Claude never writes those).
4. Show it, take corrections, mark Approved.
5. **Calendar check-ins (optional):** if a Calendar connector is present and the owner wants it, explain that for each new hire Claude can add check-in reminders for the owner (Day 1, Day 7, Day 30), only after the owner approves the exact dates. Don't create any now unless a real new hire is starting.

Mark Stage 5 done.

---

## Stage 6: Task list, 90-day review and wrap up (about 10 min)
1. Read `blocks/P6_staff_task_list.md`. Agree: daily or weekly, for which roles, drafted when (for example 7 PM the evening before), what it reads (recurring duties from the profile, the owner's notes in `my-business/inbox/tomorrow.md`, calendar events if connected). Draft tomorrow's list once by hand and get the owner's corrections.
2. Fill `templates/staff-list-task.md` into `my-business/TASK-1-staff-task-list.md`. Fill `templates/monthly-review-task.md` into `my-business/TASK-2-monthly-review.md` (P7 still-true check plus a short health check, once a month). Check that no "[" placeholder remains.
3. **Tell the owner first:** "I'm about to schedule 2 tasks: your staff task list [every evening at 7 PM, Sunday to Thursday], and the monthly playbook check on [the first Monday]. They only write drafts and your REVIEW list; nothing reaches your staff without you. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone, inside their computer-on hours.
   **Usage:** each run uses some Claude usage. If they see limit messages, switch the task list to weekly.
4. Tell them the 5 things to remember:
   - keep the computer on and the Claude app open when the task list is drafted;
   - add notes for tomorrow anytime ("tomorrow: delivery at 10, Mia off sick");
   - approve with "OK" (or your changes), then send the list to your team yourself;
   - say "new task: ..." to add an SOP, or "new hire: name, role, start date" for a 30-day plan;
   - say "stop everything" anytime.
5. Mention the 2 bonuses (Hiring Helper, Ask the Playbook) and say you'll offer them after the first week.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **"Next task" / "new task: ..."**: P1 to P4 for that task. Suggest the next one from the backlog.
- **"New hire: [first name], [role], [start date]"**: P5, a personal copy of the role plan with dates, plus optional calendar check-ins after approval.
- **"New role"**: add it to the team profile, then a role plan (P5).
- **"Translate this SOP"**: write the staff-language version, mark it "translation, check before use", and ask the owner or a fluent staff member to check it, especially safety steps.
- **"Change the task list"**: edit the recurring duties in the team profile and RULES.md; test with one draft.
- **"Is this still true?" early**: run P7 for one SOP now.
- **After the first full week**: offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their pain best.
- **"Level up sharing"**: follow safety_rules.md, "Moving up". Confirm in plain words what P8 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

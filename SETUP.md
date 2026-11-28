# SETUP: how Claude sets up the owner's business autopilot

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to the **first automation running and proven**, in about 60–90 minutes for a first-timer. The owner only answers questions and clicks Allow/Connect. They never write instructions.

Order: **0 Computer → 1 Interview → 2 Operations map & choice → 3 Connect only what's needed → 4 Build & test → 5 Wrap up**

Use the owner's **language** and **currency** everywhere (examples in this kit are in Taglish/₱ or English/$; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize`; memory health: `memory_pressure` (use the "free percentage"; macOS always shows little "free" memory, so judge by pressure, not free GB) |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Chrome present | `Test-Path "C:\Program Files\Google\Chrome\Application\chrome.exe"` | `ls "/Applications/Google Chrome.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` or `git` (on a fresh Mac both pop up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (~5–10 min). It provides both Python 3 and Git |
| Python | `python --version` | `python3 --version` (never `python`; only after Command Line Tools are present) |
| Git | `git --version` | `git --version` (only after Command Line Tools are present) |
| Node | `node --version` | `node --version` |
| ffmpeg | `ffmpeg -version` | `ffmpeg -version` |
| Package manager | `winget --version` (if missing: HELP.md → winget) | `brew --version` (if missing, use official installers from each tool's website instead; don't install Homebrew without asking) |
| Python packages | create once: `python -m venv "<kit>\my-business\.venv"`, then use `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl` |

Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to help you automate your business. First, which language do you prefer?
1. English (default)
2. Filipino / Taglish
3. Another language (just type it)"
No answer → English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we check your computer → I learn your business → I build your first automation and we test it together). Note their **timezone** and **currency** (ask if unsure; don't assume the Philippines).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command** and judge by the text printed, not the exit code (e.g. ffmpeg prints its version to the error stream, so a combined Windows PowerShell check can show "exit code 255" even though everything is fine). Set the **computer profile** in setup-status.md (see safety_rules.md → "Keep the computer healthy"): Normal (8 GB or more), Light (4 to under 8 GB), Very light (under 4 GB). Also save the kit folder's full path. Tell the owner the result in plain words. If memory is tight, suggest closing heavy apps before continuing.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- browser tools named like `claude-in-chrome` → the Chrome extension is connected;
- tools for Gmail, Google Calendar, Google Drive, Outlook, Slack, HubSpot, etc. → those connectors are on;
- a scheduled-tasks tool → automations can be scheduled. **Required.** If missing: HELP.md → "No scheduled tasks tool";
- a push-notification tool → reports can reach their phone.
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake at task times
Explain: automations only run while the computer is on, awake, and the Claude app is open.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings → System → Power & battery → Screen and sleep. Windows 10: Settings → System → Power & sleep. "When plugged in, PC goes to sleep after" → Never or a long time.
  - Mac: System Settings → Battery (or Energy) → options → prevent automatic sleeping when plugged in.
  - Laptops: keep the lid open and plugged in at task times (HELP.md → "Laptop lid closed or on battery").
- If the Claude app has a "keep computer awake" option, point them to it.
- Ask which **days and hours** the computer is usually on (weekends too). Save them; you'll schedule only inside those hours. Every task also **catches up** on days it missed (it reads from its last successful run in log.md).
- **Laptop often closed or unplugged?** (A MacBook always sleeps with the lid closed.) Set up the **"run it now" habit**: when they open the laptop, they say "run my automations now" (or press Run now on the task), and each task catches up. Schedule tasks at times the laptop is usually open (e.g. 9 AM, 1 PM).

Mark Stage 0 done.

---

## Stage 1: Get to know the business (about 15–20 min)
Copy `templates/my-operations.md` to `my-business/my-operations.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form.

1. "What's your business, and who are your customers?" (what they sell, where, how big)
2. "Is it just you, or do you have a team, staff or VAs?" (roles, not names)
3. **The week walkthrough.** "Walk me through a typical Monday, from when you wake up." Then: "What do you do every week but not every day?" and "What happens at the end of each month?" Keep asking "and then?" until the week is covered.
4. For each task, fill in only what's missing: how often, how long, which app/website/file, who does it now, what goes wrong.
5. **Things they want but don't do yet** ("I should be doing outreach / posting daily / following up"). Add them as tasks with the time they'd *want* to spend.
6. "Which of these do you hate doing most?" and "Is there any part of the business I should never touch, ever?" (save as their never-do list; it overrides everything except safety_rules.md)
7. Which apps they use for: messages (Messenger, Viber, WhatsApp, IG, email), selling (Shopee, Lazada, Shopify, TikTok Shop, Etsy, website, Airbnb…), customers/CRM (HubSpot, a sheet, notebook), money (GCash, bank, Stripe/PayPal, Excel/Sheets, accounting app), schedules (Google Calendar, Calendly, paper, booking app), files and notes (Drive/Docs, Notion, Dropbox, phone photos, paper). **Where does key info live?** (e.g. client notes, price list, product list). Clarify what "never touch X" means in practice (e.g. "don't touch Stripe" = no logging in to Stripe; reading Stripe's payment emails is OK?).
8. **Reports:** "How do you want to get reports: phone notification, email, or calendar?" Get the exact email address or calendar if not phone.
   - If phone: ask them to install the **Claude** mobile app (same account) and allow notifications. If you have a push-notification tool, send one test ("Hello from your Business Autopilot 👋") and ask if it arrived. If you don't have one, or it doesn't arrive: HELP.md → "No phone notifications" and use email-to-self or a calendar event instead.

Read the operations list back as a short summary and ask "Did we miss anything?"

---

## Stage 2: Operations map + choice (about 5 min)
Score every task in `my-operations.md`:

| Check | Points |
|---|---|
| **Time**: minutes per week (monthly tasks: monthly minutes ÷ 4.3; wanted-but-not-done tasks: the time they want to spend) | minutes ÷ 10, max 30 |
| **Repeats** | many times a day 10 · daily 10 · several a week 8 · weekly 6 · monthly 4 |
| **Digital**: happens fully on a computer/phone? | yes 10 · partly 4 · **no → can't automate (skip)** |
| **Pattern**: could a new staff do it from written steps? | yes 10 · mostly 5 · **no → can't automate yet (skip)** |
| **Reachable** in principle (use the best available route if several) | connector exists 10 · website 7 · export/drop folder 5 · nothing 0 (see HELP.md → "Viber, WhatsApp, SMS and paper"; suggest a small process change) |
| **Risk**: judged by **what Claude would actually do at the starting level** | only reads/prepares for the owner to check, including drafts the owner sends themselves (computes payroll, drafts quotes or client emails, researches leads) **0** · Claude itself sends/posts to customers, staff or prospects after approval **−15** · acts on money, legal or final prices by itself **not allowed: assist only** |

Recommend the **top 3** (skip anything with a "skip"). For each: one line on what it would do, which block (`blocks/` 1–8), estimated time saved per week, starting trust level, and which apps it needs.
- **Agencies, freelancers, B2B services:** if finding clients is a big pain, include **Block 7: Cold outreach**.
- **Lots of repeat customer questions:** include **Block 8: Customer FAQ & quick replies** (platform auto-replies first).
- **Video:** if they make reels/TikToks/YouTube, mention the **bonus AI Video Editor** for later.

**Main systems (always show these, next to the top 3):** the kit creator runs these every day, and each has a ready-made guide in `systems/`. Name each one in a single line and let the owner pick any of them as an automation:
1. **Finance log book and customer tracker** (`systems/01_finance_logbook.md`): a shared log book staff fill in from their phone, no bank connection, nightly money report.
2. **Content 4x from your own winners** (`systems/02_content_4x.md`): studies the posts that already went viral on their page and makes every new post in that format, about 4x more posts per day.
3. **Ads helper** (`systems/03_ads_helper.md`): builds ad drafts and checks results; the owner publishes and sets the budget.
4. **Business consultant** (`systems/04_business_consultant.md`): one business knowledge file Claude reads, so it can give advice based on the real numbers and plans.
5. **Creator outreach** (`systems/05_creator_outreach.md`): finds fitting content creators, drafts outreach and follow-ups, tracks replies.

The score is advice: **the owner may choose any task**, inside or outside the top 3. Their biggest pain wins. Default suggestion: the lowest-risk task that saves the most time.
"Assist only" examples: payroll = Claude computes hours and pay for the owner to check; the owner pays. Quotes = Claude drafts from the owner's written price list; custom jobs are flagged for the owner to price.

---

## Stage 3: Connect only what the chosen automations need (about 10 min)
For each app the chosen automation(s) need, pick the safest route, in this order:
1. **Built-in Claude connector** (Gmail, Google Calendar, Google Drive, Outlook, Slack, HubSpot, Notion, etc.). Tell them: "In the Claude app: Settings → Connectors → [app] → Connect, then click Allow." New tools often appear only in a **new chat**; if so, tell them to open a new chat in this folder and say "set me up" (setup-status.md lets you continue). Test with a harmless read (list today's events, count unread emails). Note: a connector is linked to **one account**; connect the account the automation should use (e.g. a separate outreach inbox).
2. **Claude in Chrome**, in their own logged-in browser (FB Page/Messenger, Shopee/Lazada Seller Center, Airbnb, HubSpot if no connector, bank export pages). If Chrome or the extension is missing:
   - Chrome missing: ask, then Windows `winget install -e --id Google.Chrome` (they click Yes on the admin prompt); Mac: give them https://www.google.com/chrome/.
   - Explain a **Chrome profile** in one sentence (HELP.md → "Chrome profile") and have them use the one with their business logins.
   - "Open the Chrome Web Store (chromewebstore.google.com), search **Claude**, pick the one by **Anthropic**, click **Add to Chrome**, and sign in with your Claude account." (If the Claude app shows a direct "Connect Chrome" option, use that.) Only the official Anthropic extension.
   - Test: open https://example.com in a new tab, read the title, close the tab. If it fails: HELP.md → "Chrome extension not connecting".
   - They log in to each site themselves. Open one page of each site and read something harmless, then close the tabs.
3. **Drop folder**: create `my-business/inbox/<source>/` for exports, receipts, screenshots. Files from the phone: HELP.md → "Getting phone files to the computer".

Install helper tools only when the automation needs them (see the commands table; Python packages go in the kit's own `.venv`). Record each connection and test in setup-status.md.

---

## Stage 4: Build and test the automation (about 15 min each)
1. Read the matching file in `blocks/`. Use its question list for the details you still need; don't re-ask what you know.
2. Create `my-business/automations/<NN-short-name>/` with:
   - `RULES.md` from `templates/automation-RULES.md`: fill every field, including exact places (email address, sheet name + link, page URLs, folder paths), report channel, trust level, never-do items, usage estimate.
   - any tracker it needs (the owner's existing one if they have it, after a backup; or a new Google Sheet, an `.xlsx` with openpyxl, or a `.csv` on Light/Very light computers). **Check the Google route works** before relying on it: if the connected Drive tools can't edit the Sheet, edit it in Chrome (owner's logged-in account) or keep a local `.xlsx`/`.csv` and tell the owner;
   - `log.md` (header only);
   - `TASK.md` from `templates/task-prompt.md`, filled for THIS business. If it needs more than one schedule (e.g. "send at 9 AM" and "check replies at 3 PM"), make `TASK-1-<what>.md`, `TASK-2-<what>.md`. **Check that no "[" or "…" placeholder remains.**
3. **Test run now, while they watch**, using their real data (in DRY RUN: fictional data from `my-business/test-data/`). Run at the starting trust level (report or drafts only). Show the result. Ask "Is this right? What would you change?" Fix RULES.md/TASK.md and repeat until they're happy.
4. **Tell the owner first:** "I'm about to schedule '[title]' to run [when]. It will [one line]. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md → "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text: cron in their local timezone, inside their computer-on days/hours (several times a day: one cron like `0 9,13,17 * * 1-5`). Clear titles like "Daily 6 AM brief". Tell them when it runs next.
   **Usage:** on Claude Pro, keep to about 2–4 light automations a day (briefs, trackers, drafts) and avoid hourly checks; video editing and many frequent tasks need Max. If they hit limits, lower the frequency first.
5. Mark it "Live (Level N)" in `my-operations.md` and setup-status.md.

Then offer automation #2 and #3 now (same steps) or later.

---

## Stage 5: Wrap up and grow
1. **Bonus:** if they make videos and the computer profile is Normal, offer the AI Video Editor (`bonus/BONUS_video_editor.md`). Otherwise remind them they can say "set up the video editor" later.
2. Create the **weekly check-in** from `templates/weekly-checkin-task.md` in `my-business/automations/00-weekly-checkin/TASK.md`, scheduled once a week at a time the computer is on.
3. Tell them the 4 things to remember: keep the computer on and the Claude app open at task times · reports arrive by [their channel] · say "add an automation" anytime · say "level up [automation]" when they trust it to do more.
4. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **"Add an automation"**: re-read `my-operations.md`, ask what changed, re-score, recommend, then Stages 3–4.
- **"Set up [a main system]"** (finance log book, content 4x, ads helper, business consultant, creator outreach): follow its guide in `systems/`, then Stages 3–4. Offer any main system they haven't set up yet.
- **"Change [automation]"**: edit its RULES.md and TASK file(s), update the scheduled task with the new text, test once, confirm.
- **"Level up [automation]"**: follow safety_rules.md → "Moving up". Confirm in plain words what it will now do on its own.
- **"Set up the video editor"**: `bonus/BONUS_video_editor.md`.
- **"Pause/stop [automation]"**: disable its scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: read its log.md and HELP.md, fix, test once.

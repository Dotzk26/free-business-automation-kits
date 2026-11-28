# SETUP: how Claude sets up the owner's quotes and proposals

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the first real quote approved and the quote check running**, in about 60 to 75 minutes for a first-timer. The owner only answers questions, points to their documents, clicks Connect and Allow, and approves quotes. They never write instructions.

Order: **0 Computer, 1 Gmail and Drive, 2 Request channels, 3 Price book, 4 Business brief, 5 Templates and quote tracker, 6 First test quote, 7 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **client language** for quotes and emails. Use their **currency**, **tax wording** and **time zone** everywhere (examples in this kit use US$, £ and A$; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (optional, for files on the phone) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Word or LibreOffice present (optional, for PDF export) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"`; `Test-Path "C:\Program Files\LibreOffice\program\soffice.exe"` | `ls "/Applications/Microsoft Word.app"`; `ls /Applications/LibreOffice.app` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python packages for quote files and the Excel tracker | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install python-docx openpyxl pypdf` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install python-docx openpyxl pypdf` |

Python and the packages are needed to fill the Word templates, read a .docx or PDF price list stored on this computer, and keep an Excel tracker. Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your quotes and proposals. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your Gmail and Drive, I read your price list and a few past quotes, we draft a real quote together, then I set up the regular check). Note their **time zone**, **currency** and whether they add **tax** to quotes (just the wording and rate they already use; never advise on tax).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. Note the OS, free disk, whether Google Drive for desktop, Word or LibreOffice and Python are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (tools to search and read mail, create drafts, send; note whether drafts can carry **attachments**, if available);
- a **Google Drive** connector (search and read Docs, Sheets and PDFs; note whether any tool can **create or edit Google Docs or Sheets**, if available; many setups can only read);
- a **scheduled-tasks** tool. **Required** for the regular quote check. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone);
- browser tools named like `claude-in-chrome` (rarely needed, see CHANNELS.md).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake in work hours
Explain: the quote check only runs while the computer is on, awake, and the Claude app is open. Requests that arrive while it's off are picked up at the next check.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: keep the lid open and plugged in during work hours (HELP.md, "Laptop lid closed or on battery").
- Ask which **days and hours** the computer is usually on. Save them.

### 0.5 Helper tools (ask first)
Say: "To fill your quote templates and read Word or PDF files on this computer, I need Python and 3 small free packages. May I install them?" Only after a yes, install from the table (official sources only) into `my-business/.venv`. If they say no: quotes can still be drafted as text in the REVIEW and in Gmail; mark the template route "off" in setup-status.md.

Mark Stage 0 done.

---

## Stage 1: Gmail and Google Drive (about 10 min)
Read `blocks/Q1_request_inbox.md` now.

1. **Which inbox?** "Which email address do clients write to for quotes?" If it's Gmail or Google Workspace: good. If not, explain **forwarding** (they set it up in their provider's settings; HELP.md "My business email isn't Gmail"). Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in with the business Google account, Allow. They click; you never type the password.
3. **Connect Google Drive** the same way (needed if the price list, terms or past proposals are in Drive; optional if everything is on this computer).
4. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
5. **Test, read-only:** search the inbox for the last 30 days of likely requests ("quote", "estimate", "price", "proposal", "how much", "budget", form notifications, quote site emails). Show 3 to 5 subject lines (first names only) and ask "Are these quote requests?" Don't create anything yet.

Save the inbox address in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Request channels (about 5 min)
Read `CHANNELS.md` now.
1. "Where do quote requests come in?" Go through the list one by one: email, website form, quote or marketplace sites (and whether they email notifications), Messenger, Instagram, WhatsApp, SMS, phone calls, site visits or walk-throughs.
2. For each, set the route from CHANNELS.md and tell the owner in one line what they do and what Claude does:
   - **Email and forms:** fully covered. Claude finds them in Gmail.
   - **Quote and marketplace emails:** Claude logs and drafts; if the site requires replies inside its own app, the owner pastes the quote there.
   - **Messenger, Instagram, WhatsApp, SMS, calls, site visits:** the **paste route**. The owner pastes the message or types their notes ("new quote: Dana, bathroom refit, 2.4 by 1.8 m, wants walk-in shower, budget about 15k"), Claude drafts, the owner sends.
3. **Site visit notes:** ask how they capture job details today (notes app, voice memo transcript, photos, a paper form). Photos can be dropped into `my-business/quotes/inbox/` on this computer; Claude can look at photos placed there directly, but the Drive connector only reads text, so photos in Drive must be synced locally first (HELP.md, "Claude can't see my photos").

Save the channel table in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The price book (about 15 min)
Read `blocks/Q2_price_book.md` and `templates/price-book-layout.md` now. This is the most important stage: **the price book is the only place prices come from.**

1. "Where is your price list?" Accept any of: a **Google Doc** or PDF in Drive (read with the Drive connector), a **.docx or PDF on this computer** (read with python-docx or pypdf from `my-business/.venv`, or open the PDF directly), a spreadsheet, or notes they paste. If it's in their head, interview them item by item (Q2, "No written price list").
2. Also ask for: **packages** (bundles and what each includes), **add-ons**, **minimum job or minimum fee**, **call-out or travel fees**, **deposit and payment terms wording**, **how long a quote is valid**, **tax wording and rate** (only what they already use), and **their own terms** (a terms document, the terms page of a past proposal, or none).
3. **Past proposals:** ask for 2 or 3 recent quotes or proposals they were happy with (Google Doc, .docx or PDF). Read them for **structure, wording and how they describe work**, not for prices: a price in an old proposal only counts if the owner confirms it's still current.
4. Build `my-business/price-book.md` from these sources using the layout: every item with its price, unit, what's included, "starts at" or fixed, and the **source** (file name and date). List anything unclear at the bottom as "Questions for the owner" and ask them one at a time.
5. Read the whole price book back as a short summary ("12 items, 3 packages, 4 add-ons, deposit 30%, quotes valid 30 days, your own terms from Terms_2026.docx"). Ask: "Is anything missing or out of date?" Save the date.

Never "fill in" a price from the internet, from a sample brief, or from what seems normal. Mark Stage 3 done.

---

## Stage 4: The business brief (about 10 min)
Copy `business-briefs/BLANK_business_brief.md` to `my-business/business-brief.md` and fill it as you go. **One question at a time**, conversational. You can show one of the fictional samples if they want to see a finished brief (say it's a made-up example).

1. "What do you quote for, and who usually asks?"
2. "Which areas or kinds of jobs do you never take?"
3. **Quote or proposal?** "When do you send a short quote, and when a longer proposal?" (for example: under a set amount or a standard job = quote; custom, multi-stage or agency retainers = proposal).
4. **Must-know questions:** "What do you always need to know before you can price a job?" (sizes, dates, location, number of guests or hours, materials, access, deadlines). These drive the flags in Q3.
5. **Voice:** greeting, sign-off, name and title to sign with; show 1 or 2 past quote emails they liked.
6. **Check-in:** default one check-in **5 days** after the quote is sent; ask what suits them (any number of days), and the hours emails may go out.
7. **Needs owner:** which requests Claude should never quote alone (jobs over an amount, commercial or government tenders, insurance work, anything needing a site visit first, complaints, legal questions). These become "Needs owner" with a summary, no quote.
8. **Never promise:** fixed dates without the owner, guaranteed results, "best/cheapest", discounts not in the price book, permits or approvals they don't handle.
9. **Files I can attach:** portfolio PDF, insurance certificate, brochure (link or file path); nothing else gets attached.

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 4 done.

---

## Stage 5: Templates and the quote tracker (about 10 min)
Read `blocks/Q4_quote_drafts.md`, `blocks/Q7_quote_tracker.md`, `templates/template-fields.md` and `templates/tracker-columns.md`.

1. **Their own template first.** If the owner already has a quote or proposal layout they like (a .docx or Google Doc), copy it into `my-business/templates/` and map its parts to the fields in `template-fields.md`. Otherwise copy `templates/quote_template.docx` and `templates/proposal_template.docx` into `my-business/templates/` and put in their business name, contact line and logo (if they give you an image file).
2. **Terms block:** paste their own terms word for word into the template's terms section. If they have none, ask if they want the sample terms from `templates/sample-terms-NOT-LEGAL-ADVICE.md` as a starting point; if yes, keep the heading **"TEMPLATE, NOT LEGAL ADVICE"** on it until they tell you a professional has checked their own version. Note their answer in the brief.
3. **Where finished quotes go:** `my-business/quotes/<quote number>/` on this computer, or inside their Google Drive folder (Google Drive for desktop) so they open on the phone. Native Google Docs only if a tool here can create them (if available).
4. **PDF:** if Word or LibreOffice is present, Claude can export a PDF copy (ask first, HELP.md "Make a PDF"). Otherwise the owner opens the .docx and uses Save as PDF, or sends the .docx.
5. **Quote tracker:** offer Google Sheets (only if a tool here can edit cells, if available) or an Excel file `my-business/quotes/quotes.xlsx` (in their Drive folder if they want it on the phone). Create it with the columns in the template, a Status dropdown and frozen headers. If they already track quotes somewhere, **back it up first** and map the columns. Never overwrite their data.
6. Add the real requests found in Stage 1 (after the owner said which are real), first names only.

Save the template paths and tracker location in setup-status.md. Mark Stage 5 done.

---

## Stage 6: The first test quote (about 15 min)
1. Copy `templates/quote-RULES.md` to `my-business/quotes/RULES.md` and fill it from the brief, price book, channels and tracker (exact inbox, search rules, price book path, template paths, quote folder, check-in days, send hours, trust level 2, report channel, approval method).
2. Pick 1 or 2 real recent requests (from Stage 1, or ask the owner to paste one). Run blocks Q1 to Q5 once, by hand, while the owner watches: Q1 (find and log), Q3 (line items and flags), Q4 (the quote file and the email draft), Q7 (tracker row), Q5 (REVIEW).
3. Open the quote together. Ask: "Is this how you'd price and word it? What would you change?" Check every line against the price book out loud. Save every correction in the price book, RULES.md ("Approved examples") or the brief. Repeat until they're happy.
4. Practice the approval once, the way they'll do it daily (reply "OK 1" from the phone, or open the Gmail draft, attach the file if needed, and tap Send themselves).
5. Run Q6 at **Level 2**: the approved email stays in Gmail Drafts and **the owner taps Send**. If the request is old and already answered, they can delete that draft themselves (Claude never deletes).
6. Show Q8 on one quote that already went quiet: draft the check-in, do not send.

Mark Stage 6 done.

---

## Stage 7: Schedule and wrap up (about 10 min)
1. Fill `templates/quote-check-task.md` into `my-business/quotes/TASK-1-quote-check.md` (Q1 to Q8). Pick the frequency with the owner: every 2 hours, or 3 times a day, only inside their computer-on hours (for example `0 9,13,17 * * 1-5` for 9 AM, 1 PM and 5 PM on weekdays). Check that no "[" placeholder remains.
2. Fill `templates/weekly-check-task.md` into `my-business/quotes/TASK-2-weekly-check.md` (Q9 plus a short health check), once a week.
3. **Tell the owner first:** "I'm about to schedule 2 tasks: the quote check [at 9 AM, 1 PM and 5 PM on weekdays], and the weekly report on [day]. The quote check only writes quote drafts and your list; nothing is sent without you. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone.
   **Usage:** each check uses some Claude usage, more when many requests arrive. If they see limit messages, check less often.
4. Tell them the 5 things to remember:
   - keep the computer on and the Claude app open in work hours;
   - check every quote before you approve it, especially prices and quantities ("OK 1", "OK 1 but remove line 4", or tap Send on the Gmail draft yourself);
   - paste Messenger, Instagram, WhatsApp requests and site visit notes to Claude ("new quote: ...");
   - when a client accepts or declines, tell Claude ("Q-0012 accepted", "Dana went with someone else") so the tracker updates and the check-in stops; Claude also reads replies in Gmail;
   - when your prices change, say "new price list" and point to the file.
5. Mention the 2 bonus automations (a welcome email and checklist after a client says yes, and change order drafts for extra work during a job) and say you'll offer them after the first week.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first full week** (7 days of quote checks in the log): offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their pain best.
- **"New price list / prices changed"**: Q2 "Updating the price book": read the new source, show what changed line by line, get a yes, save the new date. Open quotes keep the prices they were sent with.
- **"Quote this for me"** (in chat): run Q1 to Q5 for that one request now.
- **"Add a package / change my terms / change my template"**: edit the price book, brief or `my-business/templates/`, show the change, test with one quote.
- **"Slower or faster check-ins"**: change the check-in days in RULES.md (never more than one check-in per quote).
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what Q6 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

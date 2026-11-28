# SETUP: how Claude sets up the organization's donor thank-yous and receipts

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-org/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the first real thank-yous approved and the gift check running**, in about 60 to 90 minutes for a first-timer. The owner only answers questions, downloads their own exports, clicks Connect and Allow, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Gmail and approvers, 2 Gift sources, 3 Org brief, 4 Receipt template, 5 Donor sheet and first batch, 6 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **letter language** for letters to donors. Use their **currency**, **date style** and **time zone** everywhere (examples in this kit use US$, £ and A$; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (recommended, so donor files stay in the org's Drive) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python packages for the sheet and letters | create once: `python -m venv "<kit>\my-org\.venv"`, then `"<kit>\my-org\.venv\Scripts\python" -m pip install openpyxl python-docx` | `python3 -m venv "<kit>/my-org/.venv"`, then `"<kit>/my-org/.venv/bin/python" -m pip install openpyxl python-docx` |

Python and openpyxl are needed to read exports and keep the Excel donor sheet; python-docx only if the org wants printable Word letters (for receipts by post). Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your donor thank-yous and receipts. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your Gmail, I learn where your gifts are recorded and how your organization sounds, we set up your receipt letter from your own template, then we thank a few real donors together). Note their **country**, **time zone** and **currency** (ask; don't assume any country). The country matters for receipt wording later, but you never decide what the rules are.

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. Any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop and Excel are present, and save the kit folder's full path. Tell the owner the result in plain words.

**Where donor data lives:** recommend that the kit folder (or at least `my-org/`) sits inside the **organization's** Google Drive folder (Google Drive for desktop), signed in with the organization's account, not a volunteer's personal one. Then donor records stay with the organization when volunteers change. If they can't, keep it on this computer and suggest a backup routine (HELP.md, "Where should donor files live?").

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (tools to search and read mail, create drafts, send);
- a Google Drive connector, and whether any tool can **create and edit Google Sheets cells** (if available; many setups can only read Sheets);
- a **scheduled-tasks** tool. **Required** for the regular gift check. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches the approver's phone, if the approver is the owner).
Record what's present. Don't connect or install anything yet.

### 0.4 When the computer is on
Explain: the gift check only runs while the computer is on, awake, and the Claude app is open. Gifts don't need an answer within the hour, so a check once a day (or 2 or 3 times a week) is plenty.
- Ask which **days and hours** the computer is usually on. Save them. The checks run inside those hours.
- If it's a laptop that's often closed, the "check my gifts now" habit works fine (HELP.md, "Laptop lid closed or on battery").
- Show where sleep settings are only if needed (they click; you never change system settings).

Mark Stage 0 done.

---

## Stage 1: Gmail and approvers (about 10 min)
Read `blocks/D5_review_and_approval.md` and `blocks/D6_send_after_approval.md` now.

1. **Which email sends thank-yous?** "Which email address should thank-you letters come from?" Gmail or Google Workspace: good. Another provider: drafts can still be written; see HELP.md, "Our email isn't Gmail". Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in with the organization's Google account, Allow. They click; you never type the password.
3. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
4. **Approvers:** "Who approves every email before it goes out? You, your treasurer, a board member?" One or two named people. Explain the two ways to approve (D5): reply "OK all" / "OK 1, 3" to Claude, or open Gmail Drafts and tap Send. If the approver isn't the owner (for example a board member who doesn't use this computer), the simplest route is: Claude writes drafts, the approver opens Gmail Drafts in the shared organization account, or the owner forwards the REVIEW file and types the approver's reply back in ("Ellen says OK 1 to 4"). Save who approves and how.
5. **Test, read-only:** search the inbox for the last 30 days of donation notifications (PayPal, Stripe, the giving platform, "donation", "gift", "receipt"). Show 3 to 5 subject lines (first names only) and ask "Are these real gifts?" Don't create anything yet.

Save the sending address and approvers in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Gift sources (about 10 min)
Read `SOURCES.md` now.
1. "Where are your gifts recorded?" Go through the list one by one: PayPal, Stripe, a giving or fundraising platform, bank transfers, an existing spreadsheet, cash (plate, events, envelopes), cheques or checks, in-kind gifts (goods).
2. For each source, set the route from SOURCES.md and tell the owner in one line what they do and what Claude does:
   - **Exports** (PayPal, Stripe, platforms, bank): the owner downloads a CSV or Excel file themselves, signed in, and drops it into `my-org/imports/inbox/`. Claude reads it, maps the columns once, and logs new gifts.
   - **Gmail notifications:** if the platform emails each gift to the organization's Gmail, Claude can log gifts from those emails between exports, from the exact sender addresses saved in RULES.md. The export stays the source of truth.
   - **Cash, cheques, in-kind, events:** the paste route. The owner types one line ("gift: Maria Lopez, 50, cheque 1182, building fund") or a short list into the chat or `my-org/imports/paste-gifts.md`.
3. **First export:** ask the owner to download one recent export (the last 1 to 3 months) from their main source and drop it in `my-org/imports/inbox/`. Read it read-only and show what you found: number of gifts, date range, total, and which columns you'll use. **Ignore** card numbers, bank account numbers and any column you don't need (SOURCES.md, "Columns Claude never copies").

Save the source table in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The org brief (about 15 min)
Copy `org-briefs/BLANK_org_brief.md` to `my-org/org-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form. You can show one of the fictional samples in `org-briefs/` if they want to see a finished brief (say it's a made-up example).

1. "In one or two sentences, what does your organization do, and for whom?"
2. **Funds and campaigns:** the names donors give to (general, building fund, vet fund, uniforms, a winter appeal), and a one-line description of each.
3. **Impact facts:** "What can you honestly tell a donor their gift helps with?" Collect 5 to 10 **real** facts in the owner's words, each with a date ("This year we rehomed 41 dogs", "Our food pantry is open every Saturday"). Rule: only these facts appear in letters; no invented numbers; facts older than 12 months are flagged for a refresh.
4. **Voice:** "Show me a thank-you you sent that you liked" (or describe the tone). Greeting style, sign-off, who signs (name and role), letter language.
5. **Timing:** "Within how many days should a donor be thanked?" Default 2 days (48 hours). Save it; it goes in the donor sheet too.
6. **Special gifts:** gifts that need a personal touch from a person, not a draft: gifts above an amount ("we call anyone who gives over 1,000"), gifts in memory or in honor of someone (default: Claude drafts, the approver checks the names carefully), gifts with conditions, gifts from businesses or sponsors (sponsorship is often not a gift; flag it), anonymous gifts (no letter).
7. **Monthly donors:** thank the first monthly gift, then no thank-you for each repeat gift (default), and include them in the year-end statement.
8. **Lapsed donors:** after how many months with no gift is someone "lapsed"? (default 12). One gentle note per lapse, no pressure (D8). Ask if they want it at all.
9. **Never say:** things they never claim ("every penny goes to..." unless true and in the brief), never pressure, never guilt. Always add the defaults: no invented numbers, no tax claims outside the approved template, no urgency that isn't real.

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: The receipt template (about 15 min)
Read `RECEIPTS.md` and `blocks/D4_receipt_letters.md` now.
1. "Do you already have a receipt or acknowledgment letter you send donors?" If yes: ask them to paste it or drop the file in `my-org/`. Save it as `my-org/receipt-template.md` with placeholders in [brackets] for the gift details. Keep their wording exactly.
2. If no: start from `letter-templates/02_acknowledgment_receipt_letter.md`. Show `letter-templates/RECEIPT_EXAMPLES_adapt_to_your_country.md` only as ideas. Be clear: **"I can't tell you what your receipt must say. Rules differ by country and by type of organization. Please check this with your accountant (or your tax office's guidance for charities) before we use it."**
3. **Threshold:** ask whether they send a formal receipt letter for every gift, or only above an amount (their rule, from their accountant). Gifts below it are covered by the year-end statement. Save it in RULES.md and the donor sheet (START sheet, "Formal receipt letter for single gifts of at least").
4. **Approval of wording:** write in RULES.md: "Receipt wording approved by [name, role] on [date]". **Until that line is filled, D4 and D7 draft no receipts or statements**; thank-yous can still go out. If the owner says "it's fine, use it", ask who checked it and record that; if nobody did, record "owner's decision, not checked by an accountant" and remind them once.
5. **Receipt numbers:** if their rules use numbered receipts, ask for the format and the next number. Save in RULES.md.
6. **How receipts go out:** email (Gmail draft) or post (a printable letter file in `my-org/letters/`, Word if python-docx is installed, otherwise text to paste on letterhead). Signature: who signs, and whether they sign printed letters by hand.

Mark Stage 4 done.

---

## Stage 5: The donor sheet and the first batch (about 20 min)
Read `blocks/D1_donation_import.md`, `blocks/D2_donor_sheet.md`, `blocks/D3_thank_you_drafts.md` and `templates/donor-sheet-columns.md`.
1. **Sheet route**, in plain words:
   - **Excel file in the organization's Google Drive folder** (recommended): copy `templates/Donor_Sheet_TEMPLATE.xlsx` to the Drive folder as `donors.xlsx`. It opens in the Google Sheets and Drive apps on the phone.
   - **Google Sheets** if a tool in this session can create and edit Google Sheets cells (if available).
   - **Excel on this computer:** `my-org/donors/donors.xlsx`.
   Ask before installing Python or openpyxl (the table above). Fill the START sheet (organization, currency, approvers, thank-you days, receipt threshold, lapsed months).
2. If they already keep a donor list, **back it up first** (copy with the date in the name), then ask which columns map to ours. Never overwrite their data. Bring over only the columns the kit needs (minimum data).
3. Copy `templates/donor-RULES.md` to `my-org/donors/RULES.md` and fill it from the brief, sources, receipt decisions and sheet (exact paths, sender addresses, column maps, thank-you days, approvers, trust level 2, report channel).
4. Run D1 and D2 on the export from Stage 2: log the gifts and donors. Show the owner the sheet: number of gifts, donors, total, any "ID not in DONORS" or possible duplicates. Ask them to open it on the phone.
5. Pick 3 real recent gifts and run D3, D4 (only if the receipt wording is approved) and D5 by hand while the owner watches. Create the drafts in Gmail as **drafts only** (not sent). Show the REVIEW and one draft. Ask: "Is this how you'd thank them? What would you change?" (tone, length, impact fact, signer). Save every correction in RULES.md ("Approved examples") and the brief. Repeat until they're happy.
6. Practice the approval once, the way the approver will do it (reply "OK 1", or open the Gmail draft and tap Send themselves).
7. Run D6 at **Level 2**: the approved draft stays in Gmail Drafts and **the approver taps Send**. Claude fills "Thank-you sent" in the sheet after it sees the email in Sent.

Mark Stage 5 done.

---

## Stage 6: Schedule and wrap up (about 10 min)
1. Fill `templates/gift-check-task.md` into `my-org/donors/TASK-1-gift-check.md` (D1 to D6). Pick the frequency with the owner: once a day on work days, or 2 or 3 times a week, inside their computer-on hours (for example `0 10 * * 1-5` for 10 AM Monday to Friday). It must run often enough to meet their thank-you days (2 days: at least every other day). Check that no "[" placeholder remains.
2. Fill `templates/monthly-task.md` into `my-org/donors/TASK-2-monthly.md` (D8 lapsed notes, D9 monthly summary, a short health check), on the first work day of each month.
3. **Tell the owner first:** "I'm about to schedule 2 tasks: the gift check [every weekday at 10 AM], and the monthly summary [on the 1st]. They only log gifts, write drafts and your list; nothing is sent without approval and no money is touched. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone, inside their computer-on hours.
   **Usage:** each check uses some Claude usage, more with big exports. If they see limit messages, check less often.
4. **Year-end statements (D7):** note the month they want them (default January, for the year just ended; or the month after their financial year ends). Add a reminder line to RULES.md; the monthly task offers to run D7 in that month. Don't schedule D7 on its own.
5. Tell them the 5 things to remember:
   - drop your latest export in the imports folder (weekly is a good habit), or tell Claude about cash and cheques ("gift: ...");
   - the approver approves every email ("OK all", "OK 1, 3", or changes), or taps Send on the Gmail draft;
   - when a donor says "no more emails", tell Claude ("Margaret: no contact") and it's done at once;
   - keep your impact facts fresh ("new fact: we rehomed 52 dogs this year");
   - say "stop everything" anytime.
6. Mention the 2 bonus automations (campaign wrap-up thanks, giving anniversary notes) and say you'll offer them after the first month.
7. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first full month** (one monthly summary in the log): offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits best.
- **"Add a new source / new export format"**: SOURCES.md for that source, map the columns once with the owner, test on one file, update RULES.md and the TASK file.
- **"Change the thank-you wording / voice / signer / impact facts"**: edit `my-org/org-brief.md` and RULES.md, show the change, test with one draft.
- **"New receipt wording" or "our accountant changed something"**: replace `my-org/receipt-template.md`, update the "approved by" line with the new name and date, test one letter.
- **"New approver"**: update RULES.md and setup-status.md; confirm how they will approve.
- **"Do the year-end statements"**: run D7 (only with approved statement wording).
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what D6 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

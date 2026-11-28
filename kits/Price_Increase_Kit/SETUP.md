# SETUP: how Claude sets up the owner's price increase

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **new prices chosen by the owner, a full price review sheet, the first real notices approved, and the daily reply check running**, in about 75 to 90 minutes for a first-timer. The owner only answers questions, exports a file, decides the prices, clicks Connect and Allow, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Gmail, 2 Price list and client list, 3 Business brief, 4 Choose the new prices, 5 Segments, notice terms and dates, 6 Sheet, FAQ, replies and website text, 7 First test batch, 8 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **client email language** for drafts. Use their **currency**, **date format** and **time zone** everywhere (examples in this kit use US$, £ and A$; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (optional, for the sheet) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python package for the sheet | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl` |

Python and openpyxl are needed to read export files and to fill the sheet template (Stages 2 and 6). Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to help you raise your prices calmly. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 4 short lines what will happen (we load your price list and clients, I show you the numbers and **you** choose the new prices, I work out everyone's dates and draft kind notices with you, then I watch the replies and remind you of anything that needs you). Add one line: "Nothing goes out without your OK, and I never change a price anywhere myself." Note their **country**, **time zone**, **currency** and **date format** (day/month or month/day; ask, don't assume).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. Note the OS, free disk, whether Google Drive for desktop, Excel and Python are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (search and read mail, create drafts, send);
- a **Google Calendar** connector (optional: only to put the owner's own key dates and next year's review in their calendar, after their OK);
- a Google Drive connector, and whether any tool can **create and edit Google Sheets cells** (if available; many setups can only read Sheets);
- a **scheduled-tasks** tool. **Required** for the daily reply check and the reminders. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone);
- browser tools named like `claude-in-chrome` (not needed for this kit's regular runs).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake in work hours
Explain: the checks only run while the computer is on, awake, and the Claude app is open. A missed check runs at the next chance.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: HELP.md, "Laptop lid closed or on battery".
- Ask which **days and hours** the computer is usually on. Save them.

Mark Stage 0 done.

---

## Stage 1: Gmail (about 5 min)
Read `blocks/P6_notice_drafts.md` and `blocks/P9_send_after_approval.md` now.

1. **Which email?** "Which email address do you send invoices and client emails from?" If it's Gmail or Google Workspace: good. If not, HELP.md "My business email isn't Gmail". Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in, Allow. They click; you never type the password.
3. **Google Calendar (optional):** only if they'd like the change date, the reminder week and next year's price review in their own calendar. Connect it the same way. Claude creates an event only after the owner's OK for that exact event.
4. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
5. **Test, read-only:** search Gmail for one recent email to a client (an invoice or a booking confirmation) and show the subject line, first name only. Don't create anything yet.

Save the email address (and calendar, if used) in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Price list and client list (about 15 min)
Read `PRICE_DATA.md` and `blocks/P1_price_and_client_import.md` now.

1. **The price list:** "Where is your current price list?" Offer the routes in plain words: an export of products and services from their invoicing, booking or field service app; their own spreadsheet; their website price page (they paste the text or save the page; Claude doesn't log in anywhere); or a typed list. Save it into `my-business/price-data/`.
2. **The client list:** "Where is your list of current clients?" Same routes: an export of clients (and, if they can, recurring invoices, memberships or subscriptions, which show what each client pays and how often), their own sheet, or a typed list. Save it into `my-business/price-data/`.
3. **Back up first:** never edit their original files. Copy each to `my-business/price-data/originals/` with the date in the name, and work from the copy.
4. **Read them (P1):** find the columns. For prices: item or service, unit (per visit, per month, per hour), price. For clients: name, company, email, what they buy, what they pay now, how often, and since when. Show the owner what you found: number of items, number of clients, how many have no email, how many pay a rate that isn't on today's list, how many have no start date.
5. **Current clients only:** "Is everyone on this list a current client?" Take out anyone who stopped, quotes that never became work, and leads. Ask about anyone who must never get an email from you (they prefer the phone, family and friends, a complaint in progress).
6. **Client since:** if the export has no start date, ask whether the first invoice date can stand in for it, or leave it blank and mark those clients "Missing info" for the owner.

Save the sources, counts and exclusions in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The business brief (about 15 min)
Copy `business-briefs/BLANK_business_brief.md` to `my-business/business-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. You can show one of the fictional samples in `business-briefs/` if they want to see a finished brief (say it's a made-up example).

1. **Why now, in their own words:** "If a client asks why prices are changing, what's the honest answer?" (for example: costs have gone up, better products, more training, no change for 2 years). Only reasons the owner gives. Never invent one.
2. **What stays the same:** "Is anything not changing?" (same team, same service, same booking, prices for some items held). Good news for the notice.
3. **Contracts and agreements:** "Do any clients have a contract, service agreement, engagement letter, membership or prepaid package?" If yes: what notice do they promise (in days), and how must it be given (email, letter)? Note them per client or per group. Say: "I'll use the notice terms you give me. Please check the contracts themselves; I can't give legal advice."
4. **Default notice:** "For clients without a contract, how much notice do you want to give?" (default 30 days; many owners pick 30 to 60).
5. **Voice:** "Show me 2 or 3 emails to clients you liked." Tone, greeting, sign-off, name to sign with. "Should the notice sound warm and personal, or short and businesslike?"
6. **Thank-you line:** something true the owner wants to say to long-term clients ("you've been with us since our first year").
7. **What clients can do:** options the owner is happy to offer if someone pushes back (a smaller package, less frequent visits, a different plan, pausing). Only options the owner names. No discounts unless the owner names them, with an end date.
8. **Never say:** no apologising for charging fairly unless that's their style; no "lock in now" pressure; no claims about competitors' prices; no "best/cheapest". Plus their own items.
9. **Who needs the owner:** replies Claude must never answer alone (cancellations, anger, complaints, contract questions, anything about money owed, hardship). These become "Needs owner" with a 2-line summary, no draft.

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: Choose the new prices (about 15 min)
Read `blocks/P3_price_choice_and_margin.md` now.

1. **Say the rule first:** "You choose every new price. I'll show you the numbers from your own list, and a margin check if you'd like to add what each item costs you. I won't suggest a price."
2. **Costs (optional):** "Would you like a margin check? Then tell me roughly what each item costs you per unit (time, products, travel, fees)." Their own estimate is fine. Skip if they don't track costs.
3. **Target margin (optional):** "Is there a margin you aim for?" (for example 40%). If not, the check just shows the margin before and after.
4. **Show the numbers** for each item, in a small table: current price, what an increase % the owner names would give (if they ask "what would 5% and 10% look like?", show both), the change per unit, the margin now and at that price. Round only the way the owner says ("to the nearest dollar", "end in 5").
5. **The owner says each new price.** Write exactly what they say into the price plan. Items they're not changing keep their current price (say so in the plan).
6. **Clients on old rates:** list clients who pay something different from today's list price. For each: "What should [first name]'s new rate be?" The owner decides (the same step up, the new list price, or their own number). Never assume.
7. **Dates:** "When should the new prices start (the change date)? And when would you like the notices to go out?" Check the gap against the default notice and the contract terms from Stage 3 and say plainly: "With 30 days notice, notices going out on 15 December means the new prices can start on 14 January at the earliest. Clients with 60-day contracts would start on 13 February." The owner decides.
8. Save everything in `my-business/price-plan.md` (from `templates/PRICE_PLAN-template.md`) and read it back: "These are your prices and dates. OK?"

Mark Stage 4 done only after the owner says OK to the price plan.

---

## Stage 5: Segments, notice terms and dates (about 10 min)
Read `NOTICE_RULES.md`, `blocks/P4_client_segments.md` and `blocks/P5_notice_dates.md` now.

1. **Groups in plain words:** long-term (default: 24 months or more), recent (fewer than 6 months), standard (in between), VIP (only clients the owner names), grandfathered (clients who keep today's price until an end date the owner picks). Ask if the month limits suit them.
2. **VIPs:** "Anyone who should get a special note or a smaller step?" Only the owner's choice. You may list the clients who pay the most per month from the data to help them think, but never mark anyone VIP yourself.
3. **Grandfathering (optional):** "Would you like anyone to keep today's price for a while?" If yes: who, and until which date. The new price starts the day after.
4. **Leave out:** anyone the owner will handle personally, or whose price isn't changing, is "Leave out" (no notice drafted).
5. **Contract notice days:** put the days from Stage 3 on each client who has them.
6. **Go through `NOTICE_RULES.md`** in plain words: what every notice includes, how grandfathering and notice periods work in the sheet, and the note: "This is not legal advice. Please check your contracts and your local consumer rules, especially for memberships, subscriptions, prepaid packages and any business that needs a licence." The owner confirms they've checked, or marks clients "Check first" until they have.
7. **Show each client's dates** from the sheet rules: when the notice goes, when their new price starts, when the reminder would be drafted. Point out anyone whose start date moved later because of a contract or grandfathering.

Save the segment limits, VIPs, grandfathered clients and contract terms in setup-status.md and the price plan. Mark Stage 5 done.

---

## Stage 6: Sheet, FAQ, replies and website text (about 15 min)
Read `blocks/P2_price_review_sheet.md`, `templates/price-sheet-columns.md` and `blocks/P7_faq_replies_website.md`.
1. **Where the sheet lives:** offer the choice in plain words:
   - **Excel file in their Google Drive folder** (opens on the phone in the Drive and Sheets apps) through Google Drive for desktop;
   - **Excel on this computer:** `my-business/price-review/Price_Review.xlsx` (or in OneDrive);
   - **Google Sheets** only if a tool in this session can create and edit Google Sheets cells (if available). Keep the same columns and formulas.
2. Ask before installing Python or openpyxl (the table above). Copy `templates/Price_Review_TEMPLATE.xlsx` to the chosen place as `Price_Review.xlsx`. Never write over an existing file.
3. Fill the **Start** tab (business name, client email language, currency, planned notice date, change date, default notice days, reminder days, segment limits, target margin), the **Prices** tab (items, units, current prices, costs, and the New price column **only with the prices in the owner's approved price plan**), and the **Clients** tab (one row per client and item: first name, company or last initial, email, item, units per month, current rate, client since, segment override, grandfather until, per-client new rate, contract notice days, Do not email).
4. Open it with the owner (or show the Summary): how many clients in each group and status, money per month now and if everyone stays (a rough guide from their own numbers, not a forecast), any "Needs new rate" or "Missing info" rows. Spot-check 3 clients they know: "Marcus pays 140 per visit and the new rate is 150 from 1 February. Right?"
5. **FAQ, replies and website text (P7):** draft `my-business/faq.md`, `my-business/reply-templates.md` and `my-business/website-price-text.md` from the brief and `message-templates/`. Show each and adjust until the owner is happy. The website text is for the owner to paste; Claude never edits their website.

Save the sheet location in setup-status.md. Mark Stage 6 done.

---

## Stage 7: The first test batch (about 15 min)
1. Copy `templates/price-RULES.md` to `my-business/price-review/RULES.md` and fill it from the brief, the price plan, the notice terms and the sheet (sheet path, dates, send hours, daily limit, trust level 2, report channel, approval method).
2. Pick 3 clients from different groups (for example one long-term, one recent, one grandfathered or VIP). Run P6 and P8 once, by hand, while the owner watches. Create the drafts in Gmail as **drafts only** (not sent).
3. Show the REVIEW and one draft in Gmail. Ask: "Is this how you'd say it? What would you change?" (tone, length, thank-you line, the reason, dates, sign-off). Check each draft's old price, new price and start date against the sheet out loud. Save every correction in RULES.md ("Approved examples") and the brief. Repeat until they're happy.
4. Practice the approval once, the way they'll do it every day (they reply "OK 1" from the phone, or open the Gmail draft on the phone and tap Send themselves).
5. Run P9 at **Level 2**: the approved draft stays in Gmail Drafts and **the owner taps Send**. Claude logs "Notice sent" in the sheet at the next check, after seeing it in Gmail Sent.
6. **The rest of the notices:** ask how they'd like them: all drafted now for one big REVIEW, or in batches over the next days (spread by the daily limit, default 30). Either way, every notice is approved by the owner.
7. Show the "tell in person" list and script for clients with no email or "Do not email" (`message-templates/10_tell_in_person_script.md`).
8. Show P10 on one example: how "OK", a question, pushback and "I'd like to cancel" are logged and answered (fictional examples). Do not send.

Mark Stage 7 done.

---

## Stage 8: Schedule and wrap up (about 10 min)
1. Fill `templates/daily-reply-check-task.md` into `my-business/price-review/TASK-1-daily-check.md` (approvals, remaining notices, replies, reminders, REVIEW). Default: work days at 9 AM and 3 PM in their time zone (cron `0 9,15 * * 1-5`), inside their computer-on hours, from now until 14 days after the last client's new price starts.
2. Fill `templates/change-day-wrapup-task.md` into `my-business/price-review/TASK-2-change-day-wrapup.md` (the wrap-up report). Schedule it once, the morning after the change date (and Claude adds a second short wrap-up for any clients whose new price starts later, such as contracts or grandfathering, inside the daily check).
3. Check that no "[" placeholder remains in any TASK file.
4. **Tell the owner first:** "I'm about to schedule 2 tasks: a reply check on [work days at 9 AM and 3 PM] until [date], and a wrap-up report on [the morning after the change date]. They only write drafts, your sheet and your list; nothing is sent without you, and I never change a price anywhere. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone.
   **Usage:** each run uses some Claude usage. If they see limit messages, run the reply check once a day.
5. **Their own price updates (a checklist, they do it):** list where their prices live (invoicing or accounting app, booking page, website, payment links, quote templates, menus or printed price lists) and save it in the price plan. On each client's start date, the owner changes the price in their own systems. Claude reminds them in the REVIEW; Claude never changes it.
6. Tell them the 5 things to remember:
   - keep the computer on and the Claude app open in work hours;
   - approve from your phone ("OK all", "OK 1, 3", or your changes), or tap Send on the Gmail draft yourself;
   - tell Claude about phone or in-person talks ("told Grace today", "Dana stays", "Ben cancelled");
   - you change the prices in your own invoicing, booking and website; Claude only reminds you;
   - say "how are we doing?", "pause" or "stop everything" anytime.
7. Mention the 2 bonus automations (a yearly price review, and a thank-you note after the change) and say you'll offer them at the wrap-up.
8. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **At the change day wrap-up:** offer the 2 bonuses in `bonus/`, one at a time.
- **"Add a client" / "new export"**: P1 and P2. Add the client with their rate and dates. Existing clients only.
- **"[Client]'s new rate is [amount]" / "keep [client] on the old price until [date]" / "leave [client] out"**: update the Clients row (per-client new rate, grandfather until, or segment override). If their notice already went out, ask whether a short correction is needed; draft it for the owner's OK.
- **"Change a price"** (before notices go out): update the price plan and the Prices tab, show which clients change, confirm. **After notices went out:** stop. Explain that clients were already told a price; ask the owner how they want to handle it and draft any correction for their OK. Never change a price that was already sent without the owner's clear decision.
- **"Move the change date"**: update the Start tab and the price plan, show every client's new dates, and draft a short update for clients already told, for the owner's OK.
- **"Change my FAQ / replies / website text"**: edit the files, show the change.
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what P9 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

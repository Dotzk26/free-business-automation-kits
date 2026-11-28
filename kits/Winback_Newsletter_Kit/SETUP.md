# SETUP: how Claude sets up the owner's win-back emails and newsletter

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the first win-back emails and the first newsletter approved, and the monthly tasks scheduled**, in about 60 to 75 minutes for a first-timer. The owner only answers questions, does one export, clicks Connect and Allow, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Customer list, 2 Consent and do-not-email, 3 Business brief, 4 Email tool and send route, 5 Segments and win-back test, 6 Newsletter folder and first newsletter, 7 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **email language** for emails to customers. Use their **currency**, **date format** and **time zone** everywhere (examples in this kit use A$, US$ and £; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (for the material folder and photos) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python package for Excel exports and the customer file | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl` |

Python is needed to read customer lists reliably (a list can have thousands of rows). CSV files need only Python itself; Excel files (.xlsx) also need openpyxl. Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your win-back emails and monthly newsletter. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we bring in your customer list, I learn your business and your offers, we draft win-back emails and your first newsletter together, then I set up the monthly routine). Note their **time zone**, **currency** and **country** (ask; don't assume any country). The country matters for the email rules in CONSENT.md.

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. This kit is light: any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop and Excel are present, whether Python is present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (only needed for the Gmail small-batch route, for reading "unsubscribe" replies, and for test emails to the owner);
- a **Google Drive** connector (reads text from Docs, Sheets and PDFs; it skips images when reading Drive files), and whether Google Drive for desktop syncs a folder to this computer (then Claude can open photos directly);
- a **scheduled-tasks** tool. **Required** for the monthly routine. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone);
- any connector for their newsletter app (if available on their account). This kit's steps are written for the copy and paste route; a connector is optional and is never used to send.
Record what's present. Don't connect or install anything yet.

### 0.4 When the computer is on
Explain: the monthly tasks only run while the computer is on, awake, and the Claude app is open. A missed run is picked up when the computer wakes, or the owner says "do my newsletter now".
- Show where to change sleep if they want (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep.
  - Mac: System Settings, Battery (or Energy), Options.
- Ask which **days and hours** the computer is usually on. Save them. Tasks run inside those hours.

Mark Stage 0 done.

---

## Stage 1: The customer list (about 10 min)
Read `SOURCES.md` and `blocks/W1_customer_list.md` now.

1. "Where do you keep your customers' details?" (shop platform, booking app, till or POS system, loyalty app, a Google Sheet or Excel file, a notebook). Find their tool in SOURCES.md and say in one line how the export usually works there. Menus change, so if it isn't where you expect, help them look (their tool's help page, "export customers"). **The owner does the export.** Claude never logs into their shop, booking or till system.
2. Ask them to save the export (CSV or Excel) into `my-business/customers/exports/` (or a synced Drive folder), with the date in the name if possible.
3. **Marketplace check:** if the list comes from a marketplace (Etsy, Amazon, eBay, Shopee, Lazada and similar), stop and explain SOURCES.md, "Marketplace buyers": many marketplaces only allow buyer contact details to be used for the order itself, so those buyers aren't emailed unless they joined the owner's own list.
4. Ask before installing Python or openpyxl (the table above), then read the file with a small script (W1): count rows, show the column names, and map them to the kit's columns (`templates/customer-columns.md`): first name, email, first visit or order, last visit or order, number of visits or orders, total spent (optional), what they usually buy (optional), marketing consent, source.
5. Show a summary with **no personal details beyond first names**: "1,240 rows, 1,105 with an email, last visit dates from 2023-02 to 2026-11, a 'marketing consent' column found." Ask: "Does this look right?"
6. Save the cleaned working file as `my-business/customers/customers.csv` (or `.xlsx` if they prefer to open it in Excel). **Keep the original export untouched** (never edit or delete it).

Save the source, export path and column map in setup-status.md and RULES.md. Mark Stage 1 done.

---

## Stage 2: Consent and the do-not-email list (about 10 min)
Read `CONSENT.md` and `blocks/W2_consent_and_optouts.md` now.

1. Explain in 3 plain lines: we only email people who said yes to your emails, or existing customers where your local law allows it; everyone gets an easy unsubscribe; anyone who says stop is never emailed again.
2. **Where does consent come from?** The export's consent or "accepts marketing" column if it has one; a sign-up form or loyalty app; or the owner's own records. Note it in RULES.md.
3. **Existing customers without a recorded yes:** show CONSENT.md's basics for their country (marked "check your local rules, this is not legal advice"). Ask the owner to decide whether their local rules let them email past customers who haven't opted out, and record their answer with the date in RULES.md. If they're unsure, the default is: **only people with a recorded yes**, and the "still want to hear from us?" email is not sent to the others either.
4. **Build the do-not-email list** `my-business/customers/do-not-email.csv`: unsubscribes and bounces exported from their newsletter app (if they have one), anyone marked "no marketing" in the export, and anyone the owner names. Ask: "Has anyone ever asked you to stop emailing them?"
5. Apply the rules (W2): every customer gets an **Email status**: OK to email / Excluded (no consent) / Do not email / No email address. Show the counts only.

Mark Stage 2 done.

---

## Stage 3: The business brief (about 15 min)
Copy `business-briefs/BLANK_business_brief.md` to `my-business/business-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form. You can show one of the fictional samples in `business-briefs/` if they want to see a finished brief (say it's a made-up example).

1. "What do you sell or offer, and who are your regulars?"
2. **Visit cycle:** "How often does a regular usually come back or buy again?" (every week, every 6 weeks, every few months). This sets the lapse windows in W3.
3. **Offers Claude may use:** "Do you have any offers you're happy to give returning customers?" Each with exact wording, conditions, start and end dates, and how it's claimed (code, mention at the counter, booking link). If none: that's fine; win-back emails can work without a discount (new menu, new stock, new staff, "we'd love to see you"). Rule: only offers in this list, never invented ones.
4. **What's new and coming up:** new products or services, events, opening hours changes, seasonal items. These feed the first newsletter.
5. **Tips they can share:** 3 to 5 things they know that customers find useful (how to make a cut last, how to store coffee beans, how to style a piece).
6. **Voice:** "Show me 2 or 3 emails, posts or messages you wrote that you liked." Tone, greeting, sign-off, name to sign with.
7. **Never say:** things they never promise, never discount, never claim. Always add the defaults: no invented offers, prices or deadlines; no health or result promises; no "best/cheapest" claims; no fake urgency.
8. **Footer facts:** business name, postal address (many email laws require one in marketing emails), and how people unsubscribe (their newsletter app adds a link; for Gmail, a "reply unsubscribe" line).
9. **Links:** website, booking link, shop link, map link, social pages (links only).

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: Email tool and send route (about 5 min)
Read `SENDING.md` now.

1. "Do you already use a newsletter app?" (Mailchimp, MailerLite, Brevo, Kit, Klaviyo, Shopify Email, Squarespace or Wix email, or similar.)
2. Count the people with Email status "OK to email". Then choose the route with the owner:
   - **Email app route (default, any size):** Claude writes; the owner pastes into their app, sends a test to themselves, and presses Send or Schedule. Segment lists are given to the owner as a small CSV to import or tag in their app.
   - **Gmail small-batch route (only if the whole send is under 50 people):** Claude creates one personal Gmail draft per person, the owner sends (or, at Level 3, Claude sends only the drafts the owner approved, up to the daily cap). If the list is 50 or more, the email app route is required; explain why kindly (Gmail isn't a bulk sender, and newsletter apps handle unsubscribes and addresses for you).
   - No app yet and 50 or more people: suggest they pick one themselves (many have a free plan for small lists; features and prices change, so they check). They create the account and sign in; Claude never does.
3. **Merge tag:** ask which app, then note its first name tag (SENDING.md, "Merge tags") and ask them to confirm it in their app.
4. **Gmail route only:** connect Gmail (Claude app, Settings, Connectors, Gmail, Connect, Allow; they click, you never type the password). New tools often appear only in a **new chat**. Note the daily cap (default 20) and send hours.
5. **Unsubscribe replies:** if Gmail is connected, Claude also looks for "unsubscribe" or "stop" replies at each run (W2). If not, the owner tells Claude or exports unsubscribes from their app monthly.

Save the route, app name, merge tag, cap and send hours in RULES.md. Mark Stage 4 done.

---

## Stage 5: Segments and the win-back test (about 10 min)
Read `blocks/W3_lapsed_segments.md`, `blocks/W4_winback_drafts.md` and `email-templates/WINBACK_templates.md`.

1. Copy `templates/winback-RULES.md` to `my-business/RULES.md` and fill it from Stages 1 to 4.
2. Propose the lapse windows from the visit cycle (W3 defaults) and show the counts per segment (numbers only, plus up to 3 first names per segment as examples): One-time, never back · Regulars slipping · Lapsed · VIPs gone quiet · Long gone (not emailed by default). Adjust with the owner until the groups make sense.
3. Draft one win-back email per segment (W4), using only offers from the brief. Show them in a REVIEW file (W7). Ask: "Is this how you'd say it? What would you change?" Save every correction in RULES.md ("Approved examples") and the brief. Repeat until they're happy.
4. Make the segment files (W3): `my-business/segments/<date>/<segment>.csv` with only first name and email, for people with Email status "OK to email", checked against the do-not-email list.
5. Practice the approval once, the way they'll do it monthly ("OK 1" from the phone), then **the owner** pastes one approved email into their app (or sends one Gmail draft) and sends a test to themselves. Check the unsubscribe link or line works.

Mark Stage 5 done.

---

## Stage 6: The newsletter folder and the first newsletter (about 15 min)
Read `blocks/W5_newsletter_material.md`, `blocks/W6_newsletter_draft.md` and `email-templates/NEWSLETTER_layouts.md`.

1. **Material folder:** "Where do you want to drop your monthly news and photos?" Best: a Google Drive folder synced to this computer (Google Drive for desktop), so Claude can open photos and the owner can add from the phone. Otherwise `my-business/newsletter/material/`. Create a month folder (`YYYY-MM`) and a `notes.txt` inside with 4 headings: News · New products or services · Tip of the month · Anything else.
2. **Photo test:** ask them to drop 2 photos in now. Check you can open them. If you can only reach the folder through the Drive connector (which skips images), ask the owner to add one line per photo in notes.txt ("photo 1: the new autumn menu board") and say so honestly.
3. Pick a layout from NEWSLETTER_layouts.md with the owner and draft the first newsletter (W6): 3 subject line options, preview text, sections from the material and the brief, photo picks with captions and alt text, one main call to action, footer.
4. Show it in the REVIEW. Edit until they're happy. Save the approved version as the voice reference.
5. The owner pastes it into their app (or Gmail route: drafts), sends a test to themselves, checks it on the phone, then sends or schedules it whenever they like.

Mark Stage 6 done.

---

## Stage 7: Schedule and wrap up (about 10 min)
1. Agree the monthly rhythm with the owner. Default: **material reminder** 5 days before newsletter day; **newsletter draft** on newsletter day (a fixed date, for example the 3rd of each month at 9 AM); **win-back check** on the same day or the day after.
2. Fill the 3 templates into `my-business/tasks/`: `TASK-1-material-reminder.md` (from `templates/reminder-task.md`), `TASK-2-newsletter.md` (from `templates/newsletter-task.md`), `TASK-3-winback-check.md` (from `templates/winback-task.md`, which includes the W8 monthly check). Check that no "[" placeholder remains.
3. **Tell the owner first:** "I'm about to schedule 3 monthly tasks: a reminder on [date] to drop your news, photos and a fresh customer export; the newsletter draft on [date]; and the win-back check on [date]. They only write drafts and your REVIEW list; nothing is sent without you. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone, inside their computer-on hours.
4. Tell them the 5 things to remember:
   - drop your news, photos and a fresh customer export in the folder when the reminder comes;
   - approve from your phone ("OK all", "OK 1, 3", or your changes);
   - paste approved emails into your newsletter app, send a test to yourself, then send;
   - when someone says stop or unsubscribes anywhere, tell Claude ("Tom unsubscribed"), and export unsubscribes from your app each month;
   - say "change my offer", "skip this month" or "stop everything" anytime.
5. Mention the 2 bonus automations (welcome emails for new customers, social posts from the newsletter) and say you'll offer them after the first newsletter.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first newsletter is approved:** offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their pain best.
- **"New export"** or a new file in the exports folder: run W1 and W2 on it (keep the old export), then W3.
- **"Change my offer / voice / footer"**: edit `my-business/business-brief.md` and RULES.md, show the change, test with one draft.
- **"Change the lapse windows / add a segment"**: W3, show new counts, update RULES.md.
- **"Newsletter every 2 weeks"**: change TASK-2's schedule with the owner's OK (suggest monthly for most small businesses; more often means more unsubscribes if there isn't much news).
- **"Skip this month"**: note it in RULES.md; the next run skips and says so.
- **"Level up sending"** (Gmail route only): follow safety_rules.md, "Moving up". Confirm in plain words what Level 3 will do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

# SETUP: how Claude sets up the owner's lead follow-up

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the first real reply drafts approved and the lead check running**, in about 60 minutes for a first-timer. The owner only answers questions, clicks Connect and Allow, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Gmail and Calendar, 2 Inquiry channels, 3 Business brief, 4 Lead sheet, 5 First test batch, 6 Schedule and wrap up**

Use the owner's **language** for talking and the brief's **reply language** for drafts to customers. Use their **currency** and **time zone** everywhere (examples in this kit use US$, £ and A$; adapt them).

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
| Python package for the Excel sheet | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install openpyxl` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install openpyxl` |

Python and openpyxl are only needed for the Excel route of the lead sheet (Stage 4). Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your lead follow-up. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your Gmail and Calendar, I learn your business, we draft replies to a few real inquiries together, then I set up the regular check). Note their **time zone** and **currency** (ask if unsure; don't assume any country).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. This kit is light: any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop and Excel are present, and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (tools to search and read mail, create drafts, send);
- a **Google Calendar** connector (tools to list events or check free/busy);
- a Google Drive connector, and whether any tool can **create and edit Google Sheets cells** (if available; many setups can only read Sheets);
- a **scheduled-tasks** tool. **Required** for the regular lead check. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone);
- browser tools named like `claude-in-chrome` (only needed for some booking or form sites, see CHANNELS.md).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake in work hours
Explain: the lead check only runs while the computer is on, awake, and the Claude app is open. Inquiries that arrive while it's off are picked up at the next check.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep. "When plugged in, PC goes to sleep after": Never or a long time.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: keep the lid open and plugged in during work hours (HELP.md, "Laptop lid closed or on battery").
- If the Claude app has a "keep computer awake" option, point them to it.
- Ask which **days and hours** the computer is usually on. Save them. The lead check runs inside those hours.

Mark Stage 0 done.

---

## Stage 1: Gmail and Google Calendar (about 10 min)
Read `blocks/L1_lead_inbox.md` and `blocks/L4_open_times.md` now.

1. **Which inbox?** "Which email address do customers write to?" If it's Gmail or Google Workspace: good. If it's another provider (Outlook, Yahoo, a hosting company mailbox): explain they can set up **forwarding** of inquiries to a Gmail address in their email provider's own settings (they do it; you show where, HELP.md "My business email isn't Gmail"). Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in with the business Google account, Allow. They click; you never type the password.
3. **Connect Google Calendar** the same way, with the calendar they really use for bookings. If they use a booking app instead (Calendly, Square, Fresha, Acuity or similar), note its **public booking link**; drafts can share the link instead of times (CHANNELS.md, "Booking links").
4. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
5. **Test, read-only:** search the inbox for the last 14 days of likely inquiries (form notifications, "quote", "price", "available", "booking", replies to their website). Show 3 to 5 subject lines (first names only) and ask "Are these inquiries?" Then read the calendar for the next 7 days and say how many free blocks you see in their work hours. Don't create anything yet.

Save the inbox address and calendar name in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Inquiry channels (about 10 min)
Read `CHANNELS.md` now.
1. "Where do inquiries come in?" Go through the list one by one: email, website contact form, booking or marketplace sites (and whether they send email notifications), Facebook Messenger, Instagram DMs, WhatsApp, SMS, phone calls, walk-ins.
2. For each channel, set the route from CHANNELS.md and tell the owner in one line what they do and what Claude does:
   - **Email and forms:** fully covered. Claude finds them in Gmail.
   - **Booking and marketplace emails:** Claude logs and drafts; if the site requires replies inside its own app, the owner pastes the draft there.
   - **Messenger, Instagram, WhatsApp, SMS, calls:** the **paste route**. Claude does not read these apps automatically, because Meta's terms ban automated access to Facebook and Instagram. The owner pastes or forwards the message (or says "new lead: Maria asked about..."), Claude logs it and drafts the reply, the owner sends it in the app.
3. **Form test:** if they have a website form, ask them to send one test inquiry through it now and find the notification email together.
4. **Gmail labels (if available):** if the Gmail tools can create and apply labels, propose `Leads/New`, `Leads/Waiting`, `Leads/Done`. Ask before creating. If labels aren't available, the lead sheet alone tracks status; that's fine.

Save the channel table in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The business brief (about 15 min)
Copy `business-briefs/BLANK_business_brief.md` to `my-business/business-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form. You can show one of the fictional samples in `business-briefs/` if they want to see a finished brief (say it's a made-up example).

1. "What do you offer, and who usually asks?"
2. "Which areas or locations do you serve?" (and anything outside them they never take)
3. **Prices:** "Where is your price list?" Save it in the brief (or a link to it), dated. Rule: only prices from that list; "starts at" if the list says so; if a price isn't there, the draft says the owner will confirm it.
4. **FAQ:** "What do people ask you again and again?" Collect 5 to 15 questions with the owner's real answers (deposit, cancellation, how long it takes, what's included, payment methods they accept, parking, what to bring).
5. **Open hours and booking:** work days and hours, minimum notice, how long each service takes (so offered times fit), buffer between jobs, and whether they prefer to offer times from the calendar or send a booking link.
6. **What happens next:** "When someone says yes, what's the next step?" (book a call, send a quote, pay a deposit through their own payment link, visit). Get the exact link or wording.
7. **Voice:** "Show me 2 or 3 replies you sent that you liked." Tone, greeting, sign-off, name to sign with.
8. **Never promise:** things they never do, never discount, never guarantee. Always add the defaults: no invented prices, discounts, deadlines or availability; no medical, legal or result promises; no "best/cheapest" claims.
9. **Who needs the owner:** which inquiries Claude should never answer alone (complaints, refunds, custom or big jobs over an amount, anything health related, press, partnerships). These become "Needs owner" in the sheet with no draft, only a summary.
10. **Follow-up preferences:** default is follow-up 1 after 2 days with no reply and a last follow-up after 5 days, then stop. Ask if that suits them, and the hours drafts may go out (for example 9 AM to 7 PM their time).

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: The lead sheet (about 5 min)
Read `blocks/L2_lead_sheet.md` and `templates/lead-sheet-columns.md`.
1. Offer the choice in plain words:
   - **Google Sheets** (open it on your phone anywhere): use it if a tool in this session can create and edit Google Sheets cells (if available). Otherwise, the sheet is an Excel file saved in their Google Drive folder through Google Drive for desktop, which also opens in the Google Sheets and Drive apps on the phone.
   - **Excel** on this computer: `my-business/leads/leads.xlsx` (or in their OneDrive or Drive folder so they can open it on the phone).
2. For the Excel file route, ask before installing Python or openpyxl (the table above), then create the sheet with the columns in the template, a Status dropdown, and frozen headers.
3. If they already keep a list of leads, **back it up first** (copy with the date in the name), then ask which columns map to ours. Never overwrite their data.
4. Add the leads you found in Stage 1 (after the owner said which are real), first names and email only.
5. Show them where it is and how to open it on the phone.

Save the sheet location in setup-status.md. Mark Stage 4 done.

---

## Stage 5: The first test batch (about 15 min)
1. Copy `templates/lead-RULES.md` to `my-business/leads/RULES.md` and fill it from the brief, channels and sheet (exact inbox, search rules, calendar, sheet path, follow-up days, send hours, trust level 2, report channel, approval method).
2. Pick 3 real recent inquiries (from Stage 1, or ask the owner to paste a Messenger or WhatsApp one). Run blocks L1 to L5 once, by hand, while the owner watches: L1 (find and log), L2 (sheet rows), L3 (reply drafts), L4 (2 or 3 open times), L5 (REVIEW list). Create the drafts in Gmail as **drafts only** (not sent).
3. Show the REVIEW and one draft in Gmail. Ask: "Is this how you'd answer? What would you change?" (tone, length, prices, times offered, sign-off). Save every correction in RULES.md ("Approved examples") and the brief. Repeat until they're happy.
4. Practice the approval once, the way they'll do it daily (they reply "OK 1" from the phone, or open the Gmail draft on the phone and tap Send themselves).
5. Run L6 at **Level 2**: the approved draft stays in Gmail Drafts and **the owner taps Send**. If it's an old inquiry they already answered, they can delete that draft themselves instead (Claude never deletes).
6. Show L7 on one lead that already went quiet: draft follow-up 1, do not send.

Mark Stage 5 done.

---

## Stage 6: Schedule and wrap up (about 10 min)
1. Fill `templates/lead-run-task.md` into `my-business/leads/TASK-1-lead-check.md` (L1 to L7). Pick the frequency with the owner: every hour or every 2 hours, only inside their computer-on hours (for example `0 8-18 * * 1-6` for hourly checks 8 AM to 6 PM, Monday to Saturday). Check that no "[" placeholder remains.
2. Fill `templates/weekly-check-task.md` into `my-business/leads/TASK-2-weekly-check.md` (L8 plus a short health check), once a week.
3. **Tell the owner first:** "I'm about to schedule 2 tasks: the lead check [every hour from 8 AM to 6 PM], and the weekly report on [day]. The lead check only writes drafts and your list; nothing is sent without you. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone, inside their computer-on hours.
   **Usage:** each check uses some Claude usage, more when many inquiries arrive. If they see limit messages, check every 2 hours instead of every hour.
4. Tell them the 5 things to remember:
   - keep the computer on and the Claude app open in work hours;
   - approve from your phone ("OK all", "OK 1, 3", or your changes), or tap Send on the Gmail draft yourself;
   - paste Messenger, Instagram or WhatsApp inquiries to Claude ("new lead: ...");
   - when a lead books, pays or says no, tell Claude ("3 booked", "Maria said no") so follow-ups stop; Claude also reads replies in Gmail;
   - say "change my prices", "slower follow-ups" or "stop everything" anytime.
5. Mention the 2 bonus automations (review requests after a job, booking reminders) and say you'll offer them after the first week.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first full week** (7 days of lead runs in the log): offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their pain best.
- **"Change my prices / FAQ / hours / voice"**: edit `my-business/business-brief.md` and RULES.md, show the change, test with one draft.
- **"Add my website form / a new booking site"**: CHANNELS.md for that channel, test one inquiry, update RULES.md and the TASK file.
- **"Slower / faster follow-ups"**: change the follow-up days in RULES.md (never more than 2 follow-ups).
- **"Level up sending"**: follow safety_rules.md, "Moving up". Confirm in plain words what L6 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

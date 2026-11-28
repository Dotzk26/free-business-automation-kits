# SETUP: how Claude sets up the seller's online shop helper

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-shop/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the first real reply drafts approved, one listing draft and one pin draft reviewed, the first weekly report written, and the shop check running**, in about 60 minutes for a first-timer. The seller only answers questions, clicks Connect and Allow, downloads exports, and approves drafts. They never write instructions.

Order: **0 Computer, 1 Gmail, 2 Platform and exports, 3 Shop brief and policies, 4 First reply batch, 5 Listings, pins and the weekly report, 6 Schedule and wrap up**

Use the seller's **language** for talking, the brief's **reply language** for customer drafts and the brief's **listing language** for listing and pin drafts. Use their **currency** and **time zone** everywhere (examples in this kit use US$, £, € and A$; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize` |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Google Drive for desktop (optional, for a synced exports folder) | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Excel present (optional) | `Test-Path "C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"` | `ls "/Applications/Microsoft Excel.app"` |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` (on a fresh Mac it pops up an install dialog). Explain, then only when needed: `xcode-select --install`; the seller clicks Install and waits (about 5 to 10 min) |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | not needed |
| Python for big exports (optional) | create once: `python -m venv "<kit>\my-shop\.venv"` (no extra packages needed; the `csv` module is built in) | `python3 -m venv "<kit>/my-shop/.venv"` |

Python is only needed if the exports are too big to read comfortably in one go (thousands of rows). Small shops don't need it. Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your online shop helper. First, which language do you prefer?
1. English (default)
2. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we connect your Gmail, you download your shop exports, I learn your policies and voice, we draft a few real replies and one listing together, then I set up the regular check and the weekly report). Note their **time zone** and **currency** (ask if unsure; don't assume any country).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code. This kit is light: any computer that runs the Claude app well is fine. Note the OS, free disk, whether Google Drive for desktop and Excel are present, and save the kit folder's full path. Tell the seller the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a **Gmail** connector (tools to search and read mail, create drafts, send);
- a Google Drive connector (optional);
- a **scheduled-tasks** tool. **Required** for the regular shop check. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone);
- browser tools named like `claude-in-chrome` (only for the optional Pinterest scheduler step, PLATFORMS.md).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake in work hours
Explain: the shop check only runs while the computer is on, awake, and the Claude app is open. Emails that arrive while it's off are picked up at the next check.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep. "When plugged in, PC goes to sleep after": Never or a long time.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: keep the lid open and plugged in during work hours (HELP.md, "Laptop lid closed or on battery").
- Ask which **days and hours** the computer is usually on. Save them. The shop check runs inside those hours.

Mark Stage 0 done.

---

## Stage 1: Gmail (about 10 min)
Read `blocks/S1_shop_inbox.md` now.

1. **Which inbox?** "Which email address do customers and your shop platform write to?" If it's Gmail or Google Workspace: good. If it's another provider: explain they can set up **forwarding** to a Gmail address in their provider's own settings (they do it; you show where, HELP.md "My shop email isn't Gmail"). Never change mail settings yourself.
2. **Connect Gmail:** Claude app, Settings, Connectors, Gmail (or Google Workspace), Connect, sign in with the shop's Google account, Allow. They click; you never type the password.
3. New tools often appear only in a **new chat**. If so, tell them to open a new chat in this folder and say "set me up".
4. **Test, read-only:** search the inbox for the last 14 days of likely customer questions and shop emails (contact form notifications, "order", "shipping", "tracking", "where is", "size", "return", "exchange", "download", Etsy message notifications, new order and shipping confirmations). Show 3 to 5 subject lines (first names only) and ask "Are these customer questions?" Don't create anything yet.

Save the inbox address in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Platform and exports (about 10 min)
Read `PLATFORMS.md` and `templates/exports-checklist.md` now.
1. "Where do you sell?" (one or more: Shopify, WooCommerce, Etsy, Squarespace, Wix, Big Cartel, Gumroad, Payhip, Amazon, eBay, markets, social.) Note each.
2. "Where do customer questions come in?" Go through: email, website contact form, Etsy Messages, other marketplace inboxes, Instagram, Facebook, WhatsApp, TikTok. Set the route from PLATFORMS.md and tell the seller in one line what they do and what Claude does.
3. **Exports:** guide the seller to download, themselves, the **orders export** (last 30 days), the **products export** and, if separate, the **inventory export**. Ask them to save each in `my-shop/exports/` with the date in the name. Never log in for them.
4. **Read the files** (read-only). Map the columns to `templates/exports-checklist.md` and save the "Export column map" in RULES.md later (Stage 4). Tell the seller in plain words what you found ("38 orders in the last 30 days, 24 products, 3 with stock under 5"). Say which columns you'll ignore (addresses, phones).
5. **Gmail labels (if available):** if the Gmail tools can create and apply labels, propose `Shop/Question`, `Shop/Waiting`, `Shop/Done`. Ask before creating. If labels aren't available, the REVIEW and log track status; that's fine.
6. Agree the **export habit**: which day they download fresh exports (suggest Monday morning before the weekly report), and a mid-week orders export on busy weeks. Claude will remind them in the REVIEW when the newest export is older than the limit.

Save the platform and channel table in setup-status.md. Mark Stage 2 done.

---

## Stage 3: The shop brief and policies (about 15 min)
Copy `shop-briefs/BLANK_shop_brief.md` to `my-shop/shop-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form. You can show one of the fictional samples in `shop-briefs/` if they want to see a finished brief (say it's a made-up example).

1. "What do you sell, and who usually buys?" (and what they care about)
2. **Policies:** "Where are your shipping, returns and exchange policies?" Copy the seller's own wording from their shop's policy page (they paste it, or they give the public URL and you read that one page). If they have none or they're thin, offer `templates/policy-templates.md` as a starting point **for them to edit and publish themselves**, and say clearly it's not legal advice.
3. **Shipping:** processing time, carriers, delivery times by region, free shipping rules, international shipping, customs wording, cut-off dates for holidays.
4. **Sizing and product facts:** size charts (per product type), materials, care, allergy-relevant facts (only what the seller states), personalization rules.
5. **Digital downloads** (if any): where buyers find the file, common problems (file won't open, can't find download, wrong paper size) and the seller's real fixes.
6. **FAQ:** "What do customers ask you again and again?" Collect 5 to 15 questions with the seller's real answers.
7. **Voice:** "Show me 2 or 3 replies you sent that you liked." Tone, greeting, sign-off, name to sign with.
8. **Never promise:** things they never do (rush shipping, delivery guarantees, refunds on digital items, custom work). Always add the defaults: no invented delivery dates, discounts, stock or health claims; no refunds or replacements promised in drafts.
9. **Needs the seller:** refunds, damaged or missing items, disputes, angry customers, custom orders above an amount, wholesale. These become "Needs owner" with no draft.
10. **Listings and pins:** listing language, title style, words they always use or never use, tag style, "Platform notes" (special rules from PLATFORM_RULES.md for their platforms), Pinterest boards they use.
11. **Weekly report and stock:** which day for the report, the low-stock level (default: 3 or fewer; or per product), products to skip (made to order, digital).

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: The first reply batch (about 10 min)
1. Copy `templates/shop-RULES.md` to `my-shop/RULES.md` and fill it from the brief, platforms and exports (exact inbox, search rules, export folder and column map, export freshness limit, send hours, trust level 2, report channel, approval method).
2. Pick 3 real recent customer questions (from Stage 1, or ask the seller to paste an Etsy or Instagram one), ideally including one "where is my order". Run S1, S2, S3 and S6 once, by hand, while the seller watches. Create the email drafts in Gmail as **drafts only** (not sent); paste replies go in the REVIEW.
3. Show the REVIEW and one draft in Gmail. Ask: "Is this how you'd answer? What would you change?" (tone, length, policy wording, sign-off). Save every correction in RULES.md ("Approved examples") and the brief. Repeat until they're happy.
4. Practice the approval once, the way they'll do it daily (they reply "OK 1" from the phone, or open the Gmail draft on the phone and tap Send themselves).
5. Run S7 at **Level 2**: the approved draft stays in Gmail Drafts and **the seller taps Send**. If it's an old question they already answered, they can delete that draft themselves instead (Claude never deletes).

Mark Stage 4 done.

---

## Stage 5: Listings, pins and the weekly report (about 10 min)
Read `PLATFORM_RULES.md`, `blocks/S4_listing_drafts.md`, `blocks/S5_pin_drafts.md` and `blocks/S8_weekly_shop_check.md`.
1. **Platform rules first:** show the short checklist from PLATFORM_RULES.md. Say in plain words: "I write drafts. You edit and post them yourself, and you follow your platform's AI rules and disclose AI where required." If they sell on Etsy, walk through the Etsy section together.
2. **One listing draft:** ask for one product (notes, photos dropped in `my-shop/listings/photos/`, or an existing listing to improve). Write one draft with S4. Ask what to change; save the corrections in the brief's listing notes.
3. **One set of pin drafts:** 3 pin drafts for one product with S5. Show how to post them in Pinterest or Pinterest's own scheduler. Don't post anything.
4. **First weekly report:** run S8 on the exports from Stage 2, including the low-stock heads-up. Ask "Does this match what you saw?"

Mark Stage 5 done.

---

## Stage 6: Schedule and wrap up (about 5 min)
1. Fill `templates/shop-run-task.md` into `my-shop/TASK-1-shop-check.md` (S1, S2, S3, S6, S7). Pick the frequency with the seller: every 2 hours, or 3 times a day, only inside their computer-on hours (for example `0 9,13,17 * * 1-6` for 9 AM, 1 PM and 5 PM, Monday to Saturday). Check that no "[" placeholder remains.
2. Fill `templates/weekly-check-task.md` into `my-shop/TASK-2-weekly-check.md` (S8 plus a short health check), once a week, a few hours after their export habit (for example Monday 11 AM).
3. **Tell the seller first:** "I'm about to schedule 2 tasks: the shop check [3 times a day], and the weekly shop report on [day]. The shop check only writes drafts and your list; nothing is sent without you, and I never touch your shop admin. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the seller's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local time zone, inside their computer-on hours.
   **Usage:** each check uses some Claude usage, more on busy days. If they see limit messages, check less often.
   **Listings and pins are not scheduled.** The seller asks for them when they need them ("write a listing for...", "pins for...").
4. Tell them the 5 things to remember:
   - keep the computer on and the Claude app open in work hours;
   - download fresh exports on [day] and drop them in `my-shop/exports/`;
   - approve from your phone ("OK all", "OK 1, 3", or your changes), or tap Send on the Gmail draft yourself;
   - paste Etsy, Instagram or WhatsApp questions to Claude ("new question from Etsy: ...") and send the reply in the app;
   - listings and pins are drafts: you edit, you follow your platform's rules, you post.
5. Mention the 2 bonus automations (an FAQ page builder from your real customer questions, and holiday cut-off notices) and say you'll offer them after the first week.
6. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first full week** (7 days of shop checks in the log): offer the 2 bonuses in `bonus/`, one at a time, starting with the one that fits their pain best.
- **"Write a listing for..." / "improve this listing"**: S4, with the PLATFORM_RULES.md checklist.
- **"Pins for..."**: S5.
- **"Change my return policy / shipping times / sizes / voice"**: edit `my-shop/shop-brief.md` and RULES.md, show the change, test with one draft. Remind them to update the policy on their live shop themselves.
- **"Add my Etsy shop / a new platform"**: PLATFORMS.md for that platform, map its export columns, test one question, update RULES.md and the TASK file.
- **"Change the low-stock level"**: update the brief and RULES.md.
- **"Level up sending"**: follow safety_rules.md, "Moving up" (customer email replies only). Confirm in plain words what S7 will now do.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

# SETUP: how Claude sets up the owner's content autopilot

Follow the stages in order. At the very start copy `templates/setup-status.md` to `my-business/setup-status.md`; update it after every step. If the session ends, the next "set me up" continues from the first unchecked step.

Goal: from "just opened the kit" to **the first test batch approved and the daily schedule running**, in about 90 minutes for a first-timer. The owner only answers questions, uploads a few photos and videos, and clicks Allow/Connect. They never write instructions.

Order: **0 Computer, 1 Google Drive and inbox folders, 2 Video editor, 3 Brand brief, 4 Platforms, 5 First test batch, 6 Daily schedule and wrap up**

Use the owner's **language** for talking and the brief's **caption language** for captions. Use their **currency** everywhere (examples in this kit are in English or Taglish with ₱; adapt them).

---

## Commands by computer (use the right column; read-only checks need no permission, installs always need a yes)

| Check / install | Windows (PowerShell) | Mac (Terminal) |
|---|---|---|
| OS, RAM, free memory | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version,TotalVisibleMemorySize,FreePhysicalMemory` | `sw_vers`; RAM: `sysctl -n hw.memsize`; memory health: `memory_pressure` (use the "free percentage"; macOS always shows little "free" memory, so judge by pressure, not free GB) |
| Free disk | `Get-PSDrive C` | `df -h ~` |
| Chrome present | `Test-Path "C:\Program Files\Google\Chrome\Application\chrome.exe"` | `ls "/Applications/Google Chrome.app"` |
| Google Drive for desktop | look for a `G:` drive or `Google Drive` in File Explorer: `Get-PSDrive -PSProvider FileSystem` | `ls ~/Library/CloudStorage/` (a `GoogleDrive-...` folder) |
| Command Line Tools (Mac only) | n/a | **Check first:** `xcode-select -p`. If it fails, do NOT run `python3` or `git` (on a fresh Mac both pop up an install dialog). Explain, then only when needed: `xcode-select --install`; the owner clicks Install and waits (about 5 to 10 min). It provides both Python 3 and Git |
| Python | `python --version` | `python3 --version` (only after Command Line Tools are present) |
| Git | `git --version` | `git --version` (only after Command Line Tools are present) |
| Node | `node --version` (needs 22 or newer for the editor) | `node --version` |
| ffmpeg / ffprobe | `ffmpeg -version`, `ffprobe -version` | `ffmpeg -version`, `ffprobe -version` |
| Package manager | `winget --version` (if missing: HELP.md, "winget not available") | `brew --version` (if missing, use official installers from each tool's website instead; don't install Homebrew without asking) |
| Python packages | create once: `python -m venv "<kit>\my-business\.venv"`, then `"<kit>\my-business\.venv\Scripts\python" -m pip install pillow` | `python3 -m venv "<kit>/my-business/.venv"`, then `"<kit>/my-business/.venv/bin/python" -m pip install pillow` |

Use the OS's own path style in every file you write (`\` on Windows, `/` on Mac).

---

## Stage 0: Get the computer ready (about 10 min)

### 0.1 Welcome
**First, the language choice** (in English, before anything else):
"Hi! I'm going to set up your content autopilot. First, which language do you prefer?
1. English (default)
2. Filipino / Taglish
3. Another language (just type it)"
No answer: English. Use the chosen language from then on, everywhere, and save it in setup-status.md.

Then say hi in that language and explain in 3 short lines what will happen (we check your computer and connect Drive, I install the editor and learn your brand, we make a first test batch together). Note their **timezone** and **currency** (ask if unsure; don't assume the Philippines).

### 0.2 Check the computer (read-only)
Run the checks in the table, **one tool per command**, and judge by the text printed, not the exit code (ffmpeg prints its version to the error stream, so a check can show an error exit code even though everything is fine). Set the **computer profile** in setup-status.md (see safety_rules.md, "Keep the computer healthy"):
- **Normal** (16 GB or more): reels, photos and stories daily.
- **Standard** (8 to under 16 GB): reels one at a time, at night; photos and stories anytime.
- **Light** (under 8 GB): photo posts, carousels, story cards and captions only. No video editing. Say this honestly; the kit still saves them a lot of time.
Also note free disk (video needs room: about 10 GB free is a good minimum) and save the kit folder's full path. Tell the owner the result in plain words.

### 0.3 Check what Claude can already reach
Look at the tools you have in this session:
- a Google Drive connector (tools to search, read or create Drive files);
- browser tools named like `claude-in-chrome` (the Chrome extension is connected);
- a scheduled-tasks tool. **Required** for the daily run. If missing: HELP.md, "No scheduled tasks tool";
- a push-notification tool (so the REVIEW reminder reaches their phone).
Record what's present. Don't connect or install anything yet.

### 0.4 Keep the computer awake at task times
Explain: the daily run only works while the computer is on, awake, and the Claude app is open. Editing happens at night or early morning, so the computer must stay on then.
- Show where to change sleep (they click; you never change system settings):
  - Windows 11: Settings, System, Power & battery, Screen and sleep. Windows 10: Settings, System, Power & sleep. "When plugged in, PC goes to sleep after": Never or a long time.
  - Mac: System Settings, Battery (or Energy), Options, prevent automatic sleeping when plugged in.
  - Laptops: keep the lid open and plugged in at task times (HELP.md, "Laptop lid closed or on battery").
- If the Claude app has a "keep computer awake" option, point them to it.
- Ask which **days and hours** the computer is usually on, and whether it can stay on overnight. Save them. If it can't stay on at night, the build runs in the morning or at lunch instead.

Mark Stage 0 done.

---

## Stage 1: Google Drive and the inbox folders (about 10 min)
The owner uploads raw media from the phone to Google Drive. Claude reads it on the computer. Read `blocks/C1_drive_inbox.md` now.

1. **Phone:** ask them to install the **Google Drive** app on their phone (signed in to the account they want to use for the business) if they don't have it.
2. **Computer, best route:** **Google Drive for desktop** (official, from google.com/drive/download). It syncs the Drive folder to the computer, so Claude can work with the files directly, and edits in the editor are fast. Ask before installing. Windows: `winget install -e --id Google.GoogleDrive` (they click Yes on the admin prompt and sign in themselves); Mac: give them the official download link. They choose to "stream" or "mirror" files; for this kit, make only the Content Autopilot folder available offline if their Drive is big.
3. **Also connect the Google Drive connector** if they want (Claude app: Settings, Connectors, Google Drive, Connect, then Allow). It helps with search and reading when the desktop sync is slow. New tools often appear only in a **new chat**; if so, tell them to open a new chat in this folder and say "set me up".
4. **Create the folders** (in their Drive, through the synced folder or the connector):
   ```
   Content Autopilot/
     1 Inbox/            (they upload here; Claude makes a dated folder for each day, e.g. 1 Inbox/2026-11-20/)
     1 Inbox/Consent OK/ (media with customers or clients who said yes to being posted)
     2 Ready/            (finished posts, one dated folder per day, plus the REVIEW file)
     3 Used/             (raw files already used; Claude moves them here, never deletes)
     Music/              (royalty-free tracks the owner is allowed to use; optional)
     Brand/              (logo, brand colors, fonts if they have them)
   ```
5. **Test:** ask them to upload 1 photo and 1 short video from the phone to `1 Inbox`. Find both on the computer, read their size and length (ffprobe), and say what you see. If they don't arrive: HELP.md, "Uploads not showing on the computer".

Save the exact folder paths in setup-status.md. Mark Stage 1 done.

---

## Stage 2: Install the video editor (about 15 min, only with the owner's OK)
Skip this stage on a **Light** computer (no video) and say so kindly.
1. Explain in plain words: "To edit reels, I'll install a free, open-source video editor called free247editor (made by other developers, MIT license). The software is free; I set it up and run it for you. It needs Node, Git and ffmpeg. Is it OK if I install them?"
2. On a yes, follow `EDITOR_SETUP.md` step by step.
3. Test with one of the videos they just uploaded: a 10 second cut with one line of centered text. Show it.
Mark Stage 2 done (or "skipped, Light computer").

---

## Stage 3: The brand brief (about 20 min)
Copy `brand-briefs/BLANK_brand_brief.md` to `my-business/brand-brief.md` and fill it as you go. **One question at a time**, conversational; reflect back what you heard. Never read the list out like a form. You can show one of the fictional samples in `brand-briefs/` if they want to see what a finished brief looks like (say it's a made-up example).

1. "What's your business, and who are your customers?"
2. "Do you have branches or more than one location?" (names, areas; which one each upload is from)
3. "Show me 3 posts or captions you liked, yours or anyone's." (voice, length, emoji, Taglish or English)
4. "Which words feel like you, and which words should I never use?"
5. **Prices:** "Do you want prices in posts? If yes, where is your price list?" Save the list in the brief (or a link to it). Rule: only prices from that list; if a price isn't there, leave it out.
6. "What do you want people to do after seeing a post?" (message the Page, book online, call, visit, order on a delivery app) This is the CTA (call to action). Get the exact link, number or booking page.
7. Hashtags they like (or Claude suggests a short set: brand tag, area tag, 2 or 3 topic tags).
8. **Best post times:** if they know them, use them. If not, start with 3 slots spread through the day that fit the niche (the sample briefs have ideas), and C9 adjusts them from real results.
9. "What should I never post?" Always add the defaults: customer or client faces without consent, children without a parent's consent, health or beauty results you can't prove, competitors, other people's music, private info visible in the shot (receipts, screens, addresses, plate numbers).
10. Brand colors, logo, fonts (files in `Content Autopilot/Brand/`), or "keep it simple".
11. "How many posts a day do you want?" Suggest a realistic start: 1 reel + 1 photo post or carousel + 2 or 3 story cards a day, then grow if they keep uploading enough media.

Read the brief back as a short summary and ask "Did we miss anything?" Mark Stage 3 done.

---

## Stage 4: Pick the platforms (about 10 min)
1. "Where do you post?" Facebook Page, Instagram, TikTok, YouTube Shorts, Google Business Profile, others.
2. **Meta first.** For Facebook and Instagram, the stable route is **Meta Business Suite** scheduling in the owner's own logged-in Chrome (business.facebook.com). Check that Instagram is connected to the Page there (the owner does this in Meta's own settings; you show where).
3. **Other apps** (TikTok, YouTube, Google Business Profile): Claude can use them in Chrome only with the owner signed in themselves, at a human pace. If the app has its own scheduler, use it (if available on their account). Otherwise the owner posts those from the phone using the files in `2 Ready/`.
4. **Chrome and the Claude in Chrome extension**, if missing:
   - Chrome missing: ask, then Windows `winget install -e --id Google.Chrome` (they click Yes on the admin prompt); Mac: give them https://www.google.com/chrome/.
   - Explain a **Chrome profile** in one sentence (HELP.md, "Chrome profile") and have them use the one where they're logged in to their business pages.
   - "Open the Chrome Web Store (chromewebstore.google.com), search **Claude**, pick the one by **Anthropic**, click **Add to Chrome**, and sign in with your Claude account." (If the Claude app shows a direct "Connect Chrome" option, use that.) Only the official Anthropic extension.
   - Test: open Meta Business Suite in a new tab, read the Page name, close the tab. They log in themselves if asked.
5. **Report channel for the daily REVIEW:** phone notification through the Claude mobile app (best), or email to self. If phone: ask them to install the **Claude** mobile app (same account) and allow notifications. Send a test if you have a push-notification tool. Explain how they'll approve from the phone (see `blocks/C7_daily_plan_review.md`, "How the owner approves").
6. **Platform rules check:** tell them in one line that business accounts may get a smaller music library than personal accounts on some apps, and that you will only use music the app offers their account in-app or royalty-free tracks.

Save platforms, Page names and the report channel in setup-status.md. Mark Stage 4 done.

---

## Stage 5: The first test batch (about 20 min)
1. Ask them to upload today's real media to `1 Inbox` (ideally 5 to 15 photos and 3 to 6 short videos). Customer faces only if they have consent (put those in `1 Inbox/Consent OK/`).
2. Copy `templates/content-RULES.md` to `my-business/content/RULES.md` and fill it from the brief and platforms (exact folder paths, platforms, daily mix, post times, trust level 2, report channel).
3. Run blocks C1 to C7 once, by hand, while the owner watches: C1 (gather), C2 (pick), C3 (one reel), C4 (one photo post or carousel), C5 (2 story cards), C6 (captions), C7 (plan + REVIEW file). On a Light computer skip C3.
4. Show the REVIEW file. Ask: "Is this right? What would you change?" (hook text, caption voice, music, times, crop). Save every correction in RULES.md and the brief. Repeat until they're happy.
5. Practice the approval once, the way they'll do it daily (e.g. they reply "OK 1, 2" from the phone).
6. Run C8 at **Level 2** once: prepare the approved posts in Meta Business Suite and **stop before the final Schedule button**; the owner clicks Schedule themselves (or, if they prefer, they post from the phone using the files in `2 Ready/`). Close tabs.

Mark Stage 5 done.

---

## Stage 6: Daily schedule and wrap up (about 10 min)
1. Fill `templates/daily-run-task.md` into `my-business/content/TASK-1-daily-build.md` (chains C1 to C7). Pick the time with the owner: **night** (for example 11 PM, REVIEW ready when they wake up) if the computer stays on overnight, or **early morning** (for example 5 AM). Check that no "[" placeholder remains.
2. Fill `templates/schedule-after-approval-task.md` into `my-business/content/TASK-2-schedule-approved.md` (C8). It runs at 2 or 3 set times in the morning (for example 8 AM, 10 AM, 12 PM) and only acts if today's approval is written down. The owner can also say "schedule today's posts" anytime in Claude.
3. Fill `templates/weekly-check-task.md` into `my-business/content/TASK-3-weekly-check.md` (C9, plus a short health check), once a week.
4. **Tell the owner first:** "I'm about to schedule 3 tasks: the nightly build at [time], the approval check at [times], and the weekly check on [day]. The build only prepares drafts. Claude may ask you to approve this. Please click Allow." Creating a scheduled task needs the owner's approval; in some permission modes Claude's safety check blocks it until they approve (HELP.md, "Scheduling was blocked"). Then schedule each TASK file with the scheduled-tasks tool, using exactly its text, cron in their local timezone, inside their computer-on hours.
   **Usage:** video editing uses a lot of Claude usage. On Pro, start with 1 reel a day and watch for limit messages. For several reels a day, Max is better. If they hit limits, lower the number of reels first, not the photo posts.
5. Tell them the 5 things to remember:
   - upload raw photos and videos to `1 Inbox` any time during the day;
   - keep the computer on and the Claude app open at task times;
   - approve the REVIEW from your phone ("OK all", "OK 1, 3", or your changes);
   - customer faces go in `Consent OK` only when they said yes;
   - say "change my brief", "more reels", or "level up scheduling" anytime.
6. Mention the 3 bonus automations (review replies, inquiry follow-ups, nightly money check) and say you'll offer them after the first content week.
7. Mark SETUP COMPLETE in setup-status.md.

---

## After setup (any later chat in this folder)
- **After the first full week** (7 days of REVIEW files in the log): offer the 3 bonuses in `bonus/`, one at a time, starting with the one that fits their pain best.
- **"Change my brief / voice / prices / times"**: edit `my-business/brand-brief.md` and RULES.md, show the change, test with one caption.
- **"More reels" / "fewer posts" / "add stories"**: change the daily mix in RULES.md; check usage and the computer profile first.
- **"Add TikTok / YouTube / Google Business Profile"**: Stage 4 steps for that platform, then update RULES.md and TASK-2.
- **"Level up scheduling"**: follow safety_rules.md, "Moving up". Confirm in plain words what C8 will now do on its own.
- **"Pause / stop"**: disable the scheduled task(s) (don't delete files); note it in RULES.md.
- **Something broke**: SUPPORT.md.

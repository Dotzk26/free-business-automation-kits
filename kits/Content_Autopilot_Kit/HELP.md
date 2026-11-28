# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The daily run needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "make today's content" and later "schedule today's posts".

## Uploads not showing on the computer
1. **On the phone:** open the Google Drive app and check the upload finished (not "waiting for Wi-Fi" or "paused"). Big videos take a while on mobile data.
2. **On the computer:** open Google Drive for desktop (icon near the clock or in the menu bar) and check it says up to date and signed in to the **same** Google account as the phone.
3. Check the files are in `Content Autopilot/1 Inbox` (not in "My Drive" root or "Computers").
4. If the folder is set to "stream", a file may only download when opened; that's fine, but the first read is slower. For big batches, make the `Content Autopilot` folder available offline.
5. Still missing: use the Drive connector to search for the file by name, or ask the owner to share it again.

## Phone video and photo formats
- iPhones often save **HEIC** photos and **HEVC (H.265)** or **HDR** videos. ffmpeg reads most of them; if a file won't open or colors look washed out, convert a copy (e.g. to H.264, SDR) before editing and note it in the log.
- Sideways videos: read the rotation with ffprobe and fix it on the copy.
- Very large files (4K, long clips): make a smaller working copy first (1080p) to save memory.
- Screen recordings and screenshots: only use them if the brief allows; check for private info.

## Render failed or very slow
1. Check free memory against the computer profile. Close tabs Claude opened. Never close the owner's programs; ask.
2. Make sure only **one** render is running.
3. Try a smaller working copy (1080x1920, shorter clips).
4. Check `node --version` (22+), `ffmpeg -version`. If "not found" after an install, restart the Claude app (PATH refresh).
5. Read the editor's own error text. If it's an editor bug, try once more, then skip that reel today, note it in the REVIEW, and use photo posts instead.
6. If renders fail every night: move the build to a time the computer is idle, or lower the daily reel count.

## Text cut off or not centered
- Text must sit inside the **safe zone**: the middle of the 1080x1920 frame, away from the top (profile, progress bar), the bottom (caption and buttons) and the right edge (like, comment, share buttons). Starting numbers: keep text between about x 120 and x 900, and y 260 and y 1450. Each app's buttons move sometimes; check the app preview once and adjust RULES.md.
- Center on the **true frame center**, not the left edge of the text box. Long hooks: break into 2 short lines instead of shrinking the font.
- Test on a phone screen (the owner opens the file from `2 Ready/`).

## Wrong post time
- Check the time zone in Meta Business Suite (and the other app's scheduler) matches the owner's time zone in setup-status.md.
- Check the time slots in RULES.md and the REVIEW file.
- A slot already in the past at approval time: move it to the next free slot and say so in the report.

## Music muted or removed
- A platform can mute a reel when the music isn't licensed for that account or use. Stop using that track; remove it from `Music/` and the music log.
- Use only royalty-free tracks with a business-use license, or add music in the app itself when posting.
- Business accounts on some apps only get a commercial music library. That's normal; use what the app shows.

## A connector (Google Drive) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat (connector toggle in the chat).
- If access was denied, reconnect and approve the permissions the kit needs.

## Chrome extension not connecting
1. Is Chrome open, with the profile where the extension was added?
2. Extension installed from the Chrome Web Store, publisher **Anthropic**, signed in with the same Claude account as the desktop app?
3. Click the puzzle icon in Chrome, pin Claude, open it once to see if it says connected.
4. Restart Chrome, then start a new chat in this folder.
5. Work or school Chrome profiles may block extensions; use a personal profile.

## Chrome profile (what it is)
Chrome can have several "people" (profiles), each with its own logins and extensions; the picture at the top right of Chrome shows which one is open. Install the Claude extension in the profile where the owner is logged in to Facebook / Meta Business Suite, and keep using that one.

## Meta Business Suite problems
- **Instagram not showing:** Instagram must be connected to the Facebook Page in Meta's own settings. Show the owner where; they connect it themselves.
- **A reel can't be scheduled** (too long, wrong size, file too big): check the current limits shown in Meta Business Suite and make a new export; 1080x1920 vertical MP4 (H.264, AAC audio) is the safest format.
- **Stories scheduling not available** on their account: put the story cards in `2 Ready/` and the owner posts them from the phone.
- **Layout changed** and buttons moved: take a fresh look at the page before every click; never click near "Boost" or ads buttons. If unsure, stop at Level 2 behavior and let the owner click.

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `2 Ready/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Fallback: email to self (if a mail connector is set up), or the owner checks `2 Ready/` in the Drive app each morning.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only prepares drafts.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Fewer reels, or heavy work on Max.
- Run it once by hand to see the error, then read `my-business/content/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and tasks won't run.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open at task times.
- **"Run it now" habit:** when the owner opens the laptop, they say "make today's content". The build catches up on everything in the inbox.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool.

## Drive storage nearly full
Google's free plan has limited storage, and videos fill it fast. Tell the owner; they can clear `3 Used/` themselves after posts are live, or buy more storage themselves. Claude never deletes media.

## The computer is slow
Check free memory. Close tabs Claude opened, finish one render before starting another, move the build to night. Never close programs Claude didn't start; ask the owner.

## The result was wrong
Ask exactly what was wrong, update RULES.md or the brand brief, test once more, and add a line to the change log.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their media stays in Drive, their data in `my-business/`.

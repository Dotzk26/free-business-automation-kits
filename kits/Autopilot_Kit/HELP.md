# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
Automations need the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab → Local → this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, you can still build everything and run tasks by hand ("run my morning brief").

## Chrome extension not connecting
1. Is Chrome open, with the profile where the extension was added?
2. Extension installed from the Chrome Web Store, publisher **Anthropic**, and signed in with the same Claude account as the desktop app?
3. Click the puzzle icon in Chrome → pin Claude → open it once to see if it says connected.
4. Restart Chrome, then start a new chat in this folder and say "set me up".
5. Work/school Chrome profiles may block extensions; use a personal profile.

## A connector (Gmail, Calendar, Drive…) isn't showing
- After connecting in Settings → Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat/session (connector toggle in the chat).
- If access was denied, reconnect and approve all the requested permissions the automation needs.

## No phone notifications
- **Normal when you're at the computer:** the notification tool skips the push if you're actively using Claude on the computer (you'd see it there anyway). The result is always in the automation's log.md. Phone pushes arrive when you're away.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Some notification tools only work while the desktop app is running. Fall back to email-to-self or a calendar event.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating an automation that runs on its own is a big step, so Claude's safety check may stop it, especially in Auto mode, until the owner approves.
1. Explain to the owner in plain words what the task will do, when, and that it starts in report/draft mode.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears (Auto mode blocked it), the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner can create it themselves: Claude app → Scheduled tasks → New, paste the text of TASK.md and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Spread tasks out or reduce frequency; heavy tasks on Max.
- Run it once by hand to see the error, then read its log.md.

## Viber, WhatsApp, SMS and paper (apps Claude can't reach directly)
- **Viber** has no web version and no connector. Options, best first:
  1. Change how that info comes in: e.g. staff log time with a 10-second **Google Form** (answers land in a Google Sheet Claude can read via the Drive connector); bookings via a form or the FB Page instead of Viber.
  2. The owner exports or screenshots the chat into the drop folder when needed (export menus differ by phone and version; let the owner find it, don't promise a specific menu).
- **WhatsApp:** WhatsApp Web works in Chrome, but use it lightly (read-only checks a few times a day; no bulk messaging).
- **SMS / phone calls:** not reachable. The owner forwards important ones by email or screenshot.
- **Paper notebooks:** photo → drop folder (Block 6) → Claude types it into the tracker.
- **GCash and banks:** apps on the phone aren't reachable. Use their transaction history/statement export (download or emailed statement) into the drop folder or Gmail, weekly. Claude never logs in to banks or e-wallets.

## Getting phone files to the computer
Easiest: install **Google Drive** on the phone, make a folder like "Autopilot Inbox", and upload photos/receipts/videos there (Share → Drive). Claude reads it with the Google Drive connector, or with **Google Drive for desktop** syncing that folder to the computer. Alternatives: email the files to yourself (Claude reads via the Gmail connector), or USB/AirDrop into `my-business/inbox/`.

## Chrome profile (what it is)
Chrome can have several "people" (profiles), each with its own logins and extensions; the picture at the top right of Chrome shows which one is open. Install the Claude extension in the profile where the owner is logged in to their business accounts, and keep using that one.

## Logged out often / codes every time
Some sites (marketplaces, banks) log you out or ask for codes often. Claude stops and asks each time. If it happens on most runs, switch that source to an export in the drop folder, or run that automation only when the owner is at the computer.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and tasks won't run.
- **Windows:** the owner can set "When I close the lid → Do nothing" for "Plugged in" (Control Panel → Power Options → Choose what closing the lid does).
- **Mac:** a MacBook always sleeps when the lid is closed (unless it's plugged in with an external display, keyboard and mouse). Keep it open at task times.
- On battery, both may pause background work.
- **"Run it now" habit** (best for laptops that are often closed): when the owner opens the laptop, they say "run my automations now" (or press Run now on a task in the Claude app). Every task catches up from its last successful run, so nothing is lost. Schedule tasks at times the laptop is usually open.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves in their browser. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool.

## The computer is slow
Check free memory. Close tabs Claude opened, finish one heavy job before starting another, schedule video/large jobs at night or lunch. Never close programs Claude didn't start; ask the owner.

## The result was wrong
Ask exactly what was wrong, update that automation's RULES.md (details or never-do list), test once more, and add a line to its change log. Keep it at its trust level until it's right 5 runs in a row.

## The owner wants to undo everything
Pause all its scheduled tasks (don't delete files). Their data stays in `my-business/` and their own apps.

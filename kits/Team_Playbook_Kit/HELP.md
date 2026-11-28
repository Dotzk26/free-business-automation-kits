# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The task list and the monthly check need the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "make tomorrow's task list now" or "run the monthly check".

## Google Drive for desktop isn't installed or the folder isn't showing
- Google Drive for desktop is Google's free app that puts a Drive folder on the computer. The owner downloads it from Google's official site, installs it (after saying yes) and signs in themselves.
- After install, look for a `G:` drive (Windows) or `~/Library/CloudStorage/GoogleDrive-...` (Mac). Files saved there appear in the Drive app on the phone within a minute or two.
- No Drive? Use the local folder route (`my-business/playbook/`). They can switch later; Claude copies the files over.

## Google Docs can't be created
Many setups can read Google Docs but not create them. Use Word files (.docx) in the Drive folder: they open in Google Docs and the Drive app on the phone. If the owner wants native Google Docs anyway, they can open a .docx in Google Docs and choose "Save as Google Docs" themselves; Claude then keeps the .docx as the working copy.

## Word route: python-docx not found
- Check the venv exists: `my-business/.venv`. If not, create it again (SETUP table), with the owner's yes.
- Always call the venv's Python, not the system one.
- Still failing: use the Markdown route for now and tell the owner.

## Index or SOP is locked
Word and Excel lock a file while it's open. Ask the owner to close it (on this computer or another one syncing the same Drive file). Claude retries once after 5 minutes, then notes it in the REVIEW and updates the file at the next run. Never write to a copy and replace the original.

## Dictation isn't working
- **Windows:** press Windows key + H in the chat box. The first time, Windows may ask to turn on speech services; the owner decides in their own settings.
- **Mac:** System Settings, Keyboard, Dictation, turn on; then press the dictation key or Fn twice.
- **Claude app voice:** if their app version has a microphone button, it can be used too (if available).
- **Phone voice memo:** record, let the phone transcribe, copy the text, paste it in the chat or save it to `my-business/inbox/`.
- Claude reads text, not audio files.

## Photos aren't showing up
- Save them into `my-business/inbox/` (or the Drive folder named in RULES.md). From a phone: upload to that Drive folder with the Drive app; it syncs to the computer.
- JPG and PNG work best. Very large photos: fine, just slower.

## My notes didn't show up in the task list
- Notes for a date go in `my-business/inbox/tomorrow.md` with the date at the top ("Thu 20 Nov: ..."), or straight in the chat ("note for tomorrow: ...").
- Notes written after the task ran are used at the next run, or say "redo tomorrow's list".
- Used notes move to `my-business/inbox/used/`, never deleted.

## Staff saw a draft
S1. Then: was the file in `Staff copies/`, or was the whole `Team Playbook` folder shared instead of `Staff copies/` only? The owner checks sharing in Google Drive (right-click, Share) and keeps staff on `Staff copies/` only, as Viewer. Claude never changes sharing.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Switch the task list to weekly.
- Run it once by hand ("make tomorrow's task list now") to see the error, then read `my-business/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and tasks won't run.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open at task time.
- **"Make tomorrow's list now" habit:** when the owner opens the laptop in the evening, they say it, and Claude drafts it right away.

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `my-business/reviews/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only writes drafts and the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## The owner wants Claude to rate or rank staff
Explain kindly that this kit doesn't score, rank or monitor staff (safety_rules.md). Offer what it can do: an updated SOP, a refresher plan for a task, or questions for a fair one-to-one conversation the owner leads.

## The owner wants a "legally compliant" handbook
Explain: employment law differs by country, state and city, and this kit writes templates of how the business works, not legal advice. Fill the "how we work" parts; leave pay, leave, discipline and safety-law parts for the owner and a local adviser.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## The result was wrong
Ask exactly what was wrong, update RULES.md ("Writing notes") or the team profile, redo once, and add a line to the change log.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their playbook stays in their Drive or local folder; their data stays in `my-business/`.

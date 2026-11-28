# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The weekly run needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "do this week's updates now".

## Photos are on the phone but Claude doesn't see them
1. Did the upload finish? Open the Drive app on the phone, the job's `Photos/` folder: are the photos there? (If not, they're still uploading or went to another folder.)
2. Same Google account on the phone's Drive app and on Google Drive for desktop?
3. Is Drive for desktop running and syncing on the computer? (Its icon shows sync status.) Pause and resume sync.
4. Stream mode: list the folder again after a minute; make the job folder "Available offline".
5. Wrong folder: photos in "My Drive" root or in "Recent uploads"? The owner moves them into the job's `Photos/` folder in the Drive app (Claude never moves them).

## HEIC photos won't open
iPhones save HEIC by default. Options (PHOTO_READING.md): the owner switches the camera to "Most Compatible" (Settings, Camera, Formats); or, with a yes, install `pillow-heif` in the venv and run `photo_check.py --convert`; on a Mac, `sips` converts a copy without installing anything. Originals are never changed.

## Old photos in a new update
The Job Sheet's "Last update sent" for that job is empty or wrong (an update was sent but its row wasn't set to Sent with a Sent on date). Fix the Updates row with the owner, then redo the update. In future the owner can say "sent 1" after sending from Gmail; Claude also checks Gmail Sent at each run.

## No note this week
Claude never writes "what was done" from photos alone. Ask the owner for one line ("note J-101: ..."), or send the update with only what's known and the gap marked for the owner. If this happens often, suggest the 10-second habit: one dictated line at the end of each site day.

## Audio note found
This kit doesn't transcribe audio files. Ask the owner to dictate the note instead (the phone keyboard's microphone, in the Claude app or the Site notes Doc).

## PDF problems
- "Missing packages": install `reportlab pillow` in the venv (with a yes), SETUP commands table.
- Photo shows "could not be opened" in the PDF: the working copy path is wrong or the file is HEIC; rerun `photo_check.py` and use the paths it prints.
- Over 8 MB: use fewer photos (3 to 4), or the tool's smaller copies (it already shrinks to 1400 px).
- Text runs onto a second page: normal for longer updates. Shorten if the owner wants one page.

## The PDF isn't attached to the Gmail draft
Some Gmail tools can create drafts but not attach files. Options (pick one with the owner, save in RULES.md): the owner attaches the PDF in the Gmail app ("Attach from Drive", the job's `Updates/` folder) before sending; or photos go inline as links to a folder the owner shared with the client themselves; or the owner sends from their computer where attaching is easy. At Level 3, Claude never sends a draft that should have a PDF but doesn't.

## Google Docs notes can't be read
In the synced folder a Google Doc is only a shortcut file. The Drive connector reads its text (if connected); reconnect it and start a new chat. Otherwise switch that job to note route A (tell Claude) or C (text file).

## My business email isn't Gmail
- The kit drafts in Gmail through the official connector. If the owner emails clients from another provider, Claude writes the update text in the REVIEW and saves the PDF; the owner copies them into their own mail app.
- If a Microsoft or other mail connector exists for their plan (if available), tell the owner honestly that this kit's steps are written and tested for Gmail.

## Job Sheet is locked
Excel locks a file while it's open. Ask the owner to close the Job Sheet in Excel (on this computer or another one syncing the same file). Claude retries once after 5 minutes, then notes it in the REVIEW and adds the rows at the next run. Never write to a copy and replace the original.

## Job Sheet formulas show errors or nothing
- Someone typed over a teal formula column: copy the formula back from the row above (or from `templates/Job_Sheet_TEMPLATE.xlsx`).
- Dates typed as text ("next Fri"): retype them as dates.
- More than 300 rows: copy the last formula row down.
- Google Sheets: the formulas used (COUNTIFS, MAXIFS, SUMIFS, TODAY) work there too; old Excel versions before 2019 may not have MAXIFS (the "Last update sent" column). Tell the owner honestly; Microsoft 365 or Google Sheets works.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only writes drafts, PDFs and the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? See "Usage limits".
- Run it once by hand ("do this week's updates now") to see the error, then read `my-business/log.md`.

## Usage limits
Looking at photos uses more Claude usage than reading text. Ways to stay inside the plan: crew upload fewer near-identical shots (5 to 15 per job per week is plenty); the owner puts favourites in `Photos/Send/`; the run looks at the 40 newest photos per job at most; split the run (half the jobs Thursday, half Friday morning); or move to the Max plan.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and the run won't happen.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open at the run time.
- **Habit:** when the owner opens the laptop on the update day, they say "do this week's updates now".

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `my-business/updates/<date>/` and a copy in `Job Updates/_Review/` (opens in the Drive app).
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.

## Drafts aren't showing on the phone
Gmail app, menu, **Drafts**. Drafts sync within a minute or two. Same Google account on phone and computer? Paste updates are never in Gmail; they're in the REVIEW.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## A client asks "is this written by AI?"
Answer honestly in a draft for the owner's approval, for example "I use an assistant to put the weekly update together from my site notes and photos, and I check every one before it goes." The owner can change the wording.

## A client asks for all the photos
The owner decides. Claude can list the job's photo files and, with the owner's OK, the owner shares the folder themselves. Claude never shares folders or sends the whole `Photos/` folder.

## The result was wrong
Ask exactly what was wrong, update RULES.md, the brief or the job card, test once more, and add a line to the change log.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their photos stay in Drive, emails and drafts stay in Gmail, their data stays in `my-business/` and the Job Sheet.

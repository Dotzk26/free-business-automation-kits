# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The regular onboarding check needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "new client: ..." or "check onboarding now".

## My business email isn't Gmail
- The kit reads Gmail or Google Workspace through the official connector. If the owner's mail is elsewhere (Outlook, Yahoo, a hosting mailbox), they can set up **forwarding** of signed or accepted quote emails and client replies to a Gmail address in that provider's own settings. Show them where the setting usually is; they do it. Claude never changes mail settings.
- Replies "from" the business address: Gmail has a "Send mail as" setting the owner can set up themselves (Gmail settings, Accounts). Otherwise drafts are sent from Gmail, or the owner copies them into their usual mail app.
- If a Microsoft or other mail connector exists for their plan (if available), tell the owner honestly that this kit's steps are written and tested for Gmail.

## A connector (Gmail, Calendar or Drive) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat (connector toggle in the chat).
- If access was denied, reconnect and approve the permissions the kit needs (reading mail, creating drafts, reading the calendar, creating folders in Drive).
- If the connector asks for confirmation before sending, that's normal and fine.

## No client folder was made
1. Was the yes seen? Check the log and the tracker for the client. If not: "A yes was missed".
2. Which folder route is in RULES.md? **A (Drive connector):** can the tool still create folders? Some Drive tools can only search and read; then switch to B or C. **B (Drive for desktop):** is the Drive folder still on this computer (`G:` or `~/Library/CloudStorage/GoogleDrive-...`) and signed in? **C (owner makes it):** the REVIEW has the folder list; remind the owner.
3. Does the parent folder still exist with the same name? If the owner renamed or moved it, update RULES.md.
4. Make the folder now (with the owner's OK), add the link to the tracker, note the fix in the change log.

## Copying template files (Google Docs) doesn't work
Files made in Google Docs, Sheets or Slides appear on the computer as small shortcut files (`.gdoc`, `.gsheet`). Copying those shortcuts doesn't make a real copy. Options: use the Drive connector's copy tool (if available); keep template files as Word, Excel or PDF files, which copy normally; or Claude makes the empty folders and the owner uses "Make a copy" in Drive for the 1 or 2 Google files. Tell the owner which one you'll do.

## A yes was missed
1. Find the email by hand (sender, subject, date). Was it in the inbox, or in Spam, Promotions or another mailbox?
2. Is the sender in RULES.md's yes-senders? If the owner's e-sign or quote tool uses a new sender or subject, add it (with the owner's OK).
3. Was it a call, in person or a Messenger, Instagram or WhatsApp yes? Those only reach Claude when the owner says "new client: ..." (CHANNELS.md). Remind the owner kindly.
4. Was the computer off? It's picked up at the next check; if it's older than 7 days, the check lists it for the owner instead of starting it.
5. Start the client now and note the fix in the change log.

## Wrong kickoff times
- Check the calendar in RULES.md is the one with real calls and sessions (and personal busy time if the owner wants that counted).
- Check work hours, minimum notice, kickoff length and buffer in RULES.md.
- Check the time zone in setup-status.md matches the calendar's time zone; for clients abroad, write both time zones.
- All-day events: ask the owner whether they block the day (holidays) or not (reminders).

## Client already sent it but got a reminder
S1 if it was sent. Then find why the item wasn't marked Received: the answer came from a different email, the file had an unexpected name, it was sent on WhatsApp or a call, or the form's email notifications are off. Fix the item in the tracker, add a matching note in RULES.md, and remind the owner to say "Rosa sent her logo" for anything outside Gmail and Drive. O8 always re-checks the tracker and the thread before a reminder goes out; check that step ran in the log.

## Form answers aren't being picked up
- In Google Forms, Responses tab, three dots menu: "Get email notifications for new responses" must be on (the owner clicks).
- Notifications come from Google Forms to the form owner's Gmail. If the form belongs to another Google account, the notifications go there.
- Clients who don't give their email in the form: add a required "Your email" or "Your name" question so Claude can match the answer.

## Check-in date looks wrong
Day-7 and day-30 count from the **Start date** in the tracker, or the **Kickoff date** if there is no start date. If neither is filled, no check-in is due. Ask the owner for the real start date and update the row ("Rosa's start date is March 3").

## Tracker is locked
Excel locks a file while it's open. Ask the owner to close the tracker in Excel (on this computer or another one syncing the same file). Claude retries once after 5 minutes, then notes it in the REVIEW and updates the rows at the next run. Never write to a copy and replace the original. `onboard_tool.py` refuses to write while Excel has the file open.

## Google Sheets can't be edited
Many setups can read Google Sheets but not edit cells. Use the Excel route: `onboarding-tracker.xlsx` inside the owner's Google Drive folder (Google Drive for desktop), which opens in the Google Sheets and Drive apps on the phone.

## The tracker shows formulas as blank in a script
openpyxl reads formulas, not their results. That's why `onboard_tool.py` works out Missing, Next reminder, Day-7, Day-30 and Stage itself, with the same rules as the formulas. Use the tool's `status` command, not raw cell values.

## Drafts aren't showing on the phone
- Gmail app, menu, **Drafts**. Drafts sync within a minute or two.
- Same Google account on phone and computer?
- Paste clients are never in Gmail; they're in the REVIEW and the chat.

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `my-business/onboarding/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Fallback: the owner checks Gmail Drafts once or twice a day.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only makes folders, drafts and the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Check twice a day instead.
- Run it once by hand ("check onboarding now") to see the error, then read `my-business/onboarding/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and checks won't run.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open in work hours.
- **"Check onboarding now" habit:** when the owner opens the laptop, they say "check onboarding now". The check catches up on everything since the last run.

## A client asks for passwords to be emailed, or sends one
Never store or repeat it. Mark "Needs owner", write in the REVIEW "Rosa sent a password by email: please change it and use the platform's invite feature", and don't copy it anywhere. The tracker gets "Access: owner to sort out safely".

## A client asks about the contract, price or scope
"Needs owner", no draft. Claude never explains, changes or interprets the owner's terms.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Gmail sending limits
Gmail has daily sending limits and isn't made for bulk email. This kit only emails the owner's own new clients, with a daily cap (default 30). If Gmail warns about limits, stop sending for the day and tell the owner.

## A client asks "is this automated?"
Answer honestly in the draft for the owner's approval, for example "I use an assistant to help me keep onboarding organised, and I read and approve every message." The owner can change the wording.

## The result was wrong
Ask exactly what was wrong, update RULES.md or the onboarding brief, test once more, and add a line to the change log.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their emails stay in Gmail, drafts stay in Drafts, client folders stay in Drive, and their data stays in `my-business/` and the tracker.

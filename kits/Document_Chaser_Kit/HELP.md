# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The regular arrivals check needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "check arrivals now".

## My practice email isn't Gmail
- The kit reads Gmail or Google Workspace through the official connector. If clients email another provider (Outlook, a hosting mailbox), the owner can set up **forwarding** of client mail to a Gmail address in that provider's own settings, or rely on the Drive folder and portal routes and tell Claude about email arrivals. Claude never changes mail settings.
- Reminders: drafts are made in Gmail. If the owner wants them to come "from" the practice address, Gmail has a "Send mail as" setting the owner can set up themselves (Gmail settings, Accounts). Otherwise the owner copies the draft into their usual mail app.
- If a Microsoft or other mail connector exists for their plan (if available), tell the owner honestly that this kit's steps are written and tested for Gmail.

## A connector (Gmail or Drive) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat (connector toggle in the chat).
- If access was denied, reconnect and approve the permissions the kit needs (reading mail, creating drafts, reading Drive files).

## A file wasn't seen
1. Find it by hand with the owner (which folder, which email, what name, what date).
2. Is it in the client's folder in RULES.md, or a different folder or a subfolder? Add the path.
3. Did it come from a different address (a spouse, an office manager)? Add the co-client to the client's Notes and RULES.md.
4. Is it an image (photo, scan)? The Drive connector may skip images; with a vague name it should be in To confirm. If it's not there either, check the log for that run.
5. Did it come through the portal? Claude only sees portal uploads through notification emails or a synced Drive folder. Add the portal's sender to RULES.md, or the owner tells Claude.
6. Was the computer off? It's picked up at the next check; older than 7 days, add it by hand.
7. Mark the item now (owner's words), and note the fix in the change log.

## Reminder listed a document the client already sent
S1 if it was sent. Then: the file arrived after the draft was written and C7 step 4 (re-check before sending) didn't run, or the file was in To confirm and not answered, or it wasn't matched. Fix the item, answer To confirm items, and check the log shows the re-check step. The owner decides whether to send a short "sorry, we've got it, thank you" note (Claude drafts it for approval).

## Reminder dates look wrong
- Next reminder = Last reminder sent (or First request sent if no reminder yet) + the gap. Check those dates on the client row.
- A gap or maximum on the client row overrides the Start tab.
- No First request sent date: the client shows Not requested and gets no reminders. Log the first request with `log-reminder --number 0`.
- Reminders sent at the maximum: the client shows Owner to call. To start a new round, the owner says so (`update-client` with `--owner-words`), or add a new client row for the new job.

## Tracker is locked
Excel locks a file while it's open. Ask the owner to close the tracker in Excel (on this computer or another one syncing the same file). Claude retries once after 5 minutes, then notes it in the REVIEW and updates at the next run. Never write to a copy and replace the original.

## Google Sheets can't be edited
Many setups can read Google Sheets but not edit cells. Use the Excel route: `Chaser.xlsx` inside the owner's Google Drive folder (Google Drive for desktop), which opens in the Google Sheets and Drive apps on the phone.

## The formulas show errors or old numbers
- Excel: make sure calculation is on (Formulas, Calculation Options, Automatic). Google Sheets recalculates by itself.
- A typed value over a grey formula column breaks that row: Claude restores the formula from `templates/Chaser_TEMPLATE.xlsx` for that cell (same row), after the owner's OK.
- Claude's own numbers come from `chaser_tool.py status`, which doesn't depend on the formulas.

## A password-protected PDF arrived
Claude can't open it and never asks for the password by email. To confirm: "protected file". The owner asks the client by phone for the password, or for an unprotected copy through the portal or folder. Never store the password anywhere.

## A client typed an ID or account number into an email
Don't copy it anywhere. Flag it to the owner (INTAKE.md, "Numbers in email bodies"). The owner decides whether to delete that email. The next reminder adds the friendly "please don't type numbers into email" line.

## A client asks a tax, legal, mortgage or visa question
"Needs owner". No draft for that client until the owner answers. Claude never answers those questions, even if the answer seems obvious.

## A client asks "is this automated?"
Answer honestly in the draft for the owner's approval, for example "I use an assistant to keep track of documents and draft reminders, and I read and approve every email." The owner can change the wording.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only updates the tracker and writes drafts and the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Check once a day instead of twice.
- Run it once by hand ("check arrivals now") to see the error, then read `my-business/chaser/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and checks won't run.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open in work hours.
- **"Check arrivals now" habit:** when the owner opens the laptop, they say "check arrivals now".

## No phone notifications
- Normal when the owner is at the computer: the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `my-business/chaser/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Fallback: the owner checks Gmail Drafts once a day.

## Gmail sending limits
Gmail has daily sending limits and isn't made for bulk email. This kit only writes to the owner's own clients, one at a time, with a daily cap (default 30). If Gmail warns about limits, stop sending for the day and tell the owner.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## A client asks for their data to be deleted
Mark "Needs owner". The owner decides what to delete under their own rules and does it themselves (tracker rows, emails, files). Claude never deletes.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Emails stay in Gmail, drafts in Drafts, documents in Drive and the portal, and their data in `my-business/` and the tracker.

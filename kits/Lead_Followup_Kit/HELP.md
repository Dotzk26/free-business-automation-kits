# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The regular lead check needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "check my leads now".

## My business email isn't Gmail
- The kit reads Gmail or Google Workspace through the official connector. If inquiries arrive at another provider (Outlook, Yahoo, a hosting mailbox), the owner can set up **forwarding** of all mail, or only inquiry mail, to a Gmail address in that provider's own settings. Show them where the setting usually is; they do it. Claude never changes mail settings.
- Replies: if the owner wants replies to come "from" the business address, Gmail has a "Send mail as" setting the owner can set up themselves (Gmail settings, Accounts). Otherwise drafts are sent from Gmail, or the owner copies them into their usual mail app.
- If a Microsoft or other mail connector exists for their plan (if available), tell the owner honestly that this kit's steps are written and tested for Gmail.

## A connector (Gmail, Calendar or Drive) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat (connector toggle in the chat).
- If access was denied, reconnect and approve the permissions the kit needs (reading mail, creating drafts, reading the calendar).
- If the connector asks for confirmation before sending, that's normal and fine; at Level 3 the owner may see an extra prompt.

## A lead was missed
1. Find the email by hand (sender, subject, date). Was it in the inbox, or in Spam, Promotions or another mailbox?
2. Does it match RULES.md's search rules? If a form or booking site uses a new sender or subject, add it.
3. Was it a Messenger, Instagram or WhatsApp lead? Those only reach Claude by the paste route (CHANNELS.md). Remind the owner kindly.
4. Was the computer off at the time? It's picked up at the next check; if it's older than 7 days, add it by hand.
5. Add the lead now, draft the reply, and note the fix in the change log.

## Wrong times offered
- Check the calendar in RULES.md is the one with real bookings (and personal busy time if the owner wants that counted).
- Check work hours, minimum notice, service length and buffer in RULES.md.
- Check the time zone in setup-status.md matches the calendar's time zone.
- All-day events: ask the owner whether they block the day (holidays) or not (reminders).

## Lead replied but still got a follow-up
S1 if it was sent. Then: the reply came from a different email, a different thread, or a paste app (Claude can't see app replies). Add the match rule (L1 step 6) and remind the owner to say "Sarah replied" for app leads. L6 always re-reads the thread before sending; check that step ran in the log.

## Lead sheet is locked
Excel locks a file while it's open. Ask the owner to close the sheet in Excel (on this computer or another one syncing the same file). Claude retries once after 5 minutes, then notes it in the REVIEW and adds the rows at the next run. Never write to a copy and replace the original.

## Google Sheets can't be edited
Many setups can read Google Sheets but not edit cells. Use the Excel route: `leads.xlsx` inside the owner's Google Drive folder (Google Drive for desktop), which opens in the Google Sheets and Drive apps on the phone. If they want a native Google Sheet anyway, the owner can import the file themselves later; Claude then keeps the Excel file as the working copy.

## Drafts aren't showing on the phone
- Gmail app, menu, **Drafts**. Drafts sync within a minute or two.
- Same Google account on phone and computer?
- Paste leads are never in Gmail; they're in the REVIEW and the chat.

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `my-business/leads/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Fallback: the owner checks Gmail Drafts a few times a day, or a Drive copy of the REVIEW.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only writes drafts and the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Check every 2 hours instead of every hour.
- Run it once by hand ("check my leads now") to see the error, then read `my-business/leads/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and checks won't run.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open in work hours.
- **"Check my leads now" habit:** when the owner opens the laptop, they say "check my leads now". The check catches up on everything since the last run.

## Gmail sending limits
Gmail has daily sending limits and isn't made for bulk email. This kit only replies to people who wrote in, with a daily cap (default 30). If Gmail warns about limits, stop sending for the day and tell the owner.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## A lead asks "is this a bot?"
Answer honestly in the draft for the owner's approval, for example "I use an assistant to help me reply faster, and I read and approve every message." The owner can change the wording.

## A lead asks for their data to be deleted
Mark "Needs owner". The owner decides and deletes it themselves (sheet row, emails). Claude never deletes.

## The result was wrong
Ask exactly what was wrong, update RULES.md or the business brief, test once more, and add a line to the change log.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their emails stay in Gmail, drafts stay in Drafts, their data stays in `my-business/` and the lead sheet.

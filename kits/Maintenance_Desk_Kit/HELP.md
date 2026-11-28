# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The regular desk check needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "check maintenance now".

## My email isn't Gmail
- The kit reads Gmail or Google Workspace through the official connector. If requests arrive at another provider (Outlook, Yahoo, a hosting mailbox), the owner can set up **forwarding** of all mail, or only repair mail, to a Gmail address in that provider's own settings. Show them where the setting usually is; they do it. Claude never changes mail settings.
- Replies: if the owner wants replies to come "from" their usual address, Gmail has a "Send mail as" setting the owner can set up themselves (Gmail settings, Accounts). Otherwise drafts are sent from Gmail, or the owner copies them into their usual mail app.

## A connector (Gmail, Calendar or Drive) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat (connector toggle in the chat).
- If access was denied, reconnect and approve the permissions the kit needs (reading mail, creating drafts, reading and creating calendar events).

## A request was missed
1. Find the message by hand (sender, subject, date). Was it in the inbox, or in Spam, Promotions or another mailbox?
2. Does it match RULES.md's search rules? A new tenant address, a contractor's new email, or a request with unusual words: add a rule.
3. Was it a form request? Check the "Repair request (form)" emails are still arriving (below).
4. Was it from Airbnb, Booking.com, WhatsApp or a text? Those only reach Claude by the paste route (CHANNELS.md). Remind the owner kindly.
5. Was the computer off at the time? It's picked up at the next check; if it's older than 7 days, add it by hand.
6. Run the emergency check on it now, add the job, draft the acknowledgment, and note the fix in the change log.

## Form responses aren't reaching Gmail
- Send one test response through the form link.
- Script editor, Triggers: is the `onFormSubmit` trigger still there, "From form", "On form submit"? If not, the owner adds it again (`templates/request-form-template.md`, step 4).
- Script editor, Executions: does a run show an error? "Authorization required": the owner runs the authorization again (step 5). They click Allow; Claude never types passwords.
- Check Gmail's Spam folder and any filter that skips the inbox.
- Google has daily limits on emails sent by scripts; normal repair traffic stays far below them, but if the limit is hit, responses still sit in the form's Responses tab for the owner to paste.

## Sheet is locked
Excel locks a file while it's open. Ask the owner to close the sheet in Excel (on this computer or another one syncing the same file). Claude retries once after 5 minutes, then notes it in the REVIEW and adds the rows at the next run. Never write to a copy and replace the original.

## Google Sheets can't be edited
Many setups can read Google Sheets but not edit cells. Use the Excel route: `Maintenance.xlsx` inside the owner's Google Drive folder (Google Drive for desktop), which opens in the Google Sheets and Drive apps on the phone. If they edit it on the phone, Drive syncs the change back; if the phone app offers to convert it to Google Sheets format, the owner should keep it as an Excel file so Claude can keep updating it.

## Calendar events can't be created
- Check the Calendar connector is connected and can create events (some connections only read). Reconnect and allow event creation.
- Fallback: run `maintenance_tool.py ics SHEET --out reminders.ics` to make a calendar file, and guide the owner to import it themselves (Google Calendar on a computer: Settings, Import & export, Import, choose the file and the calendar). Note in the Preventive tab "imported from .ics on [date]".
- Never share or change calendar settings.

## Follow-ups at the wrong time
- Check the Start tab follow-up days (Emergency, Urgent, Normal, Low) match RULES.md.
- Check Last update is being set when contractors reply (`update` sets it to today). A job with an old Last update will show "Follow up".
- A Scheduled job only shows "Follow up" after its Scheduled for date. If the date is missing, add it.
- Check the Start tab's Today cell is still `=TODAY()`.

## Costs look wrong in the monthly summary
- Costs count by **Done date**, not Date in. A job done on the 1st counts in the new month.
- Check the "Not matched to a unit" row: the Property or Unit spelling in Requests must match the Units tab exactly.
- Done jobs with no cost show in the summary's "To check" list. Costs come only from invoices or receipts.

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `my-business/desk/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Because notifications can fail, tenants and guests must always call emergency services directly for emergencies (EMERGENCIES.md). Remind the owner.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only logs, drafts and writes the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Check every 2 hours instead of every hour.
- Run it once by hand ("check maintenance now") to see the error, then read `my-business/desk/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and checks won't run.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open in work hours.
- **"Check maintenance now" habit:** when the owner opens the laptop, they say "check maintenance now". The check catches up on everything since the last run.

## Python or the tool won't run
- Windows: `"<kit>\my-business\.venv\Scripts\python" "<kit>\my-business\desk\maintenance_tool.py" open "<sheet>"`. Mac: `.venv/bin/python`.
- "No module named openpyxl": reinstall it into the kit's .venv (SETUP table), with the owner's yes.
- "not found" after installing Python: close and reopen the Claude app (Windows) or open a new terminal (Mac).
- winget not available (Windows): ask the owner to update "App Installer" from the Microsoft Store, or give them the official python.org download link.

## Gmail sending limits
Gmail has daily sending limits and isn't made for bulk email. This kit only writes to people involved in a job, with a daily cap (default 30). If Gmail warns about limits, stop sending for the day and tell the owner.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## A tenant or guest asks "is this a bot?"
Answer honestly in the draft for the owner's approval, for example "I use an assistant to keep track of repairs, and I read and approve every message." The owner can change the wording.

## A tenant asks for their data to be deleted, or what you hold
Mark "Needs owner". The owner decides and deletes it themselves (sheet row, emails). Claude never deletes.

## A contractor sends a quote or asks for approval to go ahead
Put it in the REVIEW as a question ("Ray quotes 380 for J-0042. Approve?"). Claude never accepts or approves; the owner replies to the contractor (Claude can draft the reply after the owner decides). For several quotes, see the bonus `BONUS_quote_side_by_side.md`.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their emails stay in Gmail, drafts stay in Drafts, calendar reminders stay on the calendar (the owner can delete them), their data stays in `my-business/` and the maintenance sheet.

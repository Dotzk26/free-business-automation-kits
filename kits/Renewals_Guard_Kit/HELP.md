# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The weekly check and monthly summary need the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything still runs by hand: the owner says "check my renewals now" once a week and "monthly summary" on the 1st. Calendar reminders still reach them on their own.

## A connector (Gmail, Drive or Calendar) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat (connector toggle in the chat).
- If access was denied, reconnect and approve the permissions the kit needs (reading mail and files, creating drafts, reading the calendar, and creating events if available).

## The calendar connector can't create events
Normal on some setups. Use Route B: `deadlines_tool.py ics` writes a calendar file with the approved reminders. See "Importing the calendar file". Tell the owner honestly that new reminders come as a small new file to import each time.

## Importing the calendar file
The owner does it once per file (Claude never changes calendar settings):
- **Google Calendar (computer):** calendar.google.com, Settings (gear), Import and export, Import, choose the `.ics` file from `my-business/reminders/`, pick the calendar, Import.
- **Outlook:** File, Open and export, Import/Export, "Import an iCalendar (.ics)", choose the file. Or in Outlook on the web: Add calendar, Upload from file.
- **Apple Calendar (Mac):** File, Import, choose the file, pick the calendar.
Each file only holds new reminders, so importing it doesn't double up the old ones. If they import the same file twice by mistake, some calendars show duplicates; the owner can delete the extras (Claude never deletes events).

## A document can't be read
Work through DOCUMENTS.md, "Photos and scans":
- Drive photo or scan: the Drive connector skips images; open it from the synced folder instead.
- Not yet downloaded (Drive "stream" mode): make the `Renewals Guard` folder available offline, wait, list again.
- HEIC or huge photo: convert or shrink a **copy**.
- Scanned PDF with no text layer: open the page as an image, or ask the owner for a clearer copy or the issuer for a PDF (draft pattern 3).
- Still nothing: the owner types one line ("permit expires 31 Jan 2027"). Source: owner said.

## A date was read wrong
S3 (S1 if a reminder or draft went out on the wrong date and the owner acted on it). Fix the row with `update` (Verified is cleared), ask the owner to verify again, then check: did the document have two dates? Is the date style in the brief right (day/month vs month/day)? Add a line to RULES.md ("this insurer prints the start date first").

## The notice period looks wrong
- Months or weeks converted to days: show the clause and ask the owner to confirm the number (1 month counted as 30 days).
- "Before the renewal date" with no number: leave it blank and flag it.
- Never decide what a clause means. The owner checks with the vendor or an adviser.

## Sheet is locked
Excel locks a file while it's open (the tool sees a `~$` lock file and refuses to write). Ask the owner to close the sheet in Excel (on this computer or another one syncing the same file). Try once more after 5 minutes, then note it in the REVIEW and add the rows at the next run. Never write to a copy and replace the original.

## The sheet shows #VALUE! or wrong statuses
- Someone typed text in a date or number column (for example "end of March" in Expiry, "3 months" in Notice period). Put the words in Notes and a proper date or number in the column.
- A formula cell was typed over. Copy the formula down from the row above (grey columns I, J, K, N, W), or rebuild the sheet from the template (SUPPORT L4).
- Status counts from the **Today** cell on the Start tab: it must be `=TODAY()`.

## Google Sheets can't be edited
Many setups can read Google Sheets but not edit cells. Use the Excel route: `Deadlines.xlsx` inside the owner's Google Drive folder (Google Drive for desktop), which opens in the Google Sheets and Drive apps on the phone. The formulas work in both.

## Reminders didn't appear
- Route A: check the event exists in the right calendar for that date (the Reminders log says which). Is the calendar visible on the phone?
- Route B: was the file imported? Into which calendar?
- Only verified rows get reminders. Is the row still "Check date"?

## A draft went to the wrong address or has a wrong detail
S1 only if the owner already sent it. Fix the draft, note the right contact in RULES.md, and check the vendor's own latest email for the address. Claude never sends, so a wrong draft that wasn't sent is S3.

## The owner wants Claude to renew, pay or cancel for them
Explain kindly: this kit never touches money or accounts, because a wrong click can cost a policy, a license or money. Claude prepares everything (the date, the clause, the email draft, the reminder); the owner does the final step in their own account. Offer the cancellation draft (pattern 2) if the vendor accepts email.

## The owner asks "do I need this license?" or "can I cancel?"
Say honestly that's legal or compliance advice, which the kit doesn't give. Show the exact clause or the issuer's own wording if it's in their documents, and suggest the licensing office, the vendor, their broker, accountant or a lawyer.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only reads, writes lists and drafts, and never sends or pays.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission or mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time?
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Run it at a quieter time.
- Run it once by hand ("check my renewals now") to see the error, then read `my-business/guard/log.md`.

## No phone notifications
- Normal when the owner is at the computer: the notification tool may skip the push if they're using Claude there. The REVIEW and summary files are always in `my-business/guard/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.

## Sign-in page, verification code or captcha appeared
Stop and ask the owner to log in or enter the code themselves. Never type it for them. This kit never needs vendor or government portals; if a date is only inside a portal, the owner looks it up and tells Claude.

## A suspicious renewal email or letter
Domain "renewal" letters from companies the owner never used, urgent "pay now or lose your license" emails, links to unknown payment pages: don't add, don't click. Put it in Please check as "possible scam, check with the real company using the contact details on your own documents".

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their documents stay where they were, the sheet stays, calendar events stay (they can remove them), drafts stay in Gmail Drafts.

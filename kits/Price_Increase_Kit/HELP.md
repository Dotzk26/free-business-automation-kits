# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The daily reply check needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "check replies now" once or twice a day.

## My business email isn't Gmail
- The kit drafts and sends through Gmail or Google Workspace with the official connector. If the owner emails clients from another provider, they can set up Gmail's "Send mail as" with their business address themselves (Gmail settings, Accounts), or Claude writes each notice in a file and the owner copies it into their own email. Claude never changes mail settings.
- If a Microsoft or other mail connector exists for their plan (if available), tell the owner honestly that this kit's steps are written and tested for Gmail.

## I can't find the export in my app
- Search the app's own help center for "export clients", "export products and services", "export recurring invoices" or "export subscriptions" together with the owner. Menus change; don't guess a path.
- A client export without rates: ask for recurring invoices, memberships or the last invoice per client, or have the owner type the rates for their regular clients.
- If the app can't export, use the owner's own sheet or a typed list. Start with the clients who matter most.
- Never log in to the app for the owner and never type their password.

## The export looks wrong (dates, columns, prices)
- Dates like 03/04/2025: confirm day/month or month/day with the owner and save it in RULES.md ("Import mapping").
- Prices with currency signs or tax: ask whether the list prices include tax, and keep the same basis everywhere (notices say the price the client actually pays, the way the owner normally quotes it).
- Several lines per client (one per invoice): use the most recent recurring rate, and ask when two lines disagree.
- Columns renamed since last time: update the import mapping in RULES.md and re-read.

## A client wasn't told
1. Find the client in the sheet. Not there: were they in the export? Were they taken out as "not current"?
2. In the sheet: check the status. Needs new rate (owner hasn't decided their rate), Missing info (no start date), Tell in person (no email or Do not email), Left out, "Check first" in Notes, or still waiting for the owner's approval.
3. Fix the cause with the owner, add a line to the change log, and draft the notice now. Check that their start date still gives them their full notice (the formula moves it later if needed) and say so in the REVIEW.

## Wrong price in a notice
S1 if it was sent. Then compare three places: the price plan, the Prices tab New price, and the client's row (per-client new rate, current rate). Typical causes: a per-client rate the owner said in chat but nobody wrote down, a client on an old rate who got the list price, a price plan changed after drafts were made. Fix the sheet only to match what the owner decided. If a wrong price went out, **the owner decides** what to do (honor it, correct it, or explain); draft their message for their OK. Habit: every draft's prices are re-checked against the sheet just before sending (P9 does this; check that step ran).

## Wrong start date
S1 if it was sent. Check: the change date on the Start tab, the client's Notice sent date (the real one, not the planned one), Contract notice days on their row, Grandfather until (a real date, not text). The formula takes the latest of the change date, notice plus notice days, and the day after Grandfather until. A missing contract term is the usual cause: ask the owner, enter it, and draft a short date update for the owner's OK.

## Reminder to a client who cancelled
S1 if it was sent. The cancellation came by phone or another channel and wasn't logged before the reminder went out. Fix: Outcome "Cancelled" on that row and a Log line. Habit: the owner tells Claude ("Ben cancelled"), and P9 re-reads the sheet and the thread just before sending. The owner decides whether to send a short apology.

## Reply sorted wrong
- Read the reply again with the owner. "Fine, but can we talk?" is a question, not OK. "I'll think about it" is a question. "Can't afford it" is "Wants to cancel" until the owner speaks to them.
- Add the wording to RULES.md ("Reply sorting examples") so it's sorted right next time.
- When unsure, Claude always sorts a reply as "Question" and puts it at the top of the REVIEW. Never as OK.

## The owner wants to change a price after notices went out
Stop and explain: clients were already told a price. Options are the owner's: keep it, send a correction (lower is usually simple; higher needs care and a fresh notice period), or treat some clients differently. Draft whatever they decide for their OK. Never change it quietly.

## Sheet is locked
Excel locks a file while it's open. Ask the owner to close the sheet in Excel (on this computer or another one syncing the same file). Claude retries once after 5 minutes, then notes it in the REVIEW and updates the sheet at the next run. Never write to a copy and replace the original.

## Formulas broken
- A formula cell was typed over: copy the formula back from the row above (the grey header columns). Never rebuild the whole sheet for one cell.
- Dates stored as text show odd results ("Missing info", no start date): retype them as dates.
- Google Sheets shows an error after import: check the sheet's locale (date format) in the owner's Google Sheets settings; the owner changes it.

## Google Sheets can't be edited
Many setups can read Google Sheets but not edit cells. Use the Excel route: `Price_Review.xlsx` inside the owner's Google Drive folder (Google Drive for desktop), which opens in the Google Sheets and Drive apps on the phone.

## Drafts aren't showing on the phone
- Gmail app, menu, **Drafts**. Drafts sync within a minute or two.
- Same Google account on phone and computer?
- Paste replies are never in Gmail; they're in the REVIEW and the chat.

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `my-business/price-review/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Fallback: the owner checks Gmail Drafts after each check.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only writes drafts, the sheet and the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Run the reply check once a day instead of twice.
- Run it once by hand ("check replies now") to see the error, then read `my-business/price-review/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and checks won't run.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open in work hours.
- **"Check replies now" habit:** when the owner opens the laptop, they say "check replies now".

## Gmail sending limits
Gmail has daily sending limits and isn't made for bulk email. This kit sends personal notices to the owner's own clients only, with a daily cap (default 30), spread over days when there are many. If Gmail warns about limits, stop sending for the day and tell the owner.

## Bounced notice
The email is wrong or old. Note "Email bounced" on the row and in the Log; the client moves to the "tell in person" list. Never guess a new address. Their start date counts from when they're actually told.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## A client asks "is this automatic?"
Answer honestly in the draft for the owner's approval, for example "I use an assistant to keep track of everyone's dates, and I read and approve every email." The owner can change the wording.

## A client asks for their data to be deleted
Mark "Needs owner". The owner decides and deletes it themselves (sheet row, emails). Claude never deletes.

## The result was wrong
Ask exactly what was wrong, update RULES.md, the reply templates, the sheet settings or the business brief, test once more, and add a line to the change log.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their emails stay in Gmail, drafts stay in Drafts, their data stays in `my-business/` and the sheet. Notices already sent can't be unsent; the owner decides whether to send a follow-up message.

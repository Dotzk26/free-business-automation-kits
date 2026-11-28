# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The daily check needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "check my invoices" in the morning and later "send today's approved reminders".

## Gmail connector isn't finding invoices
1. Is the connector on for this chat? (Connector toggle in the chat; after connecting, start a **new chat**.)
2. Is it the right Google account, the one they send invoices from?
3. Try wider search words: `in:sent (invoice OR inv OR bill OR statement OR receipt)`; then look at one real invoice email with the owner and copy its subject pattern into RULES.md.
4. Invoices sent from an invoicing tool (not from Gmail) won't be in Sent. Use that tool's export instead (SETUP Stage 2).
5. Figures only in a PDF attachment: ask the owner to save those PDFs to `Get Paid/Invoice PDFs/`.

## Reading invoice PDFs
- Text PDFs: read with `pypdf` in the kit venv.
- Scanned PDFs (photos of paper): no text layer. Look at the page as an image if you can open it, or ask the owner for the figures. Mark the row "Check" either way.
- Never copy bank or card numbers from a PDF into the sheet.

## The sheet won't save
- **Open in Excel:** a lock file `~$Invoices.xlsx` sits next to it. Ask the owner to close Excel, or try again at the next run. Never delete the lock file.
- **Google Drive for desktop paused or signed out:** open it (icon near the clock or in the menu bar) and check it says up to date.
- **Saved but the phone shows the old version:** Drive can take a minute to sync. Pull to refresh in the Drive app.
- **Native Google Sheet but no edit tool:** explain and switch to the Excel file option (SHEET_SETUP.md, option A).

## Reminded someone who already paid
1. If it was sent: S1 in SUPPORT.md. The owner decides whether to send a short "please ignore, thank you for paying" note (drafted only if they ask, approved like any other email).
2. Mark the invoice Paid and log it.
3. Prevent: the owner tells Claude "paid" the same day; if their payment app emails them, add that sender to RULES.md as a hint (P7).

## A stop request was missed
1. S1: pause tasks, mark the client Stop for all invoices.
2. Find why: reply sent to a different thread, from a different address, or in another language. Add the client's other addresses to the Clients tab.
3. Tell the owner plainly. Never send another reminder to that client.

## Wrong send time
- Check the time zone in setup-status.md and the OK hours in RULES.md.
- Check the scheduled task's cron uses the owner's local time.
- If the owner travels: update the time zone, or keep the business's home time zone and say so.

## Invoices in several currencies
- Keep each invoice in its own currency. Totals are per currency. Never convert or add currencies together.

## Due date missing on invoices
- Use the owner's standard terms from the brief (issue date + N days) and write "due date estimated" in Notes. The row stays "Check" until the owner confirms.

## A client wants to pay in parts, or disputes the amount
- On hold. Pass it to the owner. Claude doesn't agree to plans or changes. When the owner decides, update the sheet (Part paid, new due dates) and the client rules.

## An email asks to change bank or payment details
- Possible invoice fraud. Change nothing, send nothing, and flag it at the top of the REVIEW. Suggest the owner checks with the client using a phone number they already know.

## The owner wants stronger wording, late fees or "legal" language
- Explain kindly: the kit stays polite and factual, and only mentions fees that are in the brief and the client's contract. "Check local rules and your contract", and speak to a professional for anything beyond a reminder.

## A connector (Gmail or Google Drive) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat.
- If access was denied, reconnect and approve the permissions the kit needs. The owner signs in themselves.

## Gmail drafts don't appear (Level 2)
- Check the Drafts folder of the right account. Some connectors put replies in the thread's draft; open the original invoice email.
- If drafts can't be created at all, the REVIEW has the full text: the owner copies it into a reply and sends.

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `my-business/getpaid/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Fallback: email to self, or the owner checks the `Get Paid` folder in the Drive app each morning.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only prepares drafts (or only sends what the owner approved).
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Unlikely for this kit; check for limit messages.
- Run it once by hand to see the error, then read `my-business/getpaid/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and tasks won't run.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open at task times.
- **"Run it now" habit:** when the owner opens the laptop, they say "check my invoices". The check catches up (one step per invoice, never a burst).

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to sign in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## The result was wrong
Ask exactly what was wrong, update RULES.md or the brief, test once more, and add a line to the change log.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their sheet stays where it is, their emails in Gmail, their data in `my-business/`.

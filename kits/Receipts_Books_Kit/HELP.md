# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The nightly run needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "do my receipts" and Claude runs R1 to R7 once.

## Receipts not showing on the computer
1. **On the phone:** open the Google Drive app and check the upload finished (not "waiting for Wi-Fi" or "paused").
2. **On the computer:** open Google Drive for desktop (icon near the clock or in the menu bar) and check it says up to date and is signed in to the **same** Google account as the phone.
3. Check the files are in `Receipts and Books/Receipts Inbox` (not in "My Drive" root, "Computers" or the phone's Photos app).
4. If the folder streams, files download when opened; make `Receipts and Books` available offline for the nightly run.
5. Still missing: use the Drive connector to search for the file by name (to find where it went), then ask the owner to move it into the inbox.

## Can't open a receipt image
Follow `READING_SETUP.md`, "If images can't be read", one step at a time. In short: is the file really downloaded; is it HEIC (convert a copy, or the owner switches the camera to "Most Compatible"); is it huge (smaller copy); can your file-reading tool open images in this session at all (if not: Route B scan to PDF, Route C email). Never fall back to reading photos through the Drive connector; it skips images.

## Receipt read wrong
- **Faded or crumpled:** ask for a retake (flat, bright, whole receipt) or a scan (Route B). Thermal paper fades; snap the same day.
- **Long receipt:** two photos (`-1`, `-2`) or a scan.
- **Two totals** (subtotal, total, amount tendered, change): the total paid is the one after tax and discounts, before "change". If unclear, Please check.
- **Day and month swapped:** check the date style in RULES.md; fix the rows the owner names.
- **Vendor name odd** (a company name instead of the shop name): add a vendor rule mapping it to the name the owner knows.
Add a line to RULES.md for any repeat issue.

## E-receipts not found
- Is the Gmail connector connected and turned on in this chat? New connectors need a **new chat**.
- Are receipts forwarded or labeled the way RULES.md says (label name exactly)? The owner creates Gmail labels and filters themselves; show them where (Gmail settings, Filters and blocked addresses). Claude never creates filters or forwarding rules.
- Receipt only as an image inside the email, or as an attachment the connector can't read: ask the owner to save the PDF or image to `Receipts Inbox` instead.

## The sheet is locked or "in use"
Excel keeps a file locked while it's open (a `~$` file appears next to it). Ask the owner to close it on the computer. Tonight's rows wait in `my-business/books/pending-rows.csv` and are added at the next run. If a `~$` file stays after Excel is closed, it's left over; the owner can delete that small `~$` file themselves.

## Sheet not updating on the phone
- Drive for desktop must finish syncing (check it says up to date).
- On the phone, close and reopen the file; pull down to refresh the Drive app.
- If the owner edited the file on the phone at the same moment Claude wrote it, Drive may keep two versions ("conflict" copy). Tell the owner; keep both; merge the owner's changes by hand with their OK. Prevent it: the nightly run is at a time the owner isn't editing.

## Opening the Excel file in Google Sheets
Google Sheets can open and edit Excel files directly (Office editing, if available on their account). If it shows "convert to Google Sheets" instead, the owner can still view it; editing happens on the computer (Excel, or any free spreadsheet app) or through Claude ("mark rows 41 to 50 as checked"). Don't convert it to a Google Sheet unless the owner chose sheet route B; a converted copy would split the books into two files.

## Totals look wrong
1. Run the R9 sanity check: amounts or dates stored as text, blank categories, a duplicate Entry ID.
2. Remember: rows with status "Possible duplicate" or "Excluded" are left out of totals on purpose.
3. Check the Monthly Summary's year cell (Start here tab) matches the rows' year.
4. Check that no one typed over a formula in the Monthly Summary. If so, copy the formula back from the template (with the owner's OK).

## Foreign currency receipts
The original amount and currency go in "Original amount and currency"; Amount stays blank and the row is Please check "foreign currency". The owner (or accountant) types the home-currency amount, for example from the card statement. Claude doesn't look up exchange rates as fact.

## A connector (Google Drive or Gmail) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat (connector toggle in the chat).
- If access was denied, reconnect and approve the permissions the kit needs.

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The summary file is always in `Books/Summaries/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone (if available).
- Fallback: email to self (if the Gmail connector is set up), or the owner checks `Books/Summaries/` in the Drive app.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only reads receipts and adds rows to their own sheet.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Smaller catch-up batches.
- Run it once by hand ("do my receipts") to see the error, then read `my-business/books/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and tasks won't run.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open at task times.
- **"Run it now" habit:** when the owner opens the laptop, they say "do my receipts". The run catches up on everything in the inbox.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool.

## Drive storage nearly full
Receipts are small, but backups and photos add up. Tell the owner; they can clear old backups or buy more storage themselves. Claude never deletes receipts or backups.

## The owner asks a tax question
"Is this deductible?", "Can I claim my phone?", "How much tax will I pay?": kindly say it's a question for their accountant, and offer to add it to the month-end pack's open items so they remember to ask. Never answer it as fact.

## The result was wrong
Ask exactly what was wrong, fix the named rows with the owner's yes, update RULES.md or the brief, test once more, and add a line to the change log.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their receipts stay in Drive, their sheet and backups in `Books/`, their settings in `my-business/`.

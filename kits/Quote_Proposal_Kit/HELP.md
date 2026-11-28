# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The regular quote check needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "check my quotes now" or "quote this for me".

## My business email isn't Gmail
- The kit reads Gmail or Google Workspace through the official connector. If requests arrive at another provider, the owner can set up **forwarding** to a Gmail address in that provider's own settings. Show them where the setting usually is; they do it. Claude never changes mail settings.
- Replies "from" the business address: Gmail has a "Send mail as" setting the owner can set up themselves. Otherwise the owner copies the draft into their usual mail app.
- If a Microsoft or other mail connector exists for their plan (if available), tell the owner honestly that this kit's steps are written and tested for Gmail.

## A connector (Gmail or Drive) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat.
- If access was denied, reconnect and approve the permissions the kit needs (reading mail, creating drafts, reading Drive files).

## Claude can't read my price list
- **Google Doc or PDF in Drive:** the Drive connector reads the text. If it returns nothing, the file may be a scanned image: ask the owner for the original file, or export it again as a text PDF, or put a copy on this computer.
- **.docx on this computer:** read with python-docx from `my-business/.venv`. Tables are read row by row; check the item count with the owner.
- **PDF on this computer:** open it directly, or extract the text with pypdf. Scanned PDFs (photos of paper): Claude can look at the pages, but read every price back to the owner and get a yes for each one.
- **Spreadsheet:** read with openpyxl (Excel) or the Drive connector (Google Sheets).
- **Nothing written down:** build the price book by interview (Q2, "No written price list").

## Claude can't see my photos
The Drive connector reads text, not images. Put photos in `my-business/quotes/inbox/` on this computer, or in a Google Drive folder synced by Google Drive for desktop, and tell Claude the file names. Claude never measures or prices from a photo alone.

## Wrong price in a quote
1. S1 if it was sent (SUPPORT.md). Otherwise S3.
2. Find the line: which price book item was matched? Was it the wrong item, an old price, a "starts at" shown as fixed, a past proposal's price, or a unit mix-up (per m2 vs per room)?
3. Fix the cause: update the price book (owner says yes to the exact line), add a matching note in RULES.md ("'deck repair' means item D-03, never D-01"), or tighten Q3.
4. Redo the quote as v2 and mark v1 Superseded. Never edit a sent quote in place.

## Totals or tax look wrong
- Re-run `my-business/quotes/quote_tool.py` on the quote's `lines.json` and compare with the document.
- Check: rounding (per line or on the total, as the owner does it), tax applied to which lines, tax added once, discounts before or after tax (as the price book says), deposit percentage of which amount.
- Test the tool on 3 past quotes the owner sent and confirm the results match theirs before using it again.

## The template looks wrong
- Did someone rename or delete a `{{FIELD}}` in the template? Compare with `templates/template-fields.md`.
- Word sometimes splits a field into pieces when it's edited by hand, so `{{CLIENT_NAME}}` isn't found. Retype the field in one go in Word, or copy a fresh template from `templates/` and redo the business details.
- Line items go into the first table that has `{{ITEM}}` in a row. Keep that row.
- Keep a backup of the owner's template in `my-business/templates/backup/` before any change.

## Make a PDF
- If Word is installed (Windows), Claude can export through Word with the owner's yes. If LibreOffice is installed: `soffice --headless --convert-to pdf --outdir "<quote folder>" "<file>.docx"`.
- If neither is installed: the owner opens the .docx (Word, Google Docs or Pages) and uses Save as or Download as PDF, or sends the .docx. Installing LibreOffice (free, from libreoffice.org) is optional and needs a yes.

## A request was missed
1. Find the email by hand (sender, subject, date). Inbox, Spam, Promotions or another mailbox?
2. Does it match RULES.md's search rules? Add a new form sender or wording.
3. Was it a Messenger, Instagram or WhatsApp request, or a phone call? Those only reach Claude by the paste route (CHANNELS.md).
4. Was the computer off? It's picked up at the next check; if older than 7 days, add it by hand.
5. Add the request now, draft the quote, and note the fix in the change log.

## Client replied but still got a check-in
S1 if it was sent. Then: the reply came from a different email, a different thread, or a paste app (Claude can't see app replies). Add the match rule and remind the owner to say "Priya replied" for app requests. Q6 always re-reads the thread before sending; check that step ran in the log.

## Tracker is locked
Excel locks a file while it's open. Ask the owner to close it (on this computer or another one syncing the same file). Claude retries once after 5 minutes, then notes it in the REVIEW and updates at the next run. Never write to a copy and replace the original.

## Google Docs or Sheets can't be edited
Many setups can read Google Docs and Sheets but not create or edit them. Use the Word and Excel route: files saved in the owner's Google Drive folder (Google Drive for desktop) open in the Drive, Docs and Sheets apps on the phone.

## No phone notifications
- Normal when the owner is at the computer: the notification tool may skip the push. The REVIEW file is always in `my-business/quotes/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Fallback: the owner checks Gmail Drafts a few times a day, or a Drive copy of the REVIEW.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only writes quote drafts and the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission, then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time?
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Check less often.
- Run it once by hand ("check my quotes now") to see the error, then read `my-business/quotes/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and checks won't run.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** keep it open in work hours.
- **"Check my quotes now" habit:** when the owner opens the laptop, they say "check my quotes now". The check catches up on everything since the last run.

## A client asks for a discount or a lower price
Never offer one that isn't in the price book. Mark "Needs owner" with a one-line summary; the owner decides. If the owner gives a discount, save it in that quote's `notes.md` and make a v2.

## A client asks a legal or contract question
"Needs owner", no draft. Claude doesn't interpret terms or say what is binding.

## A client asks "is this written by a bot?"
Answer honestly in the draft for the owner's approval, for example "I use an assistant to help prepare quotes, and I check and approve every one myself." The owner can change the wording.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their emails stay in Gmail, drafts stay in Drafts, their quotes, price book and tracker stay in `my-business/`.

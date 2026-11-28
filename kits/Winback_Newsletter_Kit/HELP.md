# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The monthly routine needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "do my newsletter now" or "run my win-back check now".

## The export won't read
1. Is the file open in Excel? Ask the owner to close it.
2. Ask for a **CSV** export instead of Excel if the tool offers it.
3. Odd characters (names with accents look broken): read the CSV as UTF-8, then try UTF-8 with BOM, then the system's default; note what worked in RULES.md.
4. Semicolons instead of commas (common in some countries): set the delimiter in `list_tool.py`.
5. Several header rows or a title line on top: skip lines until the real header row; note it in RULES.md.
6. Still stuck: ask the owner to open the file and tell you what the first row says, then update the column map.

## Dates are wrong
- **Day and month swapped** (03/04/2026 could be 3 April or March 4): check a few rows where the day is over 12, decide the format, and save it in RULES.md. Ask the owner if unclear.
- **Old export:** if the export is weeks old, recent visits are missing and active customers look lapsed. Ask for a fresh export; never send win-back emails from an export older than 2 weeks without telling the owner.
- **No last date column:** ask for an orders or appointments export (SOURCES.md) and work out the last date from it.

## Someone got an email after unsubscribing
**This is S1** (SUPPORT.md, emergency stop). Then:
1. Add them to do-not-email.csv now, if not already.
2. Find how they slipped through: the unsubscribe happened in the newsletter app and wasn't exported; they replied "stop" to Gmail while Gmail wasn't connected; they have two email addresses; the segment file was made before the opt-out and imported later.
3. Fix: ask the owner to export unsubscribes from the app before every send (add it to the material reminder); re-check segment files right before the owner imports them; in the app, the owner can also exclude unsubscribed contacts, which most apps do automatically.
4. The owner decides whether to send a short apology (draft it for approval).

## The first name shows as code (for example `*|FNAME|*` in the email)
The merge tag doesn't match the app, or the owner pasted it into a place that doesn't support it (some subject line fields do, some don't). Check SENDING.md, "Merge tags", and the app's help. Fix the tag in RULES.md. For safety, write subject lines without the name if unsure.

## Claude can't see my photos
- The Drive connector reads text from Docs, Sheets and PDFs but skips images. To let Claude look at photos, the material folder must be **on this computer**: Google Drive for desktop syncing that folder, or the owner copies photos into `my-business/newsletter/material/<YYYY-MM>/`.
- Drive for desktop "streaming" mode: files open on demand, which is fine; if a photo won't open, the owner can right-click the folder and make it available offline.
- Very large photos or unusual formats (HEIC from iPhones): ask the owner to export as JPG, or describe them in notes.txt.
- Fallback: the owner writes one line per photo in notes.txt.

## The newsletter app won't import the segment file
- Check the file has a header row: `first name, email`.
- Some apps want the column called "Email Address" or "First Name"; rename the header in a copy of the file.
- Some apps need the contacts to already be subscribed; the segment should be applied as a **tag** to existing contacts rather than imported as new ones. Ask the owner to look up "tag existing contacts by import" in the app's help.
- Claude never logs into the app to do it.

## My list is 50 or more and I want to use Gmail
Explain kindly: Gmail isn't built for bulk email; sending to many people from Gmail can get the account limited and emails marked as spam, and it doesn't handle unsubscribes or addresses for you. Newsletter apps do, and many have free plans for small lists (the owner checks the current plans). The kit's Route A is ready for any app.

## Gmail drafts aren't showing on the phone
- Gmail app, menu, **Drafts**. Drafts sync within a minute or two.
- Same Google account on phone and computer?

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `my-business/review/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only writes drafts and the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time?
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Try again later, or run it by hand.
- Run it once by hand ("do my newsletter now") to see the error, then read `my-business/log.md`.

## Very large list (tens of thousands of rows)
Always read it with `list_tool.py`, never in the chat. Write summaries, not rows. If usage limits still bite, run the win-back check on its own day, or consider the Max plan.

## winget not available (Windows)
Install Python from the official site (python.org) with the owner clicking through the installer, or from the Microsoft Store's official Python app. Ask before installing. Tick "Add Python to PATH" if the installer shows it.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

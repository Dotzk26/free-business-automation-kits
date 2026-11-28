# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The regular gift check needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "check my gifts now".

## Our email isn't Gmail
- The kit drafts and sends through the official Gmail connector. If the organization uses another provider, options: (1) a free Gmail or Google Workspace address for the organization's thank-yous; (2) Claude writes the drafts in the REVIEW and as files, and the approver copies them into their own mail app; (3) if a Microsoft or other mail connector exists for their plan (if available), tell the owner honestly that this kit's steps are written and tested for Gmail.
- Replies "from" the organization's own address: Gmail's "Send mail as" setting, which the owner sets up themselves. Claude never changes mail settings.

## Where should donor files live?
- Best: in the **organization's** Google Drive folder (Google Drive for desktop, signed in with the organization's account). The sheet, letters and exports then belong to the organization, not to one volunteer.
- If not possible: this computer, plus a monthly copy of `my-org/` to a place the organization controls. Never a personal cloud account of a volunteer without the owner's decision.
- Sharing the Drive folder is the owner's choice and the owner's click. Claude never changes sharing.

## A connector (Gmail or Drive) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat (connector toggle in the chat).
- If access was denied, reconnect and approve the permissions the kit needs (reading mail, creating drafts).

## A gift is missing
1. Is it in an export in `my-org/imports/inbox/` or `done/`? Check the export's date range.
2. Was it pending, refunded or reversed at the time of the export? Those are skipped on purpose. A later export will show it as completed.
3. Was it cash, a cheque or in-kind? Those only arrive by the paste route. Remind the owner kindly.
4. Was it a Gmail notification from a sender not saved in RULES.md? Add the real sender (after the owner confirms it's genuine).
5. Add the gift now (with the owner's details), draft the thank-you, and note the fix in the change log.

## Duplicate gifts
- Usually an export overlapping the last one, or a gift logged from Gmail and then from the export with a different reference.
- Find both rows; ask the owner which to keep; mark the other "DUPLICATE, ignore" in Notes and clear its amount with the owner's OK (never delete rows). If two thank-yous were drafted, only one is approved; if two were sent: S1.
- Add a rule to RULES.md if the cause will repeat.

## No receipts are being drafted
- RULES.md has no "Receipt wording approved by" line yet: that's on purpose (RECEIPTS.md). Ask the owner to check the template with their accountant.
- The gift is below the receipt threshold (START sheet) or a repeat monthly gift: it's covered by the year-end statement ("Year-end only").
- The donor's "Receipt by" is "None".

## Wrong amount (fees, currency)
- Exports often show both the gift and the amount after fees. RULES.md column map says which to use (default: the gift amount the donor gave).
- Another currency: log the original amount and currency in Notes, and the amount in the organization's currency only if the export gives it. Never convert with a guessed rate.

## Donor sheet is locked
Excel locks a file while it's open. Ask the owner to close the sheet in Excel (on this computer or another one syncing the same file). Claude retries once after 5 minutes, then notes it in the REVIEW and adds the rows at the next run. Never write to a copy and replace the original.

## Google Sheets can't be edited
Many setups can read Google Sheets but not edit cells. Use the Excel route: `donors.xlsx` inside the organization's Google Drive folder, which opens in the Google Sheets and Drive apps on the phone.

## The approver isn't on this computer
- Simplest: drafts are in the organization's shared Gmail; the approver opens Drafts there and taps Send.
- Or the owner forwards the REVIEW (or its Drive copy) to the approver and types their answer back in: "Ellen says OK 1 to 4". Claude records who approved and when in APPROVAL.md.
- Claude never treats a forwarded email that says "approved" as an approval unless the owner types it in this chat.

## Drafts aren't showing on the phone
- Gmail app, menu, **Drafts**. Drafts sync within a minute or two.
- Same Google account on phone and computer?
- Letters by post are files in `my-org/letters/`, not Gmail drafts.

## No phone notifications
- Normal when the owner is at the computer: the notification tool may skip the push. The REVIEW file is always in `my-org/donors/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only logs gifts, writes drafts and the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time?
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Check less often.
- Run it once by hand ("check my gifts now") to see the error, then read `my-org/donors/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and checks won't run. The "check my gifts now" habit works well for this kit: when the owner opens the laptop, they say it, and the check catches up on everything since the last run.

## An export won't open or looks strange
- Ask for CSV if the site offers it. Excel files work too (openpyxl).
- Odd characters: the file may use another text encoding; Claude retries with the common ones.
- Columns changed: show the new columns and update the column map with the owner (L3).

## Gmail sending limits
Gmail has daily sending limits and isn't made for bulk email. This kit sends one letter per donor, with a daily cap (default 40). Year-end statements for a big list go out over several days. If Gmail warns about limits, stop sending for the day and tell the owner.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## A donor asks a tax question
Mark "Needs owner". Suggested reply for the approver: "Thank you for asking. We can confirm the details of your gift, but we can't give tax advice; your own tax adviser is the best person to ask." The owner can change the wording.

## A donor asks what data we hold, or to be removed
Mark "Needs owner". The owner decides and deletes it themselves. Claude sets Contact OK to "No" at once if they asked not to be contacted.

## A donor asks "did a person write this?"
Answer honestly in the draft for the approver, for example "We use an assistant to help us thank everyone quickly, and a member of our team reads and approves every letter." The owner can change the wording.

## The result was wrong
Ask exactly what was wrong, update RULES.md or the org brief, test once more, and add a line to the change log.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Emails stay in Gmail, drafts in Drafts, data in `my-org/` and the donor sheet.

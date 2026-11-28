# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The Monday run needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "do my weekly numbers now".

## Export not found
1. Is the file in the exact `Inbox/` folder from RULES.md (not in Downloads, not in a subfolder)? Ask the owner to look, or search for it read-only.
2. Was it dropped after the run? Then say "do last week again".
3. Is it a new file name or type (for example `.xlsx` instead of `.csv`, or a zip)? Add the pattern to RULES.md. Zips: ask the owner to unzip it into `Inbox/`.
4. Does it cover last week? Exports for the wrong dates are left in `Inbox/` and flagged, never used.
5. Google Drive for desktop sometimes shows a file before it has finished syncing. Wait a few minutes and try once more.

## Sales total doesn't match my app
Check in this order and fix RULES.md with the owner:
1. **Column:** gross vs net vs "after fees" vs "payout". Payouts are not sales (they land days later and have fees taken off).
2. **Refunds and voids:** included, excluded or shown separately? Match the numbers brief.
3. **Tax, tips, delivery fees, discounts:** in or out?
4. **Week boundaries and time zone:** some apps export in UTC. Late Sunday sales can fall into Monday.
5. **Date format:** 03/11 can be March 11 or November 3. Check against a known date.
6. **Totals row** counted as a sale, or the same order exported twice.
Then "do last week again" and compare once more with the app's own total.

## Week counted twice
- Two exports covering the same days: count each order ID once. If there is no order ID, ask the owner which file to use.
- A row already exists for that Monday: N3 updates that row (after a backup) instead of adding a new one. If two rows exist, keep the one the owner checked, rename nothing, and ask the owner before clearing the other row.

## Bookings count is wrong
- Is it the right calendar? Personal events in the same calendar need a rule (a word in the title, a guest, a color is not readable by every connector).
- Cancelled or declined events are not bookings.
- All-day events: ask whether they are bookings.
- Recurring events (for example a weekly class) count once per time they happen in the week.
- Time zone: check the calendar's time zone matches setup-status.md.

## Inquiries count looks too high or too low
- Too high: newsletters, suppliers, replies in old threads. Tighten the search rule (exclude senders, only new threads, only the form sender).
- Too low: the form sends from a new address, inquiries go to another mailbox, or they came by DM or phone (not countable automatically; the owner can type the count).
- Show the owner the emails counted (subject and first name only) and agree on the rule.

## KPI sheet is locked
Excel locks a file while it's open. Ask the owner to close the sheet in Excel (on this computer or another one syncing the same file). Claude retries once after 10 minutes. If still locked, save the week's numbers to `my-business/numbers/pending-week.csv`, finish the report from them, and add the row at the next run. Never write to a copy and replace the original.

## Charts look empty
- The charts read the Dashboard's "Last 12 weeks" block. If someone typed over those formulas, restore the sheet from `Backups/` or rebuild that block from the template (with the owner's OK).
- `#N/A` in that block is on purpose: it marks weeks with no number so the chart shows a gap instead of a false zero.
- Google Sheets may show Excel charts differently or not at all when opening an .xlsx file (if available on their account). The numbers and formulas still work; open the file in Excel or the Excel phone app to see the charts, or the owner can insert a chart in Google Sheets themselves.

## Formulas show as text or the Dashboard is blank
- The Dashboard shows the latest week from the Start tab. If "Week to show" was typed over with a wrong date, type `=Start!B14` back into it.
- If someone typed numbers into a grey (formula) column on the Weeks tab, restore that column from the template or a backup (owner's OK).

## Google Sheets can't be edited by Claude
Many setups can read Google Sheets but not edit cells. Use the Excel route: `Weekly_Numbers.xlsx` inside the owner's Google Drive folder (Google Drive for desktop), which opens in the Google Sheets and Drive apps on the phone. Claude writes the Excel file; the owner reads it anywhere.

## The owner's staff hours sheet is a Google Sheet
Read it with the Drive connector (if available) or ask the owner to download it as .xlsx or .csv into `Inbox/` each week. Read-only either way.

## Mixed currencies
Don't convert. Leave the main cell blank, write each currency's total in "Sources and gaps", and ask the owner for a rule (for example "only count USD sales" or "my app's converted column"). Exchange rates are never guessed.

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The report is always in `Weekly Numbers/Reports/` and `my-business/numbers/reports/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Fallback: the owner opens the Reports folder in the Drive or OneDrive app on Mondays.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only reads files and writes the sheet and report; nothing is sent.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? See below.
- Run it once by hand ("do my weekly numbers now") to see the error, then read `my-business/numbers/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and the run won't happen.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse).
- **Habit:** on Monday, when the owner opens the laptop, they say "do my weekly numbers now".

## Usage limit messages
- Read big exports with the Python helper (only the needed columns), not by pasting them into the chat.
- Run the month-in-review on a different day from the weekly run.
- If it still happens often: fewer custom numbers, or the Max plan.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## "Is this profit?" or "What should I do about this drop?"
Answer honestly: the sheet shows sales, refunds, ad spend and hours, not full costs, so it isn't profit. Claude can point out what changed and what to check, but money decisions are a question for their accountant.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their exports stay in `Weekly Numbers/`, their sheet and reports stay where they are, and `my-business/` keeps the setup.

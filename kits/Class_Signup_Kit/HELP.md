# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The regular checks need the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "check sign-ups now" or "who's coming Saturday?".

## My business email isn't Gmail
- The kit drafts and sends through Gmail or Google Workspace with the official connector. If the owner emails students from another provider, they can create or use a Gmail address for classes, or set up Gmail's "Send mail as" with their business address themselves (Gmail settings, Accounts). Claude never changes mail settings.
- Booking emails that land in another mailbox: the owner sets up forwarding of those emails to Gmail in their provider's own settings, or exports a list from the tool instead.
- If a Microsoft or other mail connector exists for their plan (if available), tell the owner honestly that this kit's steps are written and tested for Gmail.

## The form isn't sending notifications
- Google Forms, Responses tab, 3-dot menu: "Get email notifications for new responses" must be ticked, by the form's owner, in the same Google account as the Gmail Claude reads.
- Check Gmail's spam and "Promotions" tabs for the notifications; if they're there, the owner can mark one "Not spam".
- Until fixed: the owner can link the form to a responses sheet and drop a downloaded copy into `my-business/signups/`, or paste new responses.

## A sign-up was missed
1. Find it: a form notification, a booking email, a message? Was it in the Gmail account Claude reads? Did the search rules in RULES.md match its sender and subject?
2. Paste sign-ups (Instagram, phone) only exist if the owner told Claude.
3. Fix the search rule or the habit, then add the sign-up **at the bottom** of the Signups tab with a note of when they really signed up. Ask the owner whether they should take a seat ahead of people who signed up later (only the owner can decide to change the queue).

## Wrong session
- The form's class options must include the Session ID ("POT-01 · Wheel throwing taster · Sat 5 Dec"). Without it, similar names get mixed up.
- Change the Session ID on that row. If that changes who has a seat, tell the owner before any email goes out.

## Overbooked (2 people told they have one seat)
S1 if an email was sent. Then:
- Check the Signups tab is in sign-up order and nobody sorted it.
- Check Joined as: someone added as Seat when the session was already full.
- Check for 2 open offers for one seat (an expired offer that wasn't set to "No answer" before the next one went out).
- Check whether Seats was lowered after people booked.
The owner decides who keeps the seat; Claude drafts a kind note to the other person with the next date or the waitlist, for the owner's OK.

## Waitlist order looks wrong
- The queue is the row order on the Signups tab. If the tab was sorted, undo the sort (Excel: Ctrl+Z, or restore last week's backup from `my-business/roster/backups/` and re-add newer rows in order).
- A late-added row (a missed sign-up) sits at the bottom on purpose. If the owner wants them earlier in the queue, note it and let the owner decide how; never reorder rows yourself.

## No reminders were drafted
- Did the daily class run run? (computer on at that time, task enabled, log.md)
- Is the person Booked with a Confirmation sent date? Without a confirmation, the Next step is "Send confirmation" instead.
- Was the confirmation sent inside the reminder window (for example yesterday for tomorrow's class)? Then the reminder is skipped on purpose.
- Does the booking tool send its own reminders for that source (RULES.md)? Then Claude skips them on purpose.
- Weekend with the computer off: Friday's run should cover Saturday to Monday (RULES.md, "Weekends").

## Wrong time or place
- Check the Sessions tab for that session (start date, start time, end date, location). The owner's changes must be there before drafts are written.
- Check the time zone in setup-status.md and on the Start tab.
- Multi-day: the schedule note must say how each day runs.

## Opt-out missed
S1. Set Opt-out = Yes on **every** row with that email. Check the log for how the stop was missed (a reply in another language, a reply to a different thread, a request in person not passed on). Add the missing stop words or the habit to RULES.md. The owner decides whether to send a short apology.

## No thank-yous
- Thank-yous only go to people marked Attended = Yes. Check the session's rows: "Mark attendance" means nobody told Claude who came.
- Habit: after each class, the owner says "all came except Mia", or ticks Attended in the roster on the phone.

## Under 18 sign-up with the child's own email
Don't email the child. Next step stays "No email: owner" (move the child's email into Notes as "child's email given: owner to get a parent's email", or leave it out entirely if the owner prefers). The owner asks for a parent's or guardian's email.

## Roster is locked
Excel locks a file while it's open. Ask the owner to close the roster in Excel (on this computer or another one syncing the same file). Claude retries once after 5 minutes, then notes it in the REVIEW and updates the roster at the next run. Never write to a copy and replace the original.

## Formulas broken
- A formula cell was typed over: copy the formula back from the row above (the grey header columns). Never rebuild the whole roster for one cell.
- Dates stored as text show odd statuses: retype them as dates.
- Google Sheets shows an error after import: check the sheet's locale (date format) in the owner's Google Sheets settings; the owner changes it.

## Google Sheets can't be edited
Many setups can read Google Sheets but not edit cells. Use the Excel route: `Class_Roster.xlsx` inside the owner's Google Drive folder (Google Drive for desktop), which opens in the Google Sheets and Drive apps on the phone.

## Drafts aren't showing on the phone
- Gmail app, menu, **Drafts**. Drafts sync within a minute or two.
- Same Google account on phone and computer?
- Paste replies are never in Gmail; they're in the REVIEW and the chat.

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `my-business/roster/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Fallback: the owner checks Gmail Drafts each morning.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only writes drafts, the roster and the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Run the sign-up check less often.
- Run it once by hand ("check sign-ups now") to see the error, then read `my-business/roster/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and checks won't run.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open in work hours.
- **"Check sign-ups now" habit:** when the owner opens the laptop, they say "check sign-ups now" (and in the morning "run today's classes").

## Gmail sending limits
Gmail has daily sending limits and isn't made for bulk email. This kit sends personal emails to people who signed up, one per person, with a daily cap (default 40). Class-day reminders and urgent changes go first. If Gmail warns about limits, stop sending for the day and tell the owner.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## Someone asks "is this automatic?"
Answer honestly in the draft for the owner's approval, for example "I use an assistant to keep my class lists and draft reminders, and I read and approve every email." The owner can change the wording.

## Someone asks for their data to be deleted
Mark "Needs owner". The owner decides and deletes it themselves (roster rows, emails, form responses). Claude never deletes. If the owner deletes the rows, keep the email on a short "never contact" list in RULES.md so a future import doesn't add them back.

## The result was wrong
Ask exactly what was wrong, update RULES.md, the Sessions tab or the business brief, test once more, and add a line to the change log.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their emails stay in Gmail, drafts stay in Drafts, form responses stay in their form, their data stays in `my-business/` and the roster.

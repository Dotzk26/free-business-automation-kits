# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The morning run needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "today's schedule" in the morning and "check replies now" later.

## My business email isn't Gmail
- The kit drafts and sends reminders through Gmail or Google Workspace with the official connector.
- If the owner wants reminders to show their business address, Gmail has a "Send mail as" setting the owner can set up themselves (Gmail settings, Accounts). Otherwise reminders come from the Gmail address.
- Booking tool confirmation emails that land at another provider can be forwarded to Gmail in that provider's own settings (the owner does it; Claude shows where it usually is).
- If a Microsoft or other mail connector exists for their plan (if available), tell the owner honestly that this kit's steps are written and tested for Gmail.

## A connector (Gmail, Calendar or Drive) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat (connector toggle in the chat).
- If access was denied, reconnect and approve the permissions the kit needs (reading mail, creating drafts, reading the calendar).
- If the connector asks for confirmation before sending, that's normal and fine; at Level 3 the owner may see an extra prompt.

## An appointment was missed
1. Find it by hand: which calendar, booking email or export holds it?
2. Is that calendar in RULES.md? A new staff member or room calendar needs adding.
3. Does the event have the client's email? Without it, the reminder can only be a paste draft or nothing. Ask the owner to add emails to events, or turn on the booking tool's option to add the client as a guest (if it has one).
4. Booking emails: did the tool change its sender or subject? Add the new pattern to RULES.md.
5. Exports: is the newest export in the folder and are the columns the same? Re-map if they changed.
6. Phone, walk-in or DM booking: those only reach Claude if the owner adds them to the calendar or tells Claude.
7. Add the appointment now, draft its reminder if there's still time, and note the fix in the change log.

## Client got two reminders
- Check the reminder split in RULES.md: did the booking tool turn its email reminders back on (after an update or plan change)? The owner checks the tool's settings.
- If the tool must keep its reminders, set "tool sends" for that source so Claude only does the morning summary, confirmations, reschedule offers and the no-show log.
- If two calendars both hold the same appointment (a synced copy), match them as one row.
- If Claude's reminder was sent twice: S1. Check A7 marks each sent item in the sheet before the next one.

## Cancelled but still reminded
- The cancellation email may not match the booking (different subject format, different client email). Add the pattern to RULES.md.
- The calendar event may still exist after the booking tool cancelled. Claude never deletes it; the REVIEW asks the owner "Cancelled in the tool but still in your calendar. Remove it yourself?"
- A7 re-checks the source just before sending; check that step ran in the log.

## Wrong time in a reminder
- Check the time zone in setup-status.md matches the calendar's and the booking tool's.
- Daylight saving weeks: re-read the event time from the source, never from an old sheet row.
- Exports: some tools export times in UTC or without a time zone. Note the export's time zone in RULES.md.
- Online sessions with clients in other countries: the brief can say "show both time zones".

## Health detail showed up in a draft
S1 if it was sent. Then: the event title, booking note or export column held the detail. Set RULES.md so A1 never copies event descriptions or booking notes into the sheet or drafts, and maps every service to its neutral label from the brief. Ask the owner to keep health notes out of event titles going forward (in a separate system they use for records).

## Reschedule times don't fit
- Check the calendar(s) in RULES.md include all busy time (and the right staff member's calendar).
- Check work hours, minimum notice, service length and buffer in RULES.md.
- Check the time zone.
- All-day events: ask the owner whether they block the day (holidays) or not (notes).

## Appointment sheet is locked
Excel locks a file while it's open. Ask the owner to close the sheet in Excel (on this computer or another one syncing the same file). Claude retries once after 5 minutes, then notes it in the REVIEW and adds the rows at the next run. Never write to a copy and replace the original.

## Google Sheets can't be edited
Many setups can read Google Sheets but not edit cells. Use the Excel route: `appointments.xlsx` inside the owner's Google Drive folder (Google Drive for desktop), which opens in the Google Sheets and Drive apps on the phone.

## Drafts aren't showing on the phone
- Gmail app, menu, **Drafts**. Drafts sync within a minute or two.
- Same Google account on phone and computer?
- Paste clients are never in Gmail; they're in the REVIEW and the chat.

## No phone notifications
- **Normal when the owner is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW and the morning summary are always in `my-business/appointments/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Fallback: the morning summary can also go as an email to the owner's own address (set in RULES.md), or the owner checks Gmail Drafts.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the owner approves.
1. Explain in plain words what the task will do, when, and that it only writes drafts, the summary and the REVIEW list.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the owner can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the owner creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Run the reply check once a day.
- Run it once by hand ("today's schedule" or "check replies now") to see the error, then read `my-business/appointments/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and runs won't happen.
- **Windows:** the owner can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open in work hours.
- **"Today's schedule" habit:** when the owner opens the laptop in the morning, they say "today's schedule". The run catches up on reminders due since the last run.

## A 24h reminder is now too late
If the morning run was missed and an appointment is in a few hours, Claude doesn't draft a 24h reminder. It lists the appointment in the morning summary as "no reminder sent: you may want to message them". Never send a reminder after the appointment time.

## Gmail sending limits
Gmail has daily sending limits and isn't made for bulk email. This kit sends one message per client per appointment step, with a daily cap (default 60). If Gmail warns about limits, stop sending for the day and tell the owner.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the owner to log in or enter the code themselves. Never type it for them. Then re-run.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the owner to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## A client asks "is this automatic?"
Answer honestly in the draft for the owner's approval, for example "I use an assistant to help me send reminders, and I check every message." The owner can change the wording.

## A client asks about a no-show fee
"Needs owner", no draft. Claude never discusses fees or money owed.

## A client asks for their data to be deleted
Mark "Needs owner". The owner decides and deletes it themselves (sheet row, emails). Claude never deletes.

## The result was wrong
Ask exactly what was wrong, update RULES.md or the business brief, test once more, and add a line to the change log.

## The owner wants to undo everything
Pause all scheduled tasks (don't delete files). Their emails stay in Gmail, drafts stay in Drafts, their appointments stay in their calendar and booking tool, their data stays in `my-business/` and the sheet.

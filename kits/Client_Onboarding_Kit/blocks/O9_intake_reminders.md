# Block O9: Intake reminders

**What it does:** when intake items are still missing after the owner's gap (default 3 days after the welcome, then every 3 days), drafts one short, friendly reminder that lists **only what is still missing**, with the form link or folder. After the maximum (default 3 reminders) the stage turns "Owner to call" and Claude drafts no more reminders.
**Good for:** the awkward "just checking in on those files" emails nobody likes writing.
**Starting trust level:** 2 (Draft).

## Ask the owner
1. Reminder gap (default 3 days) and maximum (default 3, never more than 5).
2. Tone: light and friendly by default. Any line you always use?
3. Should a reminder mention the kickoff ("so we're ready for our call on Tuesday")? Only if the kickoff is confirmed.
4. Is there a real date by which you need everything? (Only the owner's own date, never an invented deadline.)

## How it runs
1. Run `onboard_tool.py status` and take clients whose Stage is **Intake reminder due**.
2. For each, list the Missing items (never Received or Not needed ones) and draft from `templates/emails/2_intake_reminder.md`: first name, one friendly line, the missing items as a short list with how to send each (form link, folder, the platform's invite feature), the owner's real date if there is one, and an easy line like "If any of these don't apply to you, just tell me and I'll take them off the list."
3. Reminder 3 (or the last allowed) says kindly that the owner will give them a quick call or message to sort out the rest.
4. Email clients: Gmail draft in the onboarding thread. Paste clients: REVIEW text.
5. Add to the REVIEW as "Intake reminder N". After sending (O8), the tracker gets Intake reminders sent + 1 and Last intake reminder = today.
6. When the maximum is reached, the tracker shows **Owner to call**; the REVIEW lists the client once with the missing items, and no more reminders are drafted.

## Test
Draft one reminder for the setup's first client with 2 items marked Missing. Don't send. Check the tone with the owner.

## Safety
- Never list items the client already sent: re-check the tracker, the thread and the folder right before drafting and again before sending (O8).
- No invented deadlines, no pressure, no threats of fees or cancellation unless the owner's own brief says so word for word.
- Stop at once if the client asks to stop, complains or cancels: Paused and Needs owner.

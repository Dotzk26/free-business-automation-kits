# Block C6: Reminder drafts

**What it does:** writes a polite email for each client whose reminder is due, listing **only the documents still missing**, with the secure upload route and the owner's deadline line. The first request lists the whole checklist. All are Gmail drafts for the owner's OK.
**Good for:** specific reminders ("still need: bank statements for January") instead of the same generic chase every week.
**Starting trust level:** 2 (Draft). The owner approves every email (C7).

## Ask the owner
1. Reminder gap and maximum (default every 5 days, max 4), and the wording of the deadline line.
2. Tone: friendly, short, from the owner (their name and sign-off).
3. Anything to say in the last reminder? (default: "If it's easier, I'm happy to go through it with you on a quick call.")

## How it runs
1. From `chaser_tool.py status`: clients with **Reminder due? = Yes** (reminders) and clients with status **Not requested** that have items (first request). Skip Paused, Complete, Owner to call, Manual only and any client with an open Needs owner item.
2. **Pattern** from `templates/emails/`: `1_first_request.md` (number 0), `2_reminder.md` (reminders 1 up to max minus 1), `3_last_reminder.md` (the last one allowed), `4_all_received.md` (thank-you when Complete, if the owner wants it).
3. **Write the draft** in the client's existing thread if there is one (subject "Documents for your [service]"), to the client's email only:
   - greeting with the client's first name, one line of thanks for what already arrived (if any, by document name);
   - **"Still needed:"** a short bullet list of the missing items, document name plus detail, "if you have one" for If applicable items; To confirm items are not listed;
   - the **secure route**: the portal or the folder link, plus one line on how to upload from a phone;
   - for items marked Sensitive: "please upload this through [route], not by email";
   - **always:** "Please don't type ID numbers, account numbers or passwords into email.";
   - the **deadline line** only if the owner set a deadline for this client, in the owner's own words;
   - the easy way to talk: "If anything doesn't apply to you, or you're stuck, just reply and tell me.";
   - the owner's sign-off.
   60 to 150 words. In the client's language from the brief or the client's Notes.
4. Add each draft to the REVIEW (C7) with its number, client, reminder number ("reminder 2 of 4"), and flags (a deadline that has passed, a client who said "I sent it", Sensitive items still missing).
5. **After the last reminder** is sent, the client shows Owner to call. No more drafts; the weekly summary lists them.

## Test
In setup, draft one first request and one reminder for real clients; the owner corrects the tone; save the approved versions in RULES.md.

## Safety
- Only the owner's own clients, about their own list. One client per email. No CC or BCC unless set for that client.
- Never invent deadlines, fees, penalties or consequences. Never say what a tax office, lender or authority requires; the list is "what we need from you".
- Never ask for numbers in the email body. Never attach anything.

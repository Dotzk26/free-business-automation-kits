# Block O2: Onboarding tracker

**What it does:** keeps one row per new client and one row per intake item in the owner's tracker, so the owner sees every client's stage at a glance: New, Welcome to send, Intake reminder due, Kickoff to book, Waiting on intake, Ready to start, Day-7 check-in due, Settling in, Day-30 check-in due, Owner to call, Paused, Complete.
**Good for:** answering "where are we with Rosa?" in five seconds, on the phone.
**Starting trust level:** 1 (Report). Writes only to the owner's own tracker.

## Ask the owner
1. Excel tracker (in your Google Drive folder or on this computer) or Google Sheets (only if a tool can edit cells)? (SETUP Stage 5)
2. Reminder gap (default 3 days), maximum intake reminders (default 3), day-7 and day-30 check-in timing (from the start date, or the kickoff if there's no start date).
3. Do you want to see client email addresses in the tracker, or only names? (Email is needed for matching; default: yes, email in.)

## How it runs
1. **Use the tool, not raw cells.** Excel route: run `my-business/tracker/onboard_tool.py` with the kit's Python (`my-business/.venv`). openpyxl can't calculate formulas, so the tool works out Missing, Next reminder, Day-7, Day-30 and Stage with exactly the tracker's rules (`templates/tracker-columns.md`).
2. **New client (from O1):** `add-client` with name, service, email, yes date and how the yes came. The tool gives the next Client ID (C-001, C-002...). Then `add-items` with that service's intake checklist (O5), status Missing.
3. **After each step:** `update-client` with the folder link (O3), Welcome sent and Intake sent dates (O8), kickoff date and "Kickoff confirmed? Yes" (O6, after the owner approved the invite), reminders sent (O9), check-ins sent (O10).
4. **Items received:** `update-item` to Received with the date and how it arrived (Form, Email, Drive folder, Call or chat, Other). Unsure matches stay Missing and go to the REVIEW as a question. Only the owner can mark an item "Not needed" (`--owner-words`).
5. **Owner decisions** (start date, pause, un-pause, changing the gap or maximum for one client) need the owner's exact words (`--owner-words "..."`).
6. **Messages log:** every email or invite that went out, with the owner's approval words and who sent it (`log`).
7. Never delete rows; never reuse a Client ID; keep the owner's own edits and notes.

## Test
Add the setup's first client and its intake items. Run `status` and show the owner the stage. Open the tracker on the phone together.

## Safety
- Item names, status and dates only. Never amounts, account or tax numbers, ID numbers, passwords, health details or message contents.
- Every write makes a dated backup first; the tool refuses to write while Excel has the file open.

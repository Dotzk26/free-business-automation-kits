# Block R3: Due finder

**What it does:** once a week, reads the sheet and makes the due list: who is in the reminder window (due in the next 2 to 4 weeks by default), who is due very soon or overdue and hasn't heard from the owner, who needs their one follow-up, and who has no email (the call or text list).
**Good for:** the weekly "who should I contact?" question, answered in one list.
**Starting trust level:** 1 (Report). It only reads the sheet and writes the list.

## Ask the owner
1. Which day should the weekly check run? (Default Monday 8 AM.)
2. Overdue customers (past their due date, not reminded yet): email them too, or list them for you? (Default: email if less than 4 months overdue; older ones are "Lapsed" and only listed.)
3. Any season rules? (For example: never send AC reminders in winter, push them to early spring.)

## How it runs
1. Read every row with its status (R2 `sheet_tool.py`).
2. **To draft (R5):**
   - **Remind now:** due in [remind until] to [remind from] days (default 14 to 28);
   - **Due very soon:** due in less than [remind until] days, not reminded yet (flag "late reminder");
   - **Overdue:** past due, not reminded yet, less than [lapsed] days overdue (if the owner said yes);
   - **Follow-up due:** reminded [follow-up] days ago (default 7), no reply, no follow-up yet.
3. **Skip:** Do not contact, Closed, Booked, Declined, Reminded (still waiting), Followed up, No reply, Later, Missing info, rows with "Check first" or an open complaint in Notes, and anything outside the owner's season rules.
4. **Group by customer:** if a customer has 2 services in the list, one email mentions both.
5. **No email:** the "call or text yourself" list (first name, service, due date, a suggested text from `message-templates/04_call_or_text_script.md`).
6. **Lapsed:** a short list for the owner only ("12 customers are more than 4 months overdue. Want me to draft a one-time check-in, or leave them?"). Nothing is drafted unless the owner says yes for that week.
7. **Daily limit:** if more than the daily limit are due, spread them over the next days, soonest due first, and say so in the REVIEW.
8. Hand the list to R4 and R5.

## Test
Run it on the setup sheet. Show the owner the list by group. Ask "Is anyone missing, or anyone who shouldn't be here?" Adjust the reminder days, season rules or Notes.

## Safety
- Read only. The list is a suggestion; the owner approves every message in R6.

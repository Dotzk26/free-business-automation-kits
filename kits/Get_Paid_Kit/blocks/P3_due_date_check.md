# Block P3: Due date check

**What it does:** every day, works out where each open invoice is on the reminder ladder (before the due date, on it, or after it) and makes the list of reminders due today.
**Good for:** never missing a due date, and never reminding someone too early or twice.
**Starting trust level:** 1 (Report). It only reads the sheet and writes a list.

## Ask the owner (mostly done in the brief)
1. The ladder: which days before and after the due date, and which tone for each step? (default: 3 days before friendly, due day friendly, 7 days after standard, 14 days after standard, 21 days after final notice)
2. OK sending days and hours, public holidays to skip.
3. Clients with special rules (friendly only, no reminders, pays on a fixed date like "the 1st of the month").

## How it runs
1. Read the sheet. Only rows with status Open, Due soon, Due today, Overdue or Part paid (if the owner wants balance reminders), with "Checked by owner: yes", and not marked Stop or On hold for that client.
2. For each row, compute days to or past the due date (owner's time zone).
3. Find the ladder step that matches today. **Catch up carefully:** if the computer was off and a step was missed, send only the most recent missed step, never two at once, and never a final notice as a catch-up (it waits for its own approval with a note).
4. Skip a row if: a reminder for it was sent in the last 3 days, a client reply arrived since the last reminder (P7 handles it), today is outside the OK days, or the ladder is finished.
5. Client rules: "pays on the 1st" means no overdue reminders before that date; "friendly only" caps the ladder at friendly steps; "no reminders" means none.
6. Write today's list to `my-business/getpaid/<date>/due-list.md`: invoice, client, step, tone, days, amount, currency, last reminder.
7. Update "Next reminder" in the sheet for every open row.

## Test
Run with the owner's real sheet and read the list out: "Today: 1 friendly before-due, 1 standard (7 days late). Tomorrow: none." Check it matches what they expect.

## Safety
- Never more than one reminder per invoice per day, and at least 3 days between reminders.
- Never put a final notice on the list without the owner's earlier OK on the ladder, and it always needs its own approval in the REVIEW.
- Unclear due date or amount: don't remind; flag it.

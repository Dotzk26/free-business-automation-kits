# Block C2: Roster sheet

**What it does:** keeps one simple roster: a **Sessions** tab (every class date with its seats, seats left, waitlist, status and attendance) and a **Signups** tab (every person per session, their seat or waitlist place, which emails went out, attendance and the next step). Seats left, the waitlist order, the seat status and the next step are formulas, so the roster stays right even when Claude isn't running.
**Good for:** owners who keep the class list on paper, in a notes app or in their head.
**Starting trust level:** 1 (Report). It only writes to the owner's own roster.

## Ask the owner
1. Where should the roster live so you can open it on your phone? (SETUP Stage 5.)
2. How many seats does each class have? A minimum to run? (Sessions tab.)
3. Reminder days (default 2 and 1), seat offer hold (default 1 day) and minimum check (default 3 days before): Start tab.

## The roster (see `templates/roster-sheet-columns.md`)
Built from `templates/Class_Roster_TEMPLATE.xlsx`. Tabs: **Start** (business name, today, reminder days, hold days, minimum check), **Sessions**, **Signups**, **Summary** (sessions by status, sign-ups by seat, monthly attendance for this month and last month, the next 15 sessions), **Lists** (dropdown values).

**Session status (formula):** Open · Under minimum · Full · Today or running · Finished · Cancelled · Missing info
**Seat (formula):** Booked · Waitlist 1, 2, 3... · Offer seat · Offer sent · Offer expired · Cancelled · Passed · Missing info
**Next step (formula):** Send confirmation · Send waitlist note · On waitlist · Send seat offer · Waiting for answer · Offer expired: next · Send 2-day reminder · Send 1-day reminder · Booked · Class today · Mark attendance · Send thank-you · Done · Do not email · No email: owner · Class cancelled: owner · Missing info

## How it runs
1. **Open the roster** at the path in RULES.md with openpyxl from `my-business/.venv` (create `my-business/roster/roster_tool.py` once, in setup, that can add a session, add a sign-up row at the end, update cells by Sign-up #, and read every row with its calculated seat, status and next step). openpyxl doesn't calculate formulas, so `roster_tool.py` works out the same values in Python (the rules in `templates/roster-sheet-columns.md`) when it needs them, and leaves the formulas in the file for Excel and Google Sheets to show. If the file is locked, wait 5 minutes and try once more, then note it (HELP.md, "Roster is locked").
2. **Add** each new sign-up from C1 as a **new row at the bottom** of the Signups tab, in sign-up order, with the next Sign-up # (S-001, S-002...). Before adding, work out the seat it will get (C3) and fill **Joined as**: Seat if a seat is free for it, Waitlist if not. Joined as never changes afterwards.
3. **Update** after each block: C3 Cancelled, Offer answer; C6 Seat offer sent; C8 Waitlist note sent, Confirmation sent, 2-day reminder sent, 1-day reminder sent, Thank-you sent (only when an email is really sent); C9 Attended; opt-outs (Opt-out = Yes on every row with that email).
4. **Sessions:** add new sessions at the bottom of the Sessions tab with the next Session ID. Never delete a session; a cancelled one gets Owner status = Cancelled.
5. **Respect the owner's edits:** if the owner changed a cell by hand, keep it. Add rows and update cells; never sort, reorder or rewrite the Signups tab (the order is the queue), never delete rows, never type over formula columns (grey headers).
6. Keep a dated backup copy once a week (`Class_Roster-backup-YYYY-MM-DD.xlsx`) in `my-business/roster/backups/`.

## Test
After the setup import, open the roster with the owner. Check the Summary counts look right, then spot-check one session: seats, booked, seats left, waitlist. Change one Attended cell by hand on the phone and check Claude reads it back at the next run.

## Safety
- First name, last initial, email (a parent's for under 18s), parent first name and short notes only. No full messages, addresses, phone numbers, health details, card data or amounts.
- Never share the roster with anyone or change its sharing settings.

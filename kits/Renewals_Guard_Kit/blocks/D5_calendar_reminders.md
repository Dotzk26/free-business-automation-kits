# Block D5: Calendar reminders (60, 30 and 7 days)

**What it does:** puts reminders in the owner's calendar at 60, 30 and 7 days before each **act-by date** (or the owner's own reminder days), so the deadline reaches them even without opening the sheet.
**Good for:** owners who live in their calendar and phone.
**Starting trust level:** 2 (Prepare). Claude lists the reminders; they're created only after the owner approves the list ("OK reminders").

## Ask the owner
1. Which calendar? (the one they look at every day)
2. Reminder days: 60, 30 and 7 by default. Different for leases or big policies? (for example 120, 60, 30)
3. All-day reminders (default) or at a time? (all-day, with a 9 AM alert where the calendar supports it)

## How it runs
1. Take rows that are **verified**, not Handled, with an act-by date, and whose reminder dates are today or later. (Unverified rows only if the owner said "set reminders anyway" for that row; titles start with "UNVERIFIED".)
2. Skip reminders already in the Reminders log for the same row, days and act-by date.
3. List them in the REVIEW: "Renewal: General liability insurance (act by 2027-01-30, 60 days) on 2026-12-01". The owner replies "OK reminders" (or names numbers).
4. **Route A, the Google Calendar connector can create events (if available):** create one all-day event per reminder with that title, and the issuer, expiry, notice period and source in the description. Nothing else: no guests, no sharing.
5. **Route B, no create tool:** `deadlines_tool.py ics SHEET --out my-business/reminders/renewals-<date>.ics` (with `--ids` for just the new ones). The owner imports the file once into Google Calendar, Outlook or Apple Calendar (HELP.md, "Importing the calendar file"). Importing the same file twice may create duplicates in some calendars, so new files only hold new reminders.
6. Log each created reminder: `deadlines_tool.py log-reminder ... --approved "<owner's words>"`, and fill the row's "Reminders set" (for example "60, 30, 7 (Google Calendar)").
7. When a date changes (renewed, corrected), offer reminders for the new date. Old events stay; the owner removes them if they want (Claude never deletes events).

## Test
In Stage 5: reminders for 1 or 2 verified rows, created (Route A) or imported (Route B), and seen on the owner's phone.

## Safety
- Only events the owner approved, only in their own calendar. Never invite anyone, change sharing, or edit or delete existing events.

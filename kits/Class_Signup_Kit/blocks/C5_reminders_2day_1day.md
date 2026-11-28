# Block C5: Reminders 2 days and 1 day before

**What it does:** at the daily class run, drafts a short reminder for every Booked person whose class starts in 2 days (**Send 2-day reminder**) and a shorter one for every Booked person whose class starts tomorrow (**Send 1-day reminder**): the time, the place, what to bring, and "can't make it? reply so I can give your seat to someone waiting".
**Good for:** fewer no-shows, fewer "where is it again?" messages, and freed seats that reach the waitlist in time.
**Starting trust level:** 2 (Draft). Drafts only.

## Ask the owner
1. Reminder days (default 2 and 1 before the start date; set on the Start tab).
2. Multi-day workshops and courses: reminders before the first day only (default), or also a short note before each later day?
3. Anything that changes per class for reminders (weather check for outdoor classes, "the car park is closed this week")?

## How it runs
1. Read the roster (C2). Take every row whose Next step is **Send 2-day reminder** or **Send 1-day reminder**. The formula already skips:
   - people whose confirmation went out inside that window (someone who signed up yesterday for tomorrow's class doesn't need a reminder today);
   - the 2-day reminder when it's already 1 day before (only the 1-day one is drafted);
   - cancelled, waitlisted, opted-out and no-email rows.
2. **2-day reminder** (`message-templates/03_reminder_2_days.md`): subject "See you on [day]: [class]", the day, date, time, place, what to bring, the arrival note, and the cancel line. 40 to 90 words before the footer.
3. **1-day reminder** (`message-templates/04_reminder_1_day.md`): "See you tomorrow at [time]", place, the one most useful thing to bring or know. 25 to 60 words before the footer. For outdoor classes, the rain plan from the brief.
4. **Group by person:** if one person (or one parent for 2 children) has 2 classes in the window, one email covers both.
5. **Gmail drafts** to the person's (or parent's) own address only, in the same thread as their confirmation when possible.
6. **Hand to C7.** Reminders for tomorrow are marked "needs OK today" at the top of the REVIEW.

## Test
Pick a session in the next 2 days (or a sample row in the dry run). Draft one of each reminder. Ask: "Short enough? Anything missing?" Save edits as Approved examples.

## Safety
- Booked people only. Never remind someone on the waitlist that they're "coming".
- Times and places only from the Sessions tab. If the session changed after the confirmation, the reminder says so clearly and the REVIEW flags it.
- No more than one 2-day and one 1-day reminder per person per session.

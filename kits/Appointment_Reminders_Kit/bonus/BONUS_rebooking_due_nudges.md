# BONUS: Rebooking-due nudges for regulars

**What the owner gets:** regular clients who usually come every few weeks (a haircut every 5 weeks, a massage every month, weekly tutoring paused for a holiday) and have no next appointment booked get one friendly "ready to book your next one?" email when their usual gap has passed, drafted for the owner's OK. Regulars don't drift away just because nobody asked.
**How it works:** reads past appointments from the appointment sheet (and the calendar history, if the owner allows) to learn each opted-in regular's usual gap. Once a week, lists regulars who are past their gap with nothing booked, and drafts one nudge each.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved nudges) only when the owner asks. Never Level 4.

## When to offer it
- After the first full week, or when the owner mentions regulars who stopped coming, "people forget to rebook", or quiet weeks.
- This is different from the no-show rebook in A8: A8 answers one missed appointment. This bonus is for regulars whose usual next visit simply hasn't been booked.

## The rules that matter (read before setup)
- **Opt-in regulars only.** The owner picks which clients may get a nudge (or a "Nudges OK" column in the sheet). Clients who said "no reminders" or "don't contact me" never get one.
- **One nudge per gap,** no follow-up. If they don't answer, Claude waits until they book again.
- **Not marketing:** no promos, no discounts unless the owner adds a real one from the brief, no newsletters, no mass emails. One personal email per client.
- **Health settings:** extra care. Nudges only if the owner confirms that repeat visits are part of the client's agreed plan and that their local rules allow this kind of message. Wording stays neutral: "if you'd like to book your next appointment". Never suggest a client needs more treatment.
- **Children:** to the parent, about the session schedule only.
- No fees, no payment links, no pressure ("we miss your business").

## Set it up
Create `my-business/automations/rebooking-nudges/` with `RULES.md` (same layout as `templates/appt-RULES.md`, keeping only what applies: who is opted in, how the usual gap is worked out, the extra days to wait after the gap (default 7), the weekly run day, send hours, message wording, change log), `log.md`, and `TASK.md` (written like `templates/weekly-check-task.md`, run once a week). Add a "Nudges OK" column to the Appointments tab if the owner wants to tick clients there. Test, then schedule with the owner's approval, as in SETUP Stage 6.

## Ask the owner
1. Which clients are regulars you're happy for me to nudge? (List them, or tick "Nudges OK" in the sheet.)
2. How should I work out their usual gap? (Average of their last 3 visits in the sheet (default), or a set gap per service: cuts 5 weeks, massage 4 weeks.)
3. How long after the usual gap should the nudge go? (Default 7 days.)
4. Which day? (Default Monday morning, inside the weekly check.)
5. Include 2 times from the calendar, the booking link, or both?

## How it runs
1. Once a week, for each opted-in regular: last visit date, usual gap, any future appointment. Skip anyone with a future booking, "no reminders", Needs owner, or a nudge already sent for this gap.
2. If today is past last visit + gap + wait days, draft: "Hi [first name], it's been about [N] weeks since your last [service label]. Would you like to book the next one? I have [option 1] or [option 2], or pick a time here: [booking link]. [sign-off] Prefer no reminders? Reply 'no reminders'." Health settings: "Hi [first name], if you'd like to book your next appointment, we have [option 1] or [option 2], or just reply. [clinic name]"
3. Add the drafts to the day's REVIEW as "Rebooking nudge" items. Send only what the owner approves (A7 rules).
4. Log each nudge (date, first name, sent yes or no) and note "Nudged [date]" in the sheet. When the client books, A1 picks it up.
5. Add a line to the weekly report: nudges sent and how many of those clients booked since (from the sheet only, no promises).

## Test
Pick 2 real regulars the owner opted in (or fictional TEST rows), show how their usual gap was worked out, and draft the nudge. Don't send.

## Safety
- Opt-in regulars only. One nudge per gap. No promos, no pressure, no fees.
- Health settings: only with the owner's confirmation, neutral wording, never "you need".

# BONUS: Low sign-up alert ("seats still open" helper)

**What the owner gets:** a heads-up a set number of days before each class that still has lots of empty seats (or is under its minimum), with a choice: leave it, move it, or send a short "seats still open" note to people who asked to hear about new classes. The note is drafted for the owner's OK, one email per person, never a blast to a list.
**How it works:** at the daily class run, Claude checks each upcoming session's seats left against the owner's alert rule. If it's below the rule, the REVIEW asks the owner what to do. If the owner says "send the note", Claude drafts it to past attendees who ticked "tell me about new classes" (New class emails = Yes on the Signups tab), who aren't opted out and aren't already booked for that session.
**Starting trust level:** 1 (Report) for the alert. 2 (Draft) for every note.

## When to offer it
- After the first monthly summary, or when the owner mentions half-empty classes, "I never know if a class will run", or last-minute cancellations of whole classes.
- Skip it if the owner's booking tool already does this and they're happy with it.

## The rules that matter
- **Only people who said yes** to news about new classes (the form's box, or the owner's written note that they asked), who attended before or signed up before, and who haven't opted out. Never everyone on the roster, never people who only asked a question.
- **Promotional email:** "why you're getting this", the opt-out line and the footer in every note (`EMAIL_RULES.md`).
- **True numbers only:** "There are still seats" is fine. "Only 2 seats left!" only if the roster shows exactly 2 and the owner allows that wording. No invented deadlines or discounts.
- **At most one note per session**, and at most [2] notes a month to the same person (the owner can lower this).

## Set it up
Create `my-business/automations/low-signup/` with `RULES.md` (alert rule, how many days before, which classes are included, the monthly cap per person, change log) and `log.md`. No separate scheduled task: the check runs inside the daily class run (TASK-2). Update TASK-2 with one step: "Low sign-up check: read [kit folder]/my-business/automations/low-signup/RULES.md, list sessions under the rule at the top of the REVIEW".

## Ask the owner
1. When should I tell you? (Default: 5 days before, if seats left are more than half, or under the minimum.)
2. Which classes? (All, or only workshops and courses.)
3. If you say "send the note": short and friendly, with the date, time, place and how to sign up (form link or "just reply")?
4. How many notes a month at most per person? (Default 2.)

## How it runs
1. At the daily class run: for each session starting in [N] days, compare seats left and the minimum with the rule.
2. REVIEW line at the top: "Weekend glaze workshop (Sat 12 Dec): 3 of 8 booked, minimum 4. Leave it, move it, or send the 'seats still open' note to 9 people who asked for news?"
3. On "send the note": draft one Gmail draft per person from the eligible list, in the owner's voice, with the opt-out line and footer. They go in the REVIEW like any draft.
4. Log who got a note in `log.md` (Sign-up numbers only) so the monthly cap holds.
5. The monthly summary adds one line: sessions alerted, notes sent, and sign-ups that came in after a note (only if the roster shows them, never guessed).

## Test
Use a sample roster (the pottery studio's POT-02 is a good example). Show the alert line and one draft note. Ask "Would you send this?"

## Safety
- No bulk sends, no CC lists, no people who didn't say yes to news.
- The alert is a suggestion; the owner decides every class and every note.

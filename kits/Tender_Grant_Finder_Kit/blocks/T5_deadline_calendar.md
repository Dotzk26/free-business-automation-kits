# Block T5: Deadline calendar

**What it does:** for every Go, puts the key dates on the owner's own bid calendar: the question (clarification) deadline, an internal review date, and the submission deadline. Also keeps the Deadlines tab in the sheet up to date.
**Good for:** never finding out about a deadline the day after it closed.
**Starting trust level:** 2 (Draft). Claude proposes the events in the REVIEW and creates them after the owner's OK. Level 3 (add them automatically when the owner says Go) only when the owner asks.

## Ask the owner
1. Which calendar? (their main one, or a "Bids" calendar they create themselves)
2. How many working days before the submission deadline do you want your own review date? (default 3)
3. Reminders on the events? (default: 1 day before, at 9 AM)

## How it runs
1. **Read dates from the documents** in the bid folder when available (they beat the alert email). Use the exact time and time zone written there. If the alert and documents disagree, use the documents and flag the difference.
2. **Propose** in the REVIEW, for each Go:
   - "Q&A deadline: #41 office cleaning, [date time zone]"
   - "Review day: #41, check all documents, [date]" (submission deadline minus the review days)
   - "SUBMISSION DEADLINE: #41, [date time zone], submit in the portal yourself"
3. **Create** them after "OK cal 41" (Level 2), or right after "Go 41" (Level 3), on the calendar in RULES.md, with no guests, no invitations and the reminders the owner chose. Add the event links to the bid folder's `README.md`.
4. **Changes:** if a deadline moves (T1 found a change notice), propose the update; at Level 3 update the event Claude created and say so in the next REVIEW. Never touch events the owner made.
5. **Deadlines tab:** list all Go bids sorted by the next date.
6. If the time zone is unclear, flag it and set the submission event one day early.

## Test
Propose and (after the owner's OK) create the events for the Stage 6 practice Go. Ask the owner to check them on their phone.

## Safety
- Own calendar only, no guests. Never send invitations.
- Never delete events. If an opportunity becomes No-go, add "(cancelled)" to Claude's events and tell the owner they can delete them.
- The calendar never says "submitted" unless the owner says they submitted.

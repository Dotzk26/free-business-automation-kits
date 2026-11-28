# Block P5: Onboarding plan (Day 1 to Day 30)

**What it does:** builds a Day 1 to Day 30 onboarding plan for each role from the approved SOPs, and a personal copy with real dates for each new hire. Optionally adds check-in reminders to the owner's own calendar after approval.
**Good for:** new staff knowing what to learn each day, and the owner not forgetting the Day 7 and Day 30 check-ins.
**Starting trust level:** 2 (Draft). Calendar reminders are created only after the owner approves the exact dates.

## Ask the owner
1. Which role? Who trains them (the owner, a team lead, a buddy)?
2. Day 1 basics: arrival time, where to go, uniform, breaks, where things are, who to ask.
3. In what order should they learn the tasks? (default: safety first, then the daily tasks they'll do most, then the less frequent ones)
4. Paperwork: what does the owner handle themselves? (contracts, tax and payroll forms, right-to-work checks; Claude only writes the reminder "owner handles", never the forms)
5. Check-ins: Day 1 end, Day 7, Day 30 by default. Calendar reminders for the owner: yes or no?

## How it runs
1. **Role plan** from `templates/onboarding-plan-template.md`, saved as `Onboarding/PLAN-<role>-v<version>`:
   - **Day 1:** welcome, tour, safety SOPs, shadow the trainer, end-of-day check-in questions.
   - **Days 2 to 7:** the 3 to 5 most-used SOPs, one or two a day: read, watch, do with help, do alone; quiz from P3 with the trainer.
   - **Week 2:** the next SOPs; doing the daily task list on their own.
   - **Weeks 3 and 4:** less frequent tasks, closing or opening alone, questions they still have.
   - **Day 30 check-in:** questions for a two-way conversation (what's going well, what's unclear, what we should explain better). No scores.
   Link only **approved** SOPs. Tasks without one: "shown by [trainer], SOP coming" and add the task to the backlog.
2. **New hire copy** (when the owner says "new hire: [first name], [role], [start date]"): copy the role plan to `Onboarding/<first name>-<role>-<start date>`, put real dates on each day (skipping their days off if the owner says), and the trainer's name.
3. **Calendar (optional, Calendar connector, after approval only):** propose the check-in reminders on the owner's calendar ("Check-in: Ana, Day 7, 15 min"). List them in the REVIEW. Create only the ones the owner approves. Never invite the new hire or anyone else.
4. Send both drafts to P4 for approval, then P8.

## Test
Make the role plan in setup. Ask: "If someone started Monday, is this how you'd want their first month to go?"

## Safety
- No pay, contract terms, probation rules, leave rules or discipline in the plan; "[owner and local adviser]" if the owner wants a placeholder.
- First names only. No personal details of the new hire beyond first name, role and start date.
- The Day 30 check-in is a conversation, not a rating.

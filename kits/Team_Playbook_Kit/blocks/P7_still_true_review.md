# Block P7: 90-day "still true?" review

**What it does:** once a month, finds every approved SOP and plan whose last review was 90 days ago or more (or the cycle in RULES.md), lists them for the owner, and then asks about each one, one at a time: "Is this still how you do it?"
**Good for:** a playbook that stays true when equipment, suppliers, products or the way you work changes.
**Starting trust level:** 1 (Report) for the monthly list; 2 (Draft) for any change the owner asks for.

## Ask the owner
1. Review cycle: every 90 days (default) or another number?
2. Which day of the month for the check? (default: the first Monday, inside computer-on hours)

## How it runs
1. **Monthly (scheduled, TASK-2):** read the index; list documents with "Next review" on or before today, oldest first, max 10 per month (the rest roll to next month). Also list SOPs with open "[owner to confirm]" points and drafts waiting more than 14 days.
2. Write them to the REVIEW as "Still true?" items and notify: "4 SOPs are due for their 90-day check. Open Claude when you have 10 minutes."
3. **When the owner opens the chat:** ask about one SOP at a time. Show the title and the 3 to 5 key steps (not the whole file) and ask: "Is this still how you do it?" Accept:
   - **"Yes"**: last reviewed today, next review in 90 days, version unchanged, approved by the owner.
   - **"Change: ..."**: P1 for the changed part, P2 to update, new version (1.1 or 2.0), back to P4 for approval. Checklist and quiz updated too.
   - **"Retire"**: status Retired, file moved to `Archive/`, removed from `Staff copies/` at Level 3 (or the owner removes it at Level 2), role plans that link it flagged for update.
   - **"Later"**: moves to next month.
4. Log answers in `my-business/log.md`.

## Test
In setup, set one SOP's next review date to today in a test copy (DRY RUN) or just walk through the question once with the first SOP.

## Safety
- Never changes an SOP without the owner's words. "Yes" from the owner is the only way to stamp a new review date.
- Never deletes; retired files are archived.

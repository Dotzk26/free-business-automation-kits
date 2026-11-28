# BONUS: After-change thank-you

**What the owner gets:** a few weeks after each client's new price starts, a short, warm thank-you to the clients who stayed ("thanks for sticking with us"), and, only if the owner wants, a kind goodbye note to clients who cancelled ("thank you for the time we worked together, the door's always open"). Small notes, sent with the owner's OK, that close the loop on a price change in a friendly way.
**How it works:** reads the Outcomes in the price review sheet, drafts one note per client in the owner's voice, and lists them in the REVIEW. Nothing else.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved notes) only when the owner asks. Never Level 4.

## When to offer it
- At the change day wrap-up, once most outcomes are known.
- Skip it if the owner prefers to thank clients in person at their next visit (then Claude just gives them the list of who stayed).

## The rules that matter
- **Thank-you notes:** only clients with Outcome Stayed or Changed plan (or Told and no reply, if the owner says to include them). One note per client, once.
- **Goodbye notes:** only if the owner wants them, only to clients who cancelled, and only once. No offer to come back at the old price, no discount, no "we miss you" follow-ups. If the owner wants to offer something, they write it themselves.
- No promotions, review requests or referral asks in these notes (keep them simple). Those belong in other kits or the owner's own messages.
- Never to clients who were angry, complained, are in a dispute or owe money (Needs owner).

## Set it up
Create `my-business/automations/after-change-thanks/` with `RULES.md` (who gets a note, when, wording, change log) and `log.md`. No separate scheduled task: the notes are drafted inside the daily check (TASK-1) on the day the owner picks (default: 3 weeks after each client's new price starts), once the owner says yes. Update TASK-1 with one step: "After-change notes: read [kit folder]/my-business/automations/after-change-thanks/RULES.md and draft notes for clients whose new price started [21] days ago".

## Ask the owner
1. Thank-you notes to clients who stayed? (Default: yes.) Include clients who simply didn't reply? (Default: no.)
2. Goodbye notes to clients who cancelled? (Default: no; your choice.)
3. When? (Default: 3 weeks after each client's new price starts.)
4. Anything you'd like to say? (One true line, for example "Your Tuesday mornings are one of my favourite jobs.")

## How it runs
1. In the daily check: list clients whose new price started [21] days ago and who have no note yet. Skip everyone in "The rules that matter".
2. Thank-you draft (2 to 3 lines): "Hi [first name], I just wanted to say thank you for staying with us through the price change. [Owner's line.] See you [next visit]. [Name]"
3. Goodbye draft, only if on (2 to 3 lines): "Hi [first name], thank you for the time we worked together, it was a pleasure. If you ever need us again, you know where we are. All the best, [Name]"
4. Add to the REVIEW as "Thank-you" or "Goodbye" items. P9 sends only what the owner approves. Log each one; note "Thank-you sent" in the client's Notes.

## Test
Draft 2 thank-you notes from the current sheet. Ask: "Does this sound like you?"

## Safety
- One note per client, ever. No offers, no asks, no follow-ups.
- Every note approved by the owner.

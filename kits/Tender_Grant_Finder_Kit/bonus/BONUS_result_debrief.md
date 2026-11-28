# BONUS: Result debrief and lessons

**What the owner gets:** when a bid or application result comes in (won, lost or unsuccessful), Claude logs it, drafts a short, polite request for feedback for the owner to send through the right channel (if the buyer or funder offers feedback), and turns the feedback into lessons: proof library gaps to fill and scoring tweaks for next time.
**How it works:** reads result emails from the same alert inbox (or the owner says "lost #41" or pastes the letter), updates the sheet, drafts the feedback request as text, and writes a lessons file in the bid folder.
**Starting trust level:** 2 (Draft). The feedback request is text in the bid folder or a Gmail draft **only if the owner asks for a draft there**; the owner sends it themselves. Claude never sends it.

## When to offer it
- After the first full week, or the first time the owner mentions a result, a debrief, feedback or "why did we lose".

## The rules that matter
- Many buyers and funders offer feedback or a debrief, sometimes only on request and within a time limit; others don't. Claude checks the result letter and the original documents for how and when to ask, and never assumes.
- The feedback request is polite and short, and goes only through the channel the buyer or funder names (often their portal message system, which the owner uses).
- No challenges, complaints or legal steps drafted. If the owner wants to challenge a decision, Claude says that's a matter for the buyer's own process and, if needed, a professional adviser.
- Lessons use only the feedback received and the owner's own notes. No guessing about competitors.

## Set it up
Create `my-business/automations/result-debrief/` with `RULES.md` (result senders, feedback channel notes, voice, change log), `log.md`, and `TASK.md` (written like `templates/finder-run-task.md`, run as part of the daily finder or once a day). Test, then schedule with the owner's approval, as in SETUP Stage 7.

## Ask the owner
1. Do result letters usually come by email, or only inside the portals? (If portal only, the owner pastes them or says "lost #41".)
2. Do you want a feedback request drafted every time, or only when you lose?
3. How do you sign off formal messages?

## How it runs
1. **Find results:** result and award emails from the alert senders that match a submitted bid in the sheet, plus anything the owner pastes. Update "Result" only when the letter or the owner clearly says so.
2. **Check the feedback route:** the letter and documents: is feedback offered, by when, through which channel?
3. **Draft the request** (if offered and the owner wants it): 3 to 5 lines, thanking them, asking for feedback on the scored questions, before the stated date. Save as `FEEDBACK_REQUEST.md` in the bid folder and add to the shortlist: "#41 result: unsuccessful. Feedback request drafted; send it through [channel] by [date]."
4. **Lessons:** when feedback arrives (the owner pastes or saves it), write `LESSONS.md`: scores by question if given, what was strong, what was weak, which proof would have helped, and up to 3 suggestions (new proof to add, a scoring tweak, a "never bid" candidate). Save the feedback itself to the proof library's `06_past_bids`.
5. **Wins:** log the win, suggest adding the contract to `02_past_projects` once delivery starts, and remind the owner of any contract start steps listed in the letter (the owner handles them).

## Test
Run it on one past result the owner has (won or lost). Show the lessons file and ask "Is this fair?"

## Safety
- Draft only; the owner sends through the buyer's or funder's own channel.
- No complaints, challenges or legal wording. No guesses about why others won.
- Never promise better results next time.

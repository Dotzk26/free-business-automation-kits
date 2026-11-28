# BONUS: Campaign wrap-up thanks

**What the organization gets:** when an appeal, event or campaign ends (a winter appeal, a building fund stage, a fun run, a raffle night), one short "here's what we did together" email to everyone who gave to it, with the real result the owner gives. Donors see their gift mattered, and the organization closes the loop without a big newsletter job.
**How it works:** reads the donor sheet for gifts to that fund or campaign, drafts one personal wrap-up per donor, and lists them in the REVIEW. Same "draft, approve, then send" flow as the thank-yous.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved wrap-ups) only when the owner asks. Never Level 4.

## When to offer it
- After the first full month, or when the owner mentions an appeal or event ending, or says "I want to tell donors how it went".

## The rules that matter (read before setup)
- **Only donors who gave to that campaign**, with Contact OK "Yes". Anonymous donors and opt-outs get nothing.
- **Only real results** the owner types in ("We raised £3,400, enough to heat the kennels until March"). Never estimate, round up, or invent a result. If the owner has no result yet, wait.
- **No new ask in the wrap-up** by default. If the owner wants one gentle line about what's next, it comes from the brief, and there's no pressure or urgency.
- One wrap-up per campaign per donor. Never a series.
- Totals raised are fine; never mention what any one donor gave compared with others.

## Set it up
Create `my-org/automations/campaign-wrapup/` with `RULES.md` (same layout as `templates/donor-RULES.md`, keeping only what applies: which campaigns, result wording, signer, send hours, never-say list, change log), `log.md`, and a short `TASK.md` that runs **on demand** ("wrap up the winter appeal") rather than on a schedule. Test once with the owner.

## Ask the owner
1. Which campaign or event is ending, and when?
2. What is the real result, in your words? (Amount raised, what it paid for, a short update.)
3. Who signs it?
4. Any donors to leave out? (Board, staff, people already thanked in person.)
5. One gentle "what's next" line, or none? (Default none.)

## How it runs
1. When the owner says "wrap up [campaign]", list donors with gifts to that fund in the campaign dates, Contact OK "Yes", not anonymous, not on the skip list.
2. Draft each wrap-up: greeting, thank-you for giving to [campaign], the real result in one or two sentences, one line on what happens next (if any), sign-off. 60 to 120 words.
3. Add them to a REVIEW as "Campaign wrap-up" items, in batches of up to 25. Send only what the approver approves (D6 rules), spread over days to stay under the daily limit.
4. Log each one, and add "Wrap-up [campaign] sent [date]" to the donor's Notes.

## Test
Pick a finished campaign from the sheet (or the sample sheet's winter appeal). Draft 2 wrap-ups, don't send. Check the result wording with the owner.

## Safety
- Real results only, from the owner. No invented numbers.
- Only people who gave to that campaign; opt-outs honored.

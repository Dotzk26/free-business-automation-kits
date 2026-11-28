# BONUS: Class pack counter

**What the owner gets:** for students who buy a pack of classes (for example a 5-class or 10-class pass, or a term), a simple count of classes used and classes left, updated from attendance, plus a friendly note when someone has one class left. Payments for packs stay in the owner's own tool: this counter only counts classes, never money.
**How it works:** a new **Packs** tab in the roster (one row per pack: Pack ID, first name, email, pack size, start date, expiry date if the owner uses one, notes). Claude counts the person's Attended = Yes rows (and, if the owner's rule says so, late cancels or no-shows) since the pack start, and works out classes left. When a pack reaches 1 class left, Claude drafts a short note for the owner's OK.
**Starting trust level:** 1 (Report) for counting. 2 (Draft) for every note.

## When to offer it
- After the first monthly summary, or when the owner mentions class passes, punch cards, terms, "I lose track of who has classes left", or students asking "how many do I have left?".
- Skip it if the owner's booking tool already tracks passes and they're happy with it.

## The rules that matter
- **No money in the roster.** The Packs tab never holds prices, amounts paid, card details or balances in money. The owner adds a pack row when their own tool shows it was bought ("Ava bought a 5-class pass today"), or Claude adds it from the tool's receipt email if the owner said receipts count.
- **The owner's rules decide** what uses a class: attended only (default), or also late cancels and no-shows (the owner's policy, in their words). Claude never decides a class is "used" on its own.
- **Expiry:** only if the owner uses one, exactly as they set it. No pressure wording ("use it or lose it!") unless the owner wrote it.
- **The "1 class left" note** is a booking-type email about their own pass, but if it mentions buying a new pack, it carries the opt-out line and footer.

## Set it up
1. With the owner's yes, add a **Packs** tab to the roster (keep a backup first): Pack ID, First name, Email, Pack size, Start date, Expiry (optional), Counts no-shows (Yes/blank), Classes used (formula: COUNTIFS on the Signups tab for that email, Attended = Yes, start date on or after the pack start, plus no-shows when the rule says so), Classes left (formula: pack size minus used, never below 0), Status (formula: Active / 1 left / Used up / Expired), Notes.
2. Create `my-business/automations/class-packs/` with `RULES.md` (what uses a class, expiry rule, the note wording, change log) and `log.md`.
3. No separate scheduled task: the count runs inside the daily class run (TASK-2) after attendance is marked. Update TASK-2 with one step: "Class packs: read [kit folder]/my-business/automations/class-packs/RULES.md, update the Packs tab view, draft '1 class left' notes".

## Ask the owner
1. Which packs do you sell? (Sizes, and whether they expire.)
2. Does a no-show or late cancel use a class? (Default: no, attended only.)
3. When someone has 1 class left, should I draft a short note? (Default: yes, for your OK.)
4. How do I know someone bought a pack? (You tell me, or your tool's receipt email.)

## How it runs
1. After attendance is marked (C9), recount each active pack.
2. Packs that just reached **1 left**: draft "Hi Ava, just so you know, your next class is the last one on your 5-class pass. [Owner's wording about a new pass, if they want it.]" for the owner's OK.
3. Packs **Used up** or **Expired**: list them in the REVIEW for the owner only. Nothing is sent unless the owner asks.
4. Students asking "how many classes do I have left?": draft the answer from the Packs tab for the owner's OK.
5. The monthly summary adds one line: active packs, packs used up last month.

## Test
Add 2 fictional packs to a copy of a sample roster (for example Ava and Josh in the yoga sample), mark attendance, and show the counts and one "1 left" note.

## Safety
- Counts only. No money, no balances in currency, no payment links unless the owner put one in the brief.
- When the count and the owner's records disagree, the owner's records win; fix the pack row and note why.

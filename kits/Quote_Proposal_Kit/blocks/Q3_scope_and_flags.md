# Block Q3: Scope and flags

**What it does:** reads a request (or the owner's site visit notes), turns it into clear line items, matches each one to the price book, and flags everything that is unclear, missing or not on the price list. Decides whether a quote can be drafted now, or whether a short "a few questions first" reply is better.
**Good for:** catching the missing size, date or detail before a wrong quote goes out.
**Starting trust level:** 1 (Report). It writes `lines.json` and a flags list in the quote folder. Nothing is sent.

## Ask the owner (mostly done in the business brief)
1. What do you always need to know before you can price a job? (the "must-know" list in the brief)
2. When should Claude ask the client questions first, and when quote with placeholders for you to fill?
3. Any matching rules? ("'deck repair' means item D-03", "weddings over 8 hours use package P-3 plus extra hours")

## How it runs
1. Read `request.md` in the quote folder, the brief's must-know list and the price book.
2. **List the scope** in plain words: what the client wants, quantities, sizes, dates, location area, deliverables, and anything they said they **don't** want.
3. **Match each part to the price book:**
   - exact match: item code, unit, quantity, unit price, "fixed" or "starts at";
   - a package fits: use the package as written, plus only the add-ons the client asked for;
   - no match: line with `[PRICE NEEDED: what]`;
   - quantity unknown: `[CHECK: what]` (never estimate a size, a count or hours);
   - minimum fee, call-out or travel fee applies per the price book: add it with its code.
4. **Flags** for the REVIEW, each in one line:
   - every `[PRICE NEEDED]` and `[CHECK]`;
   - must-know items the client didn't give;
   - anything outside the brief (area, job type, too small, too big, rush);
   - a stated budget much lower than the price book total (just note it; never cut prices);
   - legal, permit, insurance, warranty or contract questions (Needs owner);
   - matching choices Claude made that the owner should confirm ("matched 'full refresh' to package P-2").
5. **Choose the route** and say why in one line:
   - **Quote now:** all must-know items are there and every line has a price.
   - **Quote with placeholders:** only small gaps the owner can fill on approval (owner's setting).
   - **Questions first:** key items missing (no size, no date, no location). Q4 drafts a short, friendly email asking only for those things, and the tracker shows "Waiting for info".
   - **Needs owner:** summary only.
6. Write `lines.json` in the quote folder (one entry per line: code, description, quantity, unit, unit price or null, fixed or starts at, note) and `flags.md`.

## Test
Run it on 2 past requests the owner already quoted. Compare Claude's line items with what the owner actually quoted. Save any matching rule the owner gives in RULES.md.

## Safety
- No guessed quantities, sizes, hours or prices. A placeholder is always better than a guess.
- Never drop something the client asked for without flagging it; never add something they didn't ask for unless the price book says it's always included (for example a call-out fee).

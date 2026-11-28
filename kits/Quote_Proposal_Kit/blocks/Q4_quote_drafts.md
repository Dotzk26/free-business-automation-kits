# Block Q4: Quote and proposal drafts

**What it does:** builds the quote or proposal document from the owner's template and the line items from Q3, calculates the totals with a script, and writes a short cover email as a Gmail draft (or a paste message for app requests). Everything is marked DRAFT until the owner approves.
**Good for:** owners who spend an evening on every proposal, or send prices in a one-line text that looks less professional than their work.
**Starting trust level:** 2 (Draft). Files and drafts only. Nothing is sent here.

## Ask the owner (mostly done in setup)
1. Quote or proposal: which one for which jobs? (brief)
2. Your template, or the kit's? Logo and contact line?
3. Your terms text, or the sample template (marked TEMPLATE, NOT LEGAL ADVICE), or no terms section?
4. Cover email voice: greeting, sign-off, name and title.
5. Files you're happy to attach (portfolio, insurance certificate, brochure).

## The quote tool (created once in setup)
Create `my-business/quotes/quote_tool.py` (run with `my-business/.venv`). It:
- reads a quote folder's `lines.json` and the tax, discount and deposit rules from the price book;
- calculates each line total, subtotal, any price book discount, tax (only if the price book says so) and deposit, rounded the way the owner rounds;
- refuses to calculate a total if any line has no price, and prints the missing lines;
- fills the owner's .docx template with python-docx: replaces each `{{FIELD}}` (see `templates/template-fields.md`) and adds one table row per line item in the table that holds `{{ITEM}}`;
- saves `Q-0015 [client first name] v1 DRAFT.docx` in the quote folder and prints the totals.
Test it on 3 past quotes before first use; the totals must match what the owner charged.

## How it runs
1. Read `lines.json`, `flags.md`, the brief, the price book and RULES.md ("Approved examples").
2. **Questions first** route: no document. Draft a short email asking only for the missing items (2 to 4 short questions), in the brief's voice. Tracker: "Waiting for info".
3. **Quote** (short): business details, client name, quote number, date, valid until (from the price book), the line items table, totals, what's included and not included (from the price book and the client's request), the owner's payment and deposit wording, the owner's terms (or the sample, marked), and the acceptance line from the template.
4. **Proposal** (longer, for custom work): the same, plus sections the owner uses in past proposals, such as "Your goals" (in the client's own words from the request), "What we'll do" (scope from Q3), "Timeline" (**only** timelines the brief or the owner gives; otherwise `[CHECK: timeline]`), "Options" (only packages that exist in the price book), "Why us" (only facts from the brief; no invented awards, years or client counts), and "Next steps".
5. **Calculate** with `quote_tool.py`; never type a total by hand. Add the numbers a second way (a quick sum of the line totals) and compare. If they differ, stop and flag it.
6. **Mark it:** the file name and the first line say **DRAFT** until approved. Any section from the sample terms keeps the heading **TEMPLATE, NOT LEGAL ADVICE**.
7. **Placeholder check:** search the finished document for `[`. If any placeholder is left, the REVIEW item says "Can't be approved yet: fill [list]".
8. **Cover email** (60 to 120 words): greeting, one line thanking them for the details, the total (or "from" price) in one line, what's attached, how long the quote is valid, one easy next step ("reply to this email to go ahead or ask anything"), sign-off. Email requests: a **Gmail draft** in the client's thread, to the client only. If the Gmail tool can attach files (if available), attach the PDF or .docx after approval; otherwise the REVIEW says "Attach [file] before sending". Paste requests: the message text in the REVIEW, "paste and send in [app]".
9. Save `notes.md` in the quote folder (which price book date was used, matching choices, any owner instructions for this quote). Update the tracker: "Draft ready".

## Versions
Any change after the owner or client sees a quote makes a new version (v2, v3), with the same quote number. The old file stays; the tracker notes "v2". Never edit a sent quote file.

## Test
Draft one real quote in setup Stage 6. Open it with the owner, check every line against the price book out loud, then the totals, then the terms. Save their edits in RULES.md as "Approved examples" and in the template if it's a layout change.

## Safety
- Every number from the price book or the owner's written instruction for this quote. Nothing else.
- Never write new legal wording; the owner's terms are copied word for word.
- Never send here. Never attach files that aren't in the brief's "files I can attach" list or the quote itself.

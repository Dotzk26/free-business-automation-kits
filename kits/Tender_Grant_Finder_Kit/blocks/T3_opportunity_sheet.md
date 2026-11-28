# Block T3: Opportunity sheet

**What it does:** keeps one row per opportunity in the owner's opportunity sheet (Google Sheets or Excel): what it is, where it came from, the scores, the deadline, the owner's decision, and where the bid stands.
**Good for:** one place to see every tender and grant, instead of a cluttered inbox.
**Starting trust level:** 1 (Report). Writes only to the owner's own sheet.

## Ask the owner
1. Google Sheets or Excel? (SETUP Stage 5)
2. Do you already track bids somewhere? (Back it up first, then map columns.)
3. Do you want Skip rows kept in the sheet? (default yes, so nothing is lost; they're filtered out of the shortlist)

## The sheet
Template: `templates/Opportunity_Sheet.xlsx`, with tabs:
- **Start here:** how to use it, in plain words.
- **Opportunities:** one row per opportunity. Columns: Opp #, Date found, Source, Type, Title, Buyer or funder, Reference, Country or region, Link (owner opens), Value or grant, Currency, Submission deadline, Question deadline, Days left (formula), the 5 scores (0 to 5), Knockout, Weighted score (formula, 0 to 100), Band (formula), Why, Owner decision, Bid folder, Checklist status, Draft status, Open gaps, Submitted by owner (date), Result, Notes.
- **Weights:** the 5 weights and the thresholds. Must match `my-business/scoring-rules.md`.
- **Deadlines:** a simple list view for Go bids (Opp #, title, question deadline, internal review date, submission deadline).
- **Lists:** dropdown values (types, decisions, statuses, results).

## How it runs
1. **New rows** for each new opportunity from T2: next Opp # (never reused), today's date, all extracted fields, the 5 scores, knockout (if any), why. The weighted score, band and days left are formulas; on the Google Sheets route, write the same values the formulas would give if formulas aren't supported by the tool.
2. **Updates:** changes to existing opportunities (new deadline, clarifications) update that row and add a dated note. Owner decisions from T4 go in "Owner decision". T6 and T7 update checklist, draft and gap columns.
3. **Never** delete rows, overwrite the owner's own edits, or change "Submitted by owner" or "Result" unless the owner tells you.
4. **Excel route:** use `my-business/sheet_tool.py` (written in setup with openpyxl, in the kit's `.venv`) to add and update rows; if the file is open in Excel and locked, wait and retry once, then note it in the shortlist (HELP.md, "Sheet is locked").
5. **Backup** a dated copy once a week (T8).

## Test
Add the Stage 6 test opportunities. Open the sheet with the owner, on the computer and on the phone. Ask "Is anything hard to read?" Adjust column widths or order only if they ask.

## Safety
- The sheet holds opportunity facts and the owner's decisions only. No passwords, bank details or personal data of staff or references.
- Rows are never deleted; finished ones get a Result.

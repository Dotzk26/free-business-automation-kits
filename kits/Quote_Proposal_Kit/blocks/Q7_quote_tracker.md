# Block Q7: Quote tracker

**What it does:** keeps one simple list of every quote: who asked, for what, how much, when it was sent, whether it was viewed (if known), and whether it was accepted or declined. The owner can open it on the phone and see what's waiting.
**Good for:** "did I ever send Dana that bathroom quote?" without paying for quoting software.
**Starting trust level:** 1 (Report). It only writes to the owner's own tracker.

## Ask the owner
1. Google Sheets or Excel? Where should it live so you can open it on your phone? (SETUP Stage 5.)
2. Do you already track quotes somewhere? (Back it up first, then map its columns.)
3. Quote number format? (Default Q-0001, or continue the owner's own numbering.)
4. Which statuses make sense for you? (Start with the default list; rename if they want.)

## Columns (see `templates/tracker-columns.md`)
Quote # · Version · Date in · First name · Email or "paste" · Channel · Job · Type · Total · Status · Sent · Viewed · Valid until · Check-in date · Check-in sent · Decision date · Notes

**Statuses:** New · Waiting for info · Draft ready · Needs owner · Approved · Sent · Viewed · Accepted · Declined · No reply · Expired · Superseded · Do not contact

## How it runs
1. **Open the tracker** at the path in RULES.md. Google Sheets route: through the tool that can edit cells (if available). Excel route: with a small openpyxl script `my-business/quotes/tracker_tool.py` (created once in setup) that can add a row, update a row by Quote #, and read rows by status. If the file is locked, wait 5 minutes and try once more, then note it (HELP.md, "Tracker is locked").
2. **Add** each new request from Q1 as a new row, Status "New". Never add a request twice.
3. **Update** rows after each block: Q3 "Waiting for info" or "Needs owner", Q4 "Draft ready", Q5 "Approved", Q6 "Sent", Q1 replies ("Accepted", "Declined", a v2), Q8 "Check-in sent", "No reply", owner messages ("Q-0012 accepted", "Dana went with someone else").
4. **Viewed:** only when really known (the client replied or said so, the owner says so, or a proposal or e-sign tool the owner uses emails a "viewed" notice). Otherwise "not known". Never add tracking.
5. **Expired:** when "Valid until" passes with no decision, Status "Expired" (the owner can re-quote with current prices).
6. **Respect the owner's edits:** if the owner changed a status or note by hand, keep it. Add rows and update cells; never rewrite, reorder or delete rows.
7. Keep a dated backup copy once a week.

## Test
Add the requests found in setup Stage 1. Ask the owner to open the tracker on the phone. Change one status by hand on the phone and check Claude reads it back correctly at the next run.

## Safety
- First names, emails, short job descriptions and totals only. No full message copies, no full addresses, no card or bank data.
- Never share the tracker with anyone or change its sharing settings.

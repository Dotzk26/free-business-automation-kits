# Block P2: Price review sheet

**What it does:** keeps one simple sheet for the whole price change: the price list with the owner's new prices and a margin check, every current client with their old rate, new rate, group, notice dates, reminder date, reply and outcome, and a Summary of where everyone stands. Dates and statuses are formulas, so the sheet stays right even when Claude isn't running.
**Good for:** knowing at a glance who was told, who replied, who's at risk and whose new price starts when.
**Starting trust level:** 1 (Report). It only writes to the owner's own sheet.

## Ask the owner
1. Where should the sheet live so you can open it on your phone? (SETUP Stage 6.)
2. The dates: planned notice date and change date (from the price plan).
3. Default notice days, reminder days, and the month limits for long-term and recent clients.
4. A target margin, if you have one (optional).

## The sheet (see `templates/price-sheet-columns.md`)
Built from `templates/Price_Review_TEMPLATE.xlsx`. Tabs: **Start** (business, dates, notice and reminder days, segment limits, target margin), **Prices** (items, current price, cost, try a %, the owner's new price, margin check), **Clients** (one row per client and item), **Summary** (counts by status and segment, a rough money guide, the price list check, the next 14 days, log counts), **Log** (one line per thing that happened), **Lists** (dropdown values).

**Statuses (formula):** Not yet · Notice due · Tell in person · Told · Reply needed · At risk · Reminder due · Reminded · Changed · Stayed · Changed plan · Paused · Owner exception · Cancelled · Needs new rate · Missing info · Left out

## How it runs
1. **Open the sheet** at the path in RULES.md with openpyxl from `my-business/.venv` (create `my-business/price-review/sheet_tool.py` once, in setup, that can add a row, update cells by Client ID and item, read rows with their calculated status and dates, and append to the Log tab). openpyxl doesn't calculate formulas, so `sheet_tool.py` works out the same values in Python (the rules in `templates/price-sheet-columns.md`) when it needs a status or a date, and leaves the formulas in the file for Excel and Google Sheets to show. If the file is locked, wait 5 minutes and try once more, then note it (HELP.md, "Sheet is locked").
2. **New price column (Prices tab, column H) and per-client new rate (Clients, column M):** written **only** with the numbers in the owner's approved price plan or the owner's own words in chat ("Sofia's new rate is 125"), with the date and their words in the change log. Never anything else.
3. **Add** client rows from P1. Never add the same client and item twice (match Client ID and item; for new clients match email).
4. **Update** after each block: P9 Notice sent or Reminder sent date (only after the email really went, seen in Gmail Sent), P10 Reply and Outcome, owner's words ("told Grace today": Notice sent = today, Log "Told in person").
5. **Respect the owner's edits:** if the owner changed a cell by hand, keep it. Add rows and update cells; never rewrite, sort or reorder the Clients tab, never delete rows, never type over formula columns (grey headers).
6. Keep a dated backup copy before each batch of notices and once a week (`Price_Review-backup-YYYY-MM-DD.xlsx`) in `my-business/price-review/backups/`.

## Test
After filling it in setup, open the sheet with the owner. Check the Summary counts look right, then spot-check 3 clients: old rate, new rate, start date. Change one Reply by hand on the phone and check Claude reads it back at the next run.

## Safety
- First name, company or last initial, email, item, rates, dates and short notes only. No full message copies, full addresses, card data, amounts owed or ID numbers.
- Never share the sheet with anyone or change its sharing settings.
- The sheet never changes a price anywhere else. It's the owner's plan, not a switch.

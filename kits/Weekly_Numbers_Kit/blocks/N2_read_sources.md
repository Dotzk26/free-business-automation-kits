# Block N2: Read the sources

**What it does:** turns each input from N1 into the week's numbers: sales, orders, refunds, ad spend, inquiries, bookings, new customers (if available), staff hours and up to 2 custom numbers. Every number has a source; every gap has a reason.
**Good for:** getting the same numbers the same way every week, so weeks can be compared fairly.
**Starting trust level:** 1 (Report). Read-only on every source.

## Ask the owner (in setup; saved in RULES.md)
1. For each export: which column is the date, which is the amount, which rows are refunds, voids, tips, fees or tax? (SOURCES.md, "How to read an export".)
2. What counts as a sale for you? (numbers brief, section 2)
3. Gmail inquiries rule and Calendar bookings rule. (SOURCES.md)
4. Where are staff hours, and is any column private? (totals only by default)
5. What are your custom numbers and where do they come from?

## How it runs
1. **Python helper:** in setup, create `my-business/numbers/read_tool.py` (in `my-business/.venv`) that reads a CSV or Excel export, keeps only rows inside the week, and sums or counts the columns named in RULES.md. It prints totals only, never customer columns. Use it for every export; don't paste exports into the chat.
2. **Sales and orders:** from the sales source(s) in RULES.md. Sum the agreed amount column for sale rows; count orders by order ID (each ID once). If two apps both record sales (for example a POS and an online shop), add them only if RULES.md says so, and note each part in "Sources and gaps" ("POS 4,210 + online 1,030").
3. **Refunds:** from the same export (refund rows or a refund column), as a positive number. If the export doesn't show refunds: blank, "refunds not in this export".
4. **Ad spend:** sum the spend or cost column for the week, all campaigns, in the home currency. If the ads export is in another currency: blank, flag (never convert).
5. **Inquiries (Gmail, if set up):** count emails matching the rule, received in the week, new threads only, one per person per week. Add any typed count ("DM inquiries 6") and note "6 typed by owner".
6. **Bookings (Calendar, if set up):** count events matching the rule that started in the week; not cancelled or declined.
7. **New customers (if available):** only if a source shows it directly (for example a "first order" or "new client" column or report). Never work it out by guessing from names.
8. **Staff hours:** total hours for the week from the hours sheet or export.
9. **Custom numbers:** from their source in RULES.md or the owner's typed line.
10. **Self-check each number:**
    - compare with the app's own total if the export or email has one (SOURCES.md step 7);
    - compare with the 4-week average: if a number is more than 3 times or less than a third of it, re-check the column and the dates before using it, and flag it as "unusual, please confirm" even if it looks right;
    - negative sales, more orders than rows, hours over 24 a day per person: stop and flag.
11. **Output** to N3: one line per number (value or blank), its source (file or "Gmail rule" or "typed"), and the reason for any blank.

## Test
In setup Stage 4, read 2 to 4 past weeks and check one sales total against the app with the owner. Change the mapping until it matches exactly; save it in RULES.md.

## Safety
- Never fill a blank: no estimates, no last week's number, no averages.
- Read only; never log in to an app to "get the missing number".
- Customer names, emails, phone numbers, addresses and card digits never leave the export file.

# Block R6: Income entries

**What it does:** adds the money that came in to the same sheet, from the records the owner already has, so the summary shows income, expenses and the difference.
**Good for:** seeing the whole month on one page, not just costs.
**Starting trust level:** 1 (Report). It reads files the owner drops in and adds rows. It never logs in anywhere.

## Ask the owner
1. Where does income show up for you? Pick all that fit:
   - a sales report or export from your till, POS or online shop (CSV or PDF),
   - payout statements from a platform or payment app (exported by you),
   - invoices you sent that were paid (you mark them paid),
   - cash takings you count at the end of the day,
   - bank statement exports (CSV or PDF) that you download yourself.
2. How often can you drop them in? (daily for cash, weekly or monthly for exports; whatever is easy)
3. One row per sale, or one row per day or per payout? (Default: **one row per day per source**, e.g. "Card sales 12 Nov", "Etsy payout 15 Nov". Accountants usually prefer totals here; ask yours.)
4. Do payouts arrive after fees? (e.g. a platform pays 950 after 50 in fees.) If the statement shows the fee, record the full sale as income and the fee as "Platform and payment fees", or just the net, as the accountant prefers.

## How it runs
1. Read new files in `Income Inbox/` (and the `Quick entries` note for lines starting with "Income:" or "In:"). Same reading rules as R2: never guess; unclear means Please check.
2. Add rows with Type = Income, Category from the owner's income list, "Received in" from their list, Source = Export or Typed, and the file link (R4).
3. Fees shown on payout statements: one expense row in "Platform and payment fees", if the owner chose that in step 4.
4. **Duplicate check** (R5) against existing income rows: same source, same date, same amount. A payout and the same money in a bank export are the same income: record it once (the source the owner picked as the main one) and skip the other, noting it in the log.
5. Move processed income files to `Income Done/<YYYY-MM>/`. Never delete.

## Test
The owner drops one real sales report or payout statement (or types "Income: 640 cash sales today"). Add it, show the row and the updated Monthly Summary, and ask "Is this the right amount?"

## Safety
- Never log in to a bank, payment app, POS or marketplace to fetch numbers, even if the owner offers. Exports are downloaded by the owner.
- Never record a customer's card or bank details, or personal details beyond a business or first name.
- Income totals are records, not tax figures. Tax questions go to the accountant.

# Block D7: Year-end giving statements

**What it does:** once a year, drafts one giving statement per donor: every gift they made in the statement year (date, amount, fund, receipt number if used), the total, and the organization's approved statement wording. Email or printable letter.
**Good for:** donors who want one summary for their records, and treasurers who dread doing 80 of them by hand every January.
**Starting trust level:** 2 (Draft). Always drafts; the approver approves every statement (in batches).

## Before this block runs
- The statement part of `my-org/receipt-template.md` is approved (RULES.md: "Statement wording approved by [name, role] on [date]"; it can be the same approval as receipts). If not, D7 drafts nothing.
- All gifts for the year are imported: ask the owner to drop the final exports for the year (every source) and confirm cash and cheques are typed in. Run D1 and D2 first.
- Not tax advice. Claude fills the approved wording.

## Ask the owner
1. Which year? (START sheet, "Statement year". Default: the year just ended, in January.)
2. Everyone who gave, or only donors above an amount, or only those who ask? (Their rule.)
3. Email, post, or both? Who signs?
4. By when should statements be out? (Their rule or their accountant's.)

## How it runs
1. Set the START sheet's "Statement year" with the owner (and put it back to the formula afterwards if they want).
2. List donors with "Given in statement year" above zero (or an in-kind gift that year), who match the owner's rule. Skip anonymous gifts and donors with Receipt by "None".
3. **Draft each statement** from `letter-templates/05_year_end_statement.md` and the approved wording: greeting, a short thank-you (one impact fact from the brief, from that year), the table of gifts from GIFTS (date, amount, fund, receipt #), the total, the approved statement wording, sign-off. Repeat monthly gifts appear here even though they had no separate thank-you. In-kind gifts are listed by description, never with a value unless the owner gives one.
4. **Check before the REVIEW:** the total equals the sum of the listed gifts and matches the sheet's "Given in statement year"; flag any donor with a refund, a duplicate question, or a gift in another currency.
5. **REVIEW in batches** of up to 25 statements, each with its table, so the approver can check them calmly. Contact OK "No" donors still get a statement if their Receipt by is Email or Post (it's a record of their own gifts), unless the owner says otherwise.
6. After approval, D6 sends (or the approver posts), spread over several days if needed to stay under the daily limit. Copies go to `my-org/letters/<year>/statements/`.
7. Log: statements drafted, approved, sent, skipped (with reasons).

## Test
Draft statements for 2 donors from the sample sheet or the real sheet (one monthly donor, one with several gifts). The owner checks every line against the sheet.

## Safety
- Totals from the sheet only, checked twice. Never round or estimate.
- Only the approved wording. No "this gift is deductible" unless the approved template says it.
- One statement per donor per year. A corrected statement is marked "Replacement statement" and needs approval.

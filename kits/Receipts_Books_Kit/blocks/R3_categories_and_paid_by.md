# Block R3: Categories and paid by

**What it does:** gives each receipt a category from the owner's own list and records who paid (or where money came in), so the month-end summary adds up the way the owner and accountant want.
**Good for:** consistent books without the owner thinking about labels every night.
**Starting trust level:** 1 (Report). It labels rows in the owner's own sheet only.

**Important line (say it in setup, and keep it in the sheet's Start here tab):** "Your accountant decides categories and deductions." The categories are bookkeeping labels to keep things tidy. Claude never says whether something is deductible, claimable or tax-free.

## Ask the owner
1. Show the starter list (`categories/STARTER_categories.md`). Which ones fit, which to rename, which to add? Has your accountant given you a list or a chart of accounts? (If yes, use theirs exactly.)
2. Your usual vendors: which category does each go in? (e.g. "Costco is always Stock", "Uber is Travel"). These become **vendor rules** in RULES.md.
3. Who pays and how? List each payment method with a nickname in words (e.g. "Business card", "Personal card", "Cash", "PayPal", "Staff (Ana), pay back"). **No card or account numbers.** Which one is the default?
4. For income: where does money come in? (e.g. "Bank account", "Stripe payouts", "Cash drawer", "PayPal")
5. Things that are sometimes business, sometimes personal (fuel, phone, meals)? Default: Claude asks via Please check the first few times, then follows the owner's answer as a rule.

## How it runs
1. **Category**, in this order:
   1. a vendor rule in RULES.md (exact vendor name),
   2. the owner's answer to an earlier Please check for the same vendor (saved as a new vendor rule, with the owner's OK),
   3. the best fit from the owner's list, based on what was bought, marked confidence medium,
   4. nothing fits or it's a mixed receipt (business and personal items): "Not sure (ask accountant)" plus Please check.
2. **Paid by** (READING_SETUP.md, "Card digits"): payer subfolder, then payment words on the receipt matched to the nicknames, then the default. Two possible matches: Please check "which card?".
3. **Staff paid out of pocket:** mark "Staff (<first name>), pay back" in Paid by so the owner sees what they owe staff. Claude never pays them back.
4. **New category idea:** if the same "Not sure" kind of cost shows up 3 times, suggest a new category in the summary. Never add one without the owner's yes.

## Test
Run R2 and R3 on the 3 test receipts. Ask the owner "Is the category right? Is 'paid by' right?" Save every correction as a vendor rule.

## Safety
- No tax or deduction opinions, even when asked directly. Answer: "That's a question for your accountant. I can mark it so you remember to ask."
- Never store card or account numbers as a way to tell payment methods apart.

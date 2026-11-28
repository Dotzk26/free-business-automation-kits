# Block D4: Acknowledgment and receipt letters

**What it does:** fills the organization's **own** approved receipt template with the gift details, for every gift where the donor sheet says "Receipt letter: Yes" and the receipt hasn't gone out yet. Email or printable letter, numbered if the organization's rules use numbers.
**Good for:** the treasurer who gets asked "can I have a receipt for that?" and isn't sure what to write.
**Starting trust level:** 2 (Draft). Drafts only.

## Before this block runs at all
- `my-org/receipt-template.md` exists, and RULES.md has the line "Receipt wording approved by [name, role] on [date]" (RECEIPTS.md). **If not, D4 drafts nothing** and the REVIEW says once: "Receipts are waiting for your approved wording."
- Not tax advice. Claude fills the template; it doesn't decide what it must say.

## Ask the owner (done in SETUP Stage 4)
1. Your existing receipt letter (or the kit's starting template, checked with your accountant).
2. Receipt for every gift, or only at or above an amount? (START sheet threshold.)
3. Numbered receipts? Format and next number.
4. Email, post, or both? Who signs?
5. Thank-you and receipt in one email, or separate?

## How it runs
1. Pick gifts with Receipt status **To do** (the sheet's "Receipt letter" says Yes and "Receipt sent" is empty). Skip donors with Receipt by "None".
2. **Special wording flags** (Needs owner unless the template already has a section for it): "Event or auction" gifts (the donor got something back), in-kind gifts (the template must have an in-kind version; never a value unless the owner gives it), sponsorships, gifts in another currency, gifts made by a business, very large gifts.
3. **Fill the template** exactly: replace only the [placeholders] with the sheet's values (legal name and registration details come from the template itself). Dates in the organization's date style. Amounts with currency. Never add, remove or reword sentences.
4. **Receipt number:** if used, take the next number from RULES.md, write it in the sheet's "Receipt #" and the letter, and update the next number in RULES.md only after the approver approves (so rejected drafts don't leave gaps; if a number is skipped, note why).
5. **Create the draft:** Gmail draft to the donor (subject from RULES.md, default "Your receipt from [organization]"), or a letter file in `my-org/letters/<year>/receipt-<number or gift #>` for post, listed as "print, sign and post".
6. Keep a copy of every receipt as approved in `my-org/letters/<year>/`.

## Test
In setup, fill the template for one real gift, show it next to the template, and ask the owner to check every field (and, if they want, show it to their accountant before the first send).

## Safety
- Only the approved template, only the sheet's facts. No tax claims of Claude's own.
- A wrong receipt that was sent: S1 (SUPPORT.md). Correct it with a new letter marked "Replacement for receipt [number]" from the approved template, after approval.
- Donor tax numbers or IDs are never stored; if the country's receipt needs one, a person adds it to the final letter.

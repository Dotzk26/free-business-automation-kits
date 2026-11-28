# RECEIPTS: how receipt and statement wording works in this kit

**Read this first, and say it plainly to the owner:** this kit is not tax or legal advice. What a donation receipt or acknowledgment must say depends on the country, the type of organization (registered charity, church, club, informal group) and the kind of gift. Claude does not decide what the rules are. The organization uses **its own** receipt wording, checked by its treasurer and accountant (or its tax office's own guidance for charities). The kit gives a starting template and examples marked **"adapt to your country"**.

## The three kinds of letters
| Letter | What it is | Wording comes from | Block |
|---|---|---|---|
| **Thank-you** | A warm, personal thank-you for a gift. Not a tax document. | The org brief (voice, impact facts) | D3 |
| **Acknowledgment or receipt letter** | A formal letter confirming the gift. Some donors need it for their taxes; some countries have rules about what it must contain. | `my-org/receipt-template.md` (the org's own, approved) | D4 |
| **Year-end giving statement** | One letter per donor listing all their gifts in the year, with the total. | `my-org/receipt-template.md` (statement part) and `letter-templates/05_year_end_statement.md` | D7 |

A thank-you and a receipt can be one email (thank-you on top, receipt details below) if the organization wants that; RULES.md says which.

## How the template gets approved
1. The owner gives Claude their existing receipt letter, or starts from `letter-templates/02_acknowledgment_receipt_letter.md`.
2. Claude marks every gift detail as a placeholder ([donor name], [date received], [amount], [gift description], [receipt number]) and keeps every other word exactly as given.
3. **The owner checks it with their accountant** (or the person who handles their tax filings) and tells Claude who approved it and when. Claude writes that in RULES.md: "Receipt wording approved by [name, role] on [date]".
4. Until that line exists, Claude drafts **no receipts and no statements**. Thank-yous still go out.
5. When the wording changes, the new version replaces the old one with a new approval line. The old version is kept as `my-org/receipt-template-old-<date>.md`.

## Questions to take to your accountant (Claude can print this list for the owner)
- Do we need to send a written receipt or acknowledgment for every gift, or only above an amount? By when?
- What must it contain? (Organization's legal name, registration or charity number, donor name, date, amount, a description of goods for in-kind gifts, a statement about goods or services given in return, a receipt number, a signature...)
- How do we word gifts where the donor got something back (event tickets, dinners, auction items, raffle tickets)?
- How do we handle in-kind gifts? Do we state a value or only describe the goods?
- Can one year-end statement replace separate receipts for small or monthly gifts?
- Can receipts be sent by email, or must some be on paper and signed?
- Do we need to keep copies, and for how long?
- Is there an official form, scheme or declaration in our country that donors or we must fill in (for example a scheme that lets the charity reclaim tax on gifts)? Who handles it?

## What Claude does and doesn't do
- **Does:** fill the approved template with the gift details from the donor sheet; number receipts if the rules use numbers; keep a copy of each sent letter in `my-org/letters/<year>/`; flag gifts that look like they need special wording (event, auction, raffle, in-kind, sponsorship, very large, conditional).
- **Doesn't:** decide whether a gift is deductible, value goods, change the approved wording, add tax sentences, answer donors' tax questions (those are "Needs owner": "please ask your own tax adviser"), or file anything with any tax office.

## Country examples
See `letter-templates/RECEIPT_EXAMPLES_adapt_to_your_country.md`. Every example there is labeled **"Example only. Adapt to your country. Check your local rules and your accountant."** Never use an example as is.

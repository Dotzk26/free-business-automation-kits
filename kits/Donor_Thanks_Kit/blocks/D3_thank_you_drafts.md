# Block D3: Thank-you drafts

**What it does:** writes a personal thank-you for each new gift, within the number of days the organization chose (default 2), in the organization's own voice, with one real impact fact. Email donors get a **Gmail draft**; donors without email get a letter file for post (or a note "owner decides").
**Good for:** making every donor feel seen, not only the big ones, even when the treasurer is a volunteer with a day job.
**Starting trust level:** 2 (Draft). Drafts only. Nothing is sent here.

## Ask the owner (mostly done in the org brief)
1. Letter language and tone; greeting and sign-off; who signs (name and role).
2. 2 or 3 thank-yous they sent that they liked (saved as "Approved examples" in RULES.md).
3. Real impact facts with dates (the brief).
4. Which gifts need a person, not a draft (the brief, "Special gifts").

## How it runs
1. Read `my-org/org-brief.md` and the "Letter notes" and "Approved examples" in RULES.md every run.
2. Pick gifts with Thank-you status **Due** or **Overdue** (overdue first). Skip "Not needed" (repeat monthly gifts), "Skip: no contact", anonymous gifts and gifts already in an open REVIEW.
3. **Needs owner, no draft** (2-line summary for the REVIEW instead): gifts over the brief's personal-touch amount, unclear tribute or memorial details, conditional gifts, sponsorships, gifts from minors, bequests, anything with a complaint or question.
4. **Write the thank-you** from `letter-templates/01_thank_you_email.md` (or `03_in_kind_acknowledgment.md`, `04_monthly_donor_welcome.md`):
   - **Greeting** from the DONORS row;
   - **The thanks**, specific: amount and fund ("your gift of £25 to our winter appeal"), or the goods for in-kind gifts (as described, no value);
   - **One impact fact** from the brief that fits the fund, in a sentence. If none fits, a general one. Never invent;
   - **First gift / returning donor:** a warm welcome for a first gift; for a returning donor, "thank you for giving again" (never mention totals unless the brief says to);
   - **Tribute gifts:** name the person honored exactly as in the record, flagged "check names" in the REVIEW;
   - **Sign-off** with the signer's name and role from the brief.
   Keep it short: 80 to 150 words. No asks for more money in a thank-you, ever.
5. **Receipt in the same email?** If RULES.md says "thank-you and receipt together" and D4 applies, D4 adds the receipt part below; otherwise the receipt is a separate draft.
6. **Create the draft:** email donors, a new Gmail draft to the donor's own email only, subject from RULES.md (default "Thank you, [first name]"), no CC or BCC. Post donors: a letter file in `my-org/letters/<year>/` (Word with python-docx, or text), listed in the REVIEW as "print and post". No email and no address: REVIEW note "no contact details: owner decides".
7. If the gift is already overdue, say so in the REVIEW flags (not in the letter).

## Test
Draft thank-yous for 3 real recent gifts (one first-time donor, one returning, one in-kind or cash if they have one). Ask: "Is this how you'd thank them? What would you change?" Save the owner's edits as "Approved examples" in RULES.md.

## Safety
- Real amounts, real funds, real impact facts only. No invented numbers, stories, matching gifts or urgency.
- No tax wording in a thank-you unless it comes from the approved receipt template (D4).
- Sign with the name the owner chose. Never pretend a person wrote it by hand.
- Never send here.

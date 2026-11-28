# BONUS: Contractor quotes side by side

**What the owner gets:** when 2 or more quotes arrive for the same job (by email, or pasted), Claude lays them out in one simple table: who, price, what's included, what's not, start date, how long, warranty or guarantee they state, payment terms, how long the quote is valid, and anything unclear. Plus a short list of questions the owner may want to ask each contractor. The owner decides; Claude never picks one or accepts anything.
**How it works:** reads the quote emails (or PDFs attached to them, if the Gmail tools can read them) and the owner's pasted quotes for one Job ID, copies the facts exactly as written, and writes `my-business/automations/quotes/<Job ID>-quotes.md`. Asking for quotes uses the normal job request (M5), only to contractors on the owner's list.
**Starting trust level:** 1 (Report) for the comparison. Any reply to a contractor (questions, "yes, go ahead", "no thank you") is a draft at Level 2, written only after the owner decides.

## When to offer it
- After the first full week, or when the owner mentions quotes, estimates, "two plumbers gave different prices", or a bigger job (roof, boiler, renovation).

## The rules that matter
- **Facts only, word for word.** Prices, inclusions, dates and terms exactly as each quote states them. If a quote doesn't say something, the table says "not stated", never a guess.
- **No recommendation.** Claude never says which quote is best, cheapest overall, safe, compliant, licensed or good value. It can point out plain differences ("Quote B doesn't mention removal of the old unit").
- Never accept, decline or negotiate a quote, and never sign or click anything. The owner replies (Claude drafts after the owner decides).
- Only contractors on the owner's Contacts list (or new ones the owner adds there themselves). Claude never finds contractors for quotes.
- Licences, insurance and certifications: Claude can note what each quote states, and suggest the owner checks them with the contractor or the official register; it never confirms them.

## Set it up
Create `my-business/automations/quotes/` with `RULES.md` (what to compare, extra columns the owner wants, change log) and `log.md`. No scheduled task needed: it runs when quotes arrive (the desk check notices replies with a quote for a job and adds a REVIEW line "2 quotes in for J-0042: compare them?") or when the owner says "compare quotes for J-0042".

## Ask the owner
1. What matters to you when comparing? (Price, start date, warranty, payment terms, clean-up.)
2. Any columns to add? (For example "parts brand", "who supplies materials".)
3. Should I draft a request for quotes to 2 or 3 of your contractors for bigger jobs? (default: only when you ask)

## How it runs
1. Collect every quote for the Job ID: email bodies, readable attachments, pasted text. Note where each came from.
2. Fill the table:

| | [Contractor A] | [Contractor B] |
|---|---|---|
| Price (as stated, with tax note as stated) | | |
| What's included | | |
| What's not included / extras | | |
| Earliest start | | |
| How long | | |
| Warranty or guarantee stated | | |
| Payment terms stated | | |
| Quote valid until | | |
| Unclear or missing | | |
| Source | email [date] / pasted | |

3. Add "Questions you may want to ask" (max 5, plain, for example "Does the price include removing the old heater?").
4. Put a REVIEW line with the file path. Nothing is sent. After the owner decides ("go with A"), draft the reply to A and, if the owner wants, a polite "thanks, not this time" to B, both for the owner's OK. Update the sheet (Assigned to, Notes "quote accepted by owner [date]").

## Test
Compare 2 real (or the owner's old) quotes. Ask: "Is anything missing or wrong?" Save their preferences in RULES.md.

## Safety
- Copy, don't judge. No recommendation, no safety or compliance claims, no legal reading of contract terms.
- Never accept, sign or pay. Replies only after the owner's decision and OK.

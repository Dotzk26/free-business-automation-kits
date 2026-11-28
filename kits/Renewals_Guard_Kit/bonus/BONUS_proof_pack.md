# BONUS: Proof pack for clients, landlords and inspectors

**What the owner gets:** when a client, event organiser, landlord, marketplace or inspector asks "please send your current insurance certificate and license", Claude finds the **current, verified** documents from the deadlines sheet, copies them into one dated folder, checks none expires before the date they're needed, and drafts a short cover email for the owner to send.
**How it works:** reads the sheet (only rows that are Verified and not past their expiry) and the source documents' paths. Copies files; never edits or moves the originals.
**Starting trust level:** 2 (Prepare). The owner checks the pack and sends the email themselves.

## When to offer it
- After the first monthly summary, or when the owner mentions tenders, event or market applications, new commercial clients, landlord requests, or inspections.

## Set it up
Create `my-business/automations/proof-pack/` with `RULES.md` (which documents usually go in a pack, where packs are saved, cover email voice, never-include list, change log) and `log.md`. No scheduled task: it runs when the owner asks ("make a proof pack for the market organiser, needed by 15 March").

## Ask the owner
1. Which documents do people usually ask for? (for example liability insurance certificate, business license, food permit, gas registration, company registration)
2. Where should packs go? (default: `Renewals Guard/Proof packs/<date> <who>` in Drive)
3. Documents that must never be sent? (default: full policies with personal details, ID documents, staff personal certificates unless the owner says so)

## How it runs
1. The owner says who it's for, which documents, and the date they're needed.
2. For each document: find the sheet row. Include it only if **Verified by owner = Yes** and the expiry date is **after** the needed date. Otherwise list it as "missing or expiring before [date]" with the act-by date, and offer the document request draft (`templates/drafts/3_request_document.md`) or the renewal reminder.
3. Copy the current files (the source paths in the sheet) into the new pack folder, with clear names (`Liability insurance certificate, expires 2027-03-01.pdf`). Never edit, crop or alter a document. Never create or fill in a certificate.
4. Draft a cover email in Gmail (to the person the owner names), listing what's attached and each expiry date, with the files attached only after the owner looks at the pack and says "attach them".
5. Log what went into the pack (item names and dates only).

## Test
Make one pack for a pretend request ("the market organiser wants insurance and the food permit by next month") and show the folder and the draft. Don't send.

## Safety
- Never change a date, a name or any detail on a document, and never make a document look current when it isn't. If something is expired or missing, say so plainly.
- Only verified, current documents. Only to the recipient the owner names. The owner sends.
- Check the pack has no ID numbers, bank details or staff personal data the owner didn't approve.

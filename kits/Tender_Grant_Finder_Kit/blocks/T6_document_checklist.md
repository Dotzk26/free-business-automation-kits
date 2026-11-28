# Block T6: Document checklist

**What it does:** for every Go, reads the tender or grant documents the owner saved in the bid folder and writes one checklist of everything the submission needs: forms, questions and word limits, attachments, certificates, declarations, pricing schedules, format rules and dates. Each item shows whether the proof library already covers it.
**Good for:** not losing a bid because one form or certificate was missing.
**Starting trust level:** 1 (Report). Writes only the checklist file and sheet status.

## Ask the owner
1. Where do you save the documents? (default: the bid folder Claude made: `my-business/bids/<Opp#>_<short-title>/documents/`)
2. Who else helps on bids? (names only for the "who" column; Claude contacts nobody)

## How it runs
1. **Wait for the documents.** If the bid folder's `documents/` is empty, the REVIEW says "Please open the link and save the documents for #41". Claude never downloads from the portal.
2. **Read every document** (PDF, Word, Excel; convert to text in the bid folder with the setup packages). List the files read and any it couldn't read.
3. **Build** `CHECKLIST.md` in the bid folder from `templates/bid-checklist-template.md`:
   - **Key facts:** buyer or funder, reference, value, lots, contract length, submission method (portal name), submission deadline, Q&A deadline, validity period.
   - **Pass or fail requirements** (mandatory items, minimum turnover, insurance levels, certificates, registrations), each marked **Have it** (with the proof file), **Gap**, or **Owner to check**.
   - **Questions to answer:** number, the question in short, word or page limit, weighting if given, and which proof files could support it.
   - **Attachments and forms:** each one, with "Claude can draft" (narrative from proof) or "Owner completes" (forms, pricing, financial statements, declarations).
   - **Declarations and signatures:** every one, marked "Owner completes and signs". Claude never fills these.
   - **Format rules:** file types, fonts, naming, language, page limits, portal upload limits.
   - **AI-use rules:** quote any rule in the documents about AI use or disclosure. If found, it goes to the top as "Needs you first".
   - **Questions you might ask the buyer** (unclear points), for the owner to decide and submit themselves before the Q&A deadline.
4. **Update the sheet:** Checklist status ("Ready", "Waiting for documents"), Open gaps (count).
5. Add the checklist summary to the next REVIEW: "#41 checklist ready: 14 items, 9 covered, 3 gaps, 2 owner-only forms."

## Test
Build a checklist from one real past tender or grant the owner saved (Stage 6). Ask "Did I miss anything you know they always ask for?"

## Safety
- Read only for the documents. Never edit the buyer's forms; never fill pricing, financial or declaration forms.
- A checklist is a helper, not a guarantee of compliance. The owner checks it against the documents. Say so at the top of each checklist.

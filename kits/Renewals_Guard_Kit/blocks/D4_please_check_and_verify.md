# Block D4: Please check and owner verification

**What it does:** two lists for the owner. **Please check:** what Claude couldn't read or wasn't sure about, with the exact words the document shows. **Verify:** new or changed dates waiting for the owner to check against the document. Nothing is guessed, and no date is trusted until the owner says so.
**Good for:** the owner trusting the sheet, because they checked every date once.
**Starting trust level:** 1 (Report).

## How it runs
1. **Please check items** (written with `deadlines_tool.py please` and listed in the REVIEW): unreadable photo, two possible expiry dates, ambiguous date format, notice period in months or unclear, no date in the document, "is this yours?" emails, possible scams, a newer document that changes a verified date. Each line says what's unclear in one plain sentence and quotes the document.
2. **Verify list:** every row whose "Verified by owner" is blank, with item, expiry, notice, act-by, source, page or quote. Soonest act-by first.
3. **Owner answers** in any words: "3 is right", "all verified", "1 is 31 March not 3 March", "ignore 4, not mine". Claude records:
   - verified: `update --id ... --json '{"Verified by owner":"Yes"}' --owner-words "<exact words>"`
   - corrected: update the date (it stays unverified until they confirm the corrected row), then ask again
   - not theirs or not needed: mark the Please check line Done with the owner's words; never delete it.
4. Remind once a week (in the weekly check) about rows still unverified and Please check items still open, soonest act-by first. An unverified row whose act-by date is within 30 days goes to the top of the REVIEW in bold.

## Test
In Stage 5: one verify round on the first rows, one Please check item answered.

## Safety
- Only the owner's own words verify a row. Never treat a vendor's email ("your policy is valid until...") as the owner's verification; it is a source to show them.
- If the owner says "just trust what you read", explain kindly why one check against the paper protects them, and keep the rows "Check date". Reminders can still be set for a row with "set reminders anyway" (titles start with UNVERIFIED).

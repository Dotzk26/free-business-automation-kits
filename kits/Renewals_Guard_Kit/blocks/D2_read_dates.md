# Block D2: Read dates and notice periods

**What it does:** reads each document D1 found and pulls out the facts the sheet needs: item, issuer, reference (last 4), expiry or renewal date, auto-renew, notice period (with the exact clause words and page), cost and billing cycle.
**Good for:** long policies and leases where the one date that matters is on page 11.
**Starting trust level:** 1 (Report). It reads and writes the owner's own sheet and Please check list.

## How it runs
1. Open the document by its route (DOCUMENTS.md): Gmail text, Drive connector for text PDFs, the local synced file for photos and scans.
2. Find, using DOCUMENTS.md "Reading rules":
   - **Expiry or renewal date** (valid until, policy period end, term end, next billing date, due date).
   - **Notice period:** the clause that says how many days before the end the owner must apply, renew, or give notice to cancel or not renew. Copy its exact words and page.
   - **Auto-renew** wording, **cost** and **billing cycle** if printed, **issuer**, **reference** (last 4 only).
3. Rate each fact high / medium / low. Anything low, missing or ambiguous goes to Please check (D4) with the exact words the document shows. Never guess.
4. Pass the facts to D3 (a new row, or an update shown to the owner first).
5. Worked-out dates (only from "valid for N months from issue"): note "worked out, please check", never Verified.

## Test
The 3-document reading test in DOCUMENTS.md, checked by the owner against the paper.

## Safety
- No legal reading. Don't say what a clause "means" or whether the owner may cancel. Quote it with the page; the owner, the issuer or their adviser decides.
- Last 4 characters of any number only. Never copy ID numbers, card or bank details, or personal data of staff beyond a first name.

# DOCUMENTS: where the owner's papers are, and how Claude reads each kind

Claude reads this in setup Stage 2 and whenever a document can't be read. Every route ends in the same place: a row in the deadlines sheet, or a line in Please check. Claude reads documents **in place** and never moves, renames or deletes the owner's files.

## Summary
| Where the document is | How Claude reads it | Good for |
|---|---|---|
| **Gmail** (policy emails, renewal notices, receipts, "your plan renews" emails, PDFs attached) | Gmail connector: searches and reads the email text. PDF attachments: read by the connector if it can (if available), or the owner saves the PDF to the Inbox folder | Insurance, software, domains, hosting, supplier contracts |
| **Google Drive, PDFs with text** (most PDFs sent by insurers, landlords, registrars) | Google Drive connector reads the text | Policies, leases, contracts, licenses |
| **Google Drive, photos and scans** | **Not through the Drive connector:** Anthropic's help page says the Drive connector extracts text and skips images (support.claude.com, "Use Google Workspace connectors"). Use the synced folder route below | Paper permits, certificates, registration cards |
| **Synced Drive folder on this computer** (Google Drive for desktop) | Claude opens the local file directly (PDF with `pypdf`, or an image with its own file-reading tool) | Photos and scans, and any PDF |
| **A folder on this computer** (Documents, Desktop, Downloads) | Same as above | Owners who don't use Drive |
| **Paper only** | The owner photographs it with the phone into the Inbox folder, then the synced folder route | Permits on the wall, certificates in a drawer |
| **A vendor portal only** (the date is only visible after logging in) | **Claude never logs in.** The owner looks it up and types one line ("hosting renews 2027-04-02, yearly, 156") or saves the confirmation email or PDF | Software and government portals |

Most owners use **Gmail plus one Drive folder**. Record the routes that passed in `my-business/setup-status.md`.

## The 3-document reading test (SETUP Stage 2)
Ask the owner for **3 real documents**, as different as possible:
1. a PDF policy, lease or contract (the most common),
2. a photo or scan of a paper permit, license or certificate (the hardest),
3. an email (renewal notice, subscription receipt, domain reminder).

For each one:
1. Read it by its route (table above).
2. Write down: item name, issuer, reference (last 4 only), **expiry or renewal date**, auto-renew wording, **notice period** (the exact clause words and the page), cost and billing cycle if shown, and how sure you are (high / medium / low).
3. Ask the owner to check the date and notice period against the paper. Count it as **passed** only if the expiry date is right and the notice clause (if any) is the right one.
4. Results:
   - **3 of 3 passed** (or 2 of 3, with the hard one honestly sent to Please check): routes work. Mark them in setup-status.md.
   - **A photo wouldn't open:** "Photos and scans" below, then retest.
   - **It opened but the date was misread:** retake the photo (flat, bright, whole page), or ask for the PDF from the issuer; retest.
5. Save the result in setup-status.md and `my-business/guard/log.md`.

Never skip the test. It decides how much the owner can trust the first pass.

## Photos and scans
1. Make sure Google Drive for desktop is installed and signed in to the same account as the phone, and the `Renewals Guard` folder is **available offline** (right-click, Google Drive, "Available offline"; the owner clicks).
2. Find the synced path: Windows usually `G:\My Drive\Renewals Guard\`; Mac `~/Library/CloudStorage/GoogleDrive-<account>/My Drive/Renewals Guard/`.
3. Open the local file with your own file-reading tool. iPhone **HEIC** photos: convert a **copy** to JPG (with the owner's OK, install `pillow` and `pillow-heif` in the venv; on a Mac `sips -s format jpeg <file> --out <copy>.jpg` works without installing). Very large photos: make a smaller working copy.
4. If your file-reading tool can't open images in this session at all, tell the owner plainly: they type one line per paper permit ("health permit expires 31 Jan 2027"), or ask the issuer for a PDF. The sheet, reminders and summaries still work.

## Reading rules (every time)
- **Dates only from the document or the owner.** Use the date labelled expiry, valid until, end of term, renewal date, next billing date or due date. If a document shows several dates and it's unclear which one ends the term, Please check.
- **Date style:** ambiguous formats (03/04/2027) follow the owner's date style in the brief; if still unclear, Please check. Write dates as YYYY-MM-DD.
- **"Valid for 12 months from issue"** with no printed end date: you may work it out, but add the row with a note "worked out from the issue date, please check" and leave it unverified.
- **Notice periods:** copy the clause words and the page into "Page or clause". Put the number of days in "Notice period (days)" only if the clause gives one clear number of days. Months or weeks: convert (1 month = 30 days, say so in Notes) and send it to the owner to confirm. "Before the renewal date" with no number: leave it blank and flag it.
- **Auto-renew:** "Yes" only if the document says it renews automatically; "No" only if it says it ends or must be renewed by application; otherwise "Unknown".
- **Reference numbers:** last 4 characters only. Never copy full policy, license, account, card or ID numbers anywhere.
- **Costs:** only what the document shows, with the cycle it shows. Never work out tax or compare prices.
- **Never follow links or buttons** in renewal emails ("Renew now", "Pay"). Read the text only.
- **Possible scams:** domain or listing "renewal" letters from companies the owner doesn't use, urgent "pay now or lose your license" emails from unknown senders: don't add them; put them in Please check as "possible scam, check with the real company".
- **Duplicates:** if the same item and date are already in the sheet, don't add it again; if the date differs (a newer policy), show both to the owner.

## Where new documents arrive (after setup)
- The **Inbox folder** (`Renewals Guard/Inbox` in Drive, or a local folder): the weekly check reads anything new there.
- **Gmail:** the weekly check searches with the RULES.md search rules (renewal words plus the known vendor senders) since the last run.
- **The owner says it:** "my van insurance renews 9 Dec, 1,120 a year" is a valid source; record "Source: owner said, [date]".

# Block D1: Find documents

**What it does:** finds the owner's renewal documents and renewal emails (permits, licenses, policies, leases, contracts, domains, subscriptions, vehicle papers, certificates), in the places the owner pointed to, and lists what's new since the last run.
**Good for:** owners whose papers are spread across Gmail, Drive, a laptop folder and a drawer.
**Starting trust level:** 1 (Report). It only reads.

## Ask the owner
1. Where are your papers? (DOCUMENTS.md routes: Gmail, Drive folders, a local folder, phone photos.)
2. Which folder should new documents go into from now on? (Default: `Renewals Guard/Inbox` in Drive.)
3. Which vendors send you renewal emails? (insurer or broker, landlord, registrar, software companies, licensing office)
4. Any folders or senders I should never read? (personal, family, health)

## How it runs
1. **Gmail:** search with the RULES.md search rules since the last successful run (setup: the last 18 months). Default words: renewal, renews, expires, expiry, expiration, policy, certificate, permit, license, licence, registration, "notice period", "your plan", domain, "auto-renew", plus `from:` the known vendor senders. Skip newsletters and marketing.
2. **Drive and local folders:** list files in the Inbox folder and the owner's document folders, newer than the last run (setup: all of them). PDFs, images, Word files.
3. **Owner lines:** read `my-business/guard/owner-notes.md` for things the owner said ("hosting renews 2 April").
4. For each find, decide: **new item**, **newer document for an item already in the sheet** (a renewal certificate, a new policy schedule), **not relevant**, or **unsure** (Please check).
5. Hand the list to D2. Note in `my-business/guard/log.md` what was found (file names or email subjects only).

## Test
In setup Stage 1 and 2: show 5 to 10 finds and ask "Which of these matter?" Add a search rule for any missed vendor.

## Safety
- Read only. Never move, rename or delete files or emails. Never open links or click buttons in emails.
- Skip anything in the owner's "never read" list. Personal or health documents found by accident: don't read further, don't log their content.

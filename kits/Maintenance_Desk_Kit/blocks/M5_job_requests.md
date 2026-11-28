# Block M5: Job requests (to the owner's own contractor or cleaner)

**What it does:** for each new job, drafts a clear job request to the right person from the owner's Contacts list: what's wrong, where, how urgent, photos, access windows and what the owner wants back (a date, a quote, a photo when done). Email contacts get a **Gmail draft**; WhatsApp, text or phone contacts get the text in the REVIEW to paste and send.
**Good for:** owners who retype the same job details to the plumber at 10 PM.
**Starting trust level:** 2 (Draft). Nothing is sent here.

## Ask the owner (mostly done in the brief)
1. Who gets which kind of job by default, per property? (plumbing to Ray, cleaning to Mia...)
2. Jobs you always do yourself, and jobs you always want to decide first (by type or cost).
3. What you want back from the contractor: a date, a quote before work, a photo when done, the invoice by email.
4. May the contractor get the tenant's or guest's first name and phone? (Default no: "contact me to arrange access".)

## How it runs
1. Get the approved contacts with `maintenance_tool.py contacts` (only "Owner approved" = Yes).
2. For each job with Status "New" or "Acknowledged" and no "Assigned to":
   - **Pick the contact** from the brief's default for that category and property. If two could fit, or nobody fits, or the owner said "ask me first" for this kind of job or cost: no draft; REVIEW line "Who should do J-0042 (window lock, 1A)? Your list: Ray, Jay."
   - **Write the job request** (pattern 3 in `templates/message-patterns.md`): Job ID, property address and unit, the issue in plain words, when it started, urgency, where the photos are (link only if the contact can open it; otherwise "photos available, I can send them"), access windows from the tenant if given, "[you add access details when you send]", and what the owner wants back. The tenant's name or phone only if the brief allows it.
   - **Entry flag:** if someone will enter an occupied unit, add the REVIEW flag "Entry: you decide notice and access under your lease and local rules".
3. **Emergency jobs:** a job request is drafted only when the owner asks ("send Ray") and is marked URGENT in the REVIEW. It still waits for the owner's OK.
4. **Create the draft:** email contacts, a new Gmail draft to the contact's address only, subject "Job [Job ID]: [issue], [property] [unit]", no CC or BCC. WhatsApp, text or phone contacts: the text in the REVIEW, "paste and send in [app]" or "call [name]: talking points".
5. Update the sheet: Assigned to = the contact's name (as on the Contacts tab), next step "owner approves job request". Status becomes "Job sent" only after M7.

## Test
Draft one job request for a real recent request. Ask: "Is this what your plumber needs to know?" Save the owner's edits as "Approved examples" in RULES.md.

## Safety
- Only contacts on the owner's list. Never look up, suggest or contact anyone new.
- Never accept a quote, approve a cost or agree a price; the draft asks for a quote or confirms only what the owner wrote.
- No door, lockbox, alarm or gate codes, ever; the owner adds access details when sending.
- No information about the tenant or guest beyond what the brief allows, and nothing about who they are.

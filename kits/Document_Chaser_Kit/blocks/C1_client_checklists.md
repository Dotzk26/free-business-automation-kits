# Block C1: Client checklists

**What it does:** for each client job, builds the list of documents needed from the owner's own checklist for that service, and puts one row per document in the tracker's Items tab.
**Good for:** practices that send the same "please send us..." list every season and then lose track of who sent what.
**Starting trust level:** 1 (Report). It only writes to the owner's own tracker and files.

## Ask the owner
1. Which service is this client job? (individual tax return, monthly books, mortgage application, visa file, new hire...)
2. Which checklist items apply to this client? Go through the owner's checklist questions ("Do you have rental income?", "Is part of the deposit a gift?"). Items that might apply but aren't sure become "If applicable".
3. Anything extra for this client? (a second employer, a joint applicant, an extra bank account)
4. Is there a deadline for this client's documents? (only the owner sets it)

## How it runs
1. Read the owner's checklist for the service in `my-business/checklists/<service>.md`. **Never use the examples in `checklists/` directly for a real client**; they're only a starting point the owner adapts in setup.
2. Add the client with `chaser_tool.py add-client` (name or reference, service, checklist, email, upload route, folder link, deadline).
3. Add the items with `chaser_tool.py add-items`: document name, detail (the period or which account, in words, never numbers), Required or If applicable, Sensitive (portal or folder only) from the checklist. Status starts as Missing.
4. Read the list back to the owner in one short message: "Maria Santos, 2026 tax return: 6 documents, 2 if applicable. Right?"
5. Hand over to C2 (folder) and C6 (first request draft).

## Test
Build the checklist for one real client with the owner. Ask "Is anything missing or wrong?" and fix the service checklist too if the owner wants that change for everyone.

## Safety
- The checklist is the owner's. Claude never decides which documents a client "must" provide under any law, tax rule or lender policy.
- Detail column: words only ("savings account, January 2027"). Never account numbers, ID numbers or amounts.

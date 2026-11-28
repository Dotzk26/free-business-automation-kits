# Block P5: Notice dates and contract terms

**What it does:** works out, for every client, when their notice goes, when their new price starts and when their reminder is drafted, honoring the notice terms the owner gives (default notice, contract notice days per client, grandfather end dates). A late notice or a longer contract term moves that client's start date later on its own, so nobody gets less notice than the owner promised.
**Good for:** never telling a client "from 1 February" when their agreement says 60 days.
**Starting trust level:** 1 (Report). Dates in the owner's own sheet only.

## The rules (formulas, see `templates/price-sheet-columns.md`)
- **New rate starts** = the latest of: the change date; the notice date (the real Notice sent date, or the planned notice date before it's sent) plus the notice days (the client's Contract notice days if given, else the default); the day after Grandfather until.
- **Date note:** "On change date", "Later: notice terms", or "After grandfather end".
- **Reminder due** = New rate starts minus the reminder days (default 7).

## Ask the owner
1. Default notice in days for clients without their own terms? (Default 30.)
2. Which clients have a contract, agreement, membership or prepaid period with its own notice? How many days?
3. Does any contract need notice in a special form (letter, signed form, portal)? Those clients are told the owner's way; Claude drafts the wording.
4. Prepaid periods: does the current period finish at the old price? (If yes: grandfather until the end of that period.)
5. How many days before the new price should the reminder go? (Default 7.)
And always the note from `NOTICE_RULES.md`: "Please check your contracts and local consumer rules. I can't give legal advice."

## How it runs
1. Write the Start tab dates and days, and Contract notice days on each client who has them.
2. Show the owner a short date table: client, group, notice date, new price starts, reminder date, date note. Point out every "Later: notice terms" and "After grandfather end".
3. If the owner's change date is earlier than the default notice allows (planned notice plus default days), say so in plain numbers and ask whether to move the change date or the notice date. The formula would move each client later anyway; the owner may prefer one clear date for everyone.
4. When a notice is actually sent, Notice sent is the real date, so the start date is recalculated from it. If that moves a client's start date later than the date in the draft, **stop**: the draft is redone with the right date before it goes (P9 checks this).
5. Rows the owner hasn't checked against their contracts get "Check first" in Notes and stay out of drafts.

## Test
At setup, show 3 clients' dates, including one with contract days or a grandfather date if there is one, and ask "Is that what your agreement with them says?"

## Safety
- Notice days come only from the owner. Claude never says a notice period is enough or legally fine.
- A notice always states the client's own start date from the sheet, re-checked just before sending.

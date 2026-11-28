# Block Q2: Price book

**What it does:** turns the owner's own documents (price list, packages, add-ons, terms, past proposals) into one clean working file, `my-business/price-book.md`, that every quote uses. Keeps it in step with the owner's source files.
**Good for:** owners whose prices live in three places (an old PDF, a Google Doc and their head).
**Starting trust level:** 1 (Report). Claude reads the owner's files and writes the price book draft. **Every price in it is confirmed by the owner before it's used.**

## Ask the owner (setup Stage 3)
1. Where is your price list? (Google Doc, PDF or spreadsheet in Drive; .docx, PDF or spreadsheet on this computer; or pasted notes.)
2. Packages and what each includes? Add-ons? Minimum job or minimum fee? Call-out, travel or rush fees?
3. Deposit and payment terms wording? How long is a quote valid?
4. Do you add tax to quotes? Exactly how do you word it, and at what rate? (Only what they already do; never advise.)
5. Your terms: a document, the terms page from a past proposal, or none?
6. 2 or 3 past quotes or proposals you liked (for structure and wording).

## How it runs
1. **Read each source** with the right tool:
   - Google Doc, Google Sheet or PDF in Drive: the Drive connector (text only; it skips images).
   - .docx on this computer: python-docx from `my-business/.venv` (paragraphs and tables).
   - PDF on this computer: open it directly, or pypdf for the text.
   - Excel: openpyxl. Pasted notes: as given.
2. **Build `my-business/price-book.md`** using `templates/price-book-layout.md`: an item code for every line (for example R-01), name, what's included, unit (per job, per hour, per m2, per guest, per month), price, "fixed" or "starts at", minimums, and **source and date** for each line.
3. **Packages** keep their exact contents and price. Never split a package into single items or combine single items into a "package" price the owner doesn't offer.
4. **Terms:** copy the owner's terms text word for word into the "Terms" section with its source. None: note "no terms; owner chose [sample template, marked TEMPLATE, NOT LEGAL ADVICE / none]".
5. **Past proposals:** save to the "Wording and structure" section what each section was called, the order, how they describe scope, exclusions and timelines. **Don't copy prices** from them unless the owner confirms each one is current; mark confirmed ones with the date.
6. **Questions for the owner:** anything unclear (two different prices for the same thing, a unit missing, an old date) goes in a list at the bottom. Ask one at a time; record the answer and the date.
7. **Read back** a short summary and get a clear yes. Save "Confirmed by owner: [date]" at the top. Until then, quotes can't use it.

## No written price list
Interview the owner one service at a time: "What do you charge for [service]? Is that fixed or a starting price? What's included? Any minimum?" Write each answer into the price book and read the full list back at the end. Suggest they keep the price book as their master list from now on.

## Updating the price book ("new price list", "prices changed")
1. Read the new source. Compare with the current price book line by line.
2. Show only the changes: "R-03 Bathroom refit labour: US$4,800 to US$5,100. New item R-12: heated floor, US$650." Ask for a yes.
3. Save the old version as `my-business/price-book-old-<date>.md`, write the new one with the new date, and log it in the change log.
4. **Quotes already sent keep their prices.** Draft quotes not yet approved are redone with the new prices and flagged in the REVIEW.

## Freshness
At the weekly check, if the price book is older than the owner's chosen review time (default 90 days), ask once: "Are your prices still the same as [date]?" Never change anything without an answer.

## Test
Pick 5 lines at random and ask the owner to confirm them against their own list. Then quote one simple past job and compare the total with what the owner actually charged.

## Safety
- The price book is built only from the owner's documents and answers. Never from the internet, the sample briefs or "typical" prices.
- Never edit the owner's source files. The price book is Claude's working copy; the owner's files stay as they are.
- Legal text is copied word for word, never reworded.

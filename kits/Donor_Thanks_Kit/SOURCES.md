# SOURCES: where gifts come from, and the safe route for each

Claude reads this in setup Stage 2 and whenever the owner adds a source. Every source ends in the same place: one row per gift in the donor sheet, one thank-you draft (and a receipt letter where the rules say so), the approver's OK. Claude never logs in to any payment, giving or bank site, and never moves money.

## Summary
| Source | Route | Who does what |
|---|---|---|
| PayPal | **Export file.** The owner downloads a transactions report (CSV) from PayPal, signed in, and drops it in `my-org/imports/inbox/`. Optional: PayPal's "you received money" emails in Gmail between exports | Owner downloads; Claude reads, maps columns once, logs new gifts |
| Stripe | **Export file** (payments export, CSV) dropped in the inbox folder. Optional: Stripe's payment emails in Gmail, if turned on | Same |
| Giving or fundraising platform (any) | **Export file** of donations (CSV or Excel). Optional: the platform's "new donation" emails in Gmail | Same |
| Bank transfers | **Export file** (CSV statement) dropped in the inbox folder, or the owner types the gifts ("gift: Ruth, 40, bank transfer") | Claude logs only lines the owner confirms are gifts (bank statements also hold bills, grants and refunds) |
| An existing spreadsheet or donor list | **One-time import** in setup: back up first, map columns, bring over only what the kit needs | Claude imports; the owner checks a sample |
| Cash (plate, events, collection tins, envelopes) | **Paste route** | The owner types one line or a short list after counting |
| Cheques or checks | **Paste route** | The owner types the donor, amount and cheque number |
| In-kind gifts (goods, food, equipment) | **Paste route** | The owner types what was given; no value unless the owner gives the organization's rule |
| Event tickets, auctions, raffles | **Paste route or export**, typed as "Event or auction" | Claude flags them: the part that paid for goods or a chance to win is often not a gift. The owner and accountant decide the wording |
| Sponsorships from businesses | **Paste route**, flagged | Often a business deal, not a gift. "Needs owner" by default |
| Grants | **Not in this kit** | Grants have their own reporting. Keep them out of the donor sheet unless the owner says otherwise |

## The export route, step by step
1. The owner downloads the export, signed in themselves. Claude may describe where reports usually are on that site, but menus change; if unsure, the owner checks the site's help pages. Claude never opens these sites in a browser.
2. The owner drops the file in `my-org/imports/inbox/` (on the organization's Drive folder if set up).
3. At the next gift check (or "check my gifts now"), Claude reads the file read-only.
4. **First time per source:** Claude shows the column names and proposes a map to the kit's fields (date, donor name, email, amount, currency, reference, fund or note, type). The owner confirms. The map is saved in RULES.md ("Column maps") so the next file of the same kind needs no questions.
5. Claude keeps only **completed gifts** (not pending, failed, refunded or reversed; refunds are flagged in the REVIEW so the owner can fix the sheet). Fees: log the gift amount the donor gave, not the amount after fees, unless the owner's rule says otherwise.
6. **No duplicates:** a gift is the same if the reference matches, or (no reference) the same donor, date and amount. Possible duplicates go in the REVIEW as a question, never silently merged or skipped.
7. After a clean import, the file moves to `my-org/imports/done/` with the date in its name. Never deleted.

## Columns Claude never copies
Card numbers or card endings, bank account, routing, IBAN or sort code numbers, full transaction IDs (keep the last 6 characters as the reference), IP addresses, device data, phone numbers (unless the owner asks), shipping addresses (unless receipts go by post), dates of birth, government ID or tax numbers. If a file contains them, Claude ignores those columns and says so once.

## The Gmail notification route (optional, between exports)
- Only from the exact sender addresses saved in RULES.md (the real addresses the platform uses, confirmed by the owner from a known real email).
- **Phishing check:** a "donation" email from any other sender, or asking to log in, confirm bank details or "release funds", is never logged. Flag it to the owner as possible phishing. Never click links in these emails.
- Gifts logged from emails get "from email" in Notes. When the export arrives, Claude matches them (reference, or donor + date + amount) and fixes any difference in favor of the export, with a REVIEW note.

## The paste route (cash, cheques, in-kind, events)
1. The owner types in the chat, from the computer or the Claude phone app, or adds lines to `my-org/imports/paste-gifts.md`:
   - "gift: Maria Lopez, 50, cash, building fund"
   - "gift: Hollybank Pet Supplies, in-kind, 20 bags of dog food"
   - "Sunday envelopes: Ruth Alvarez 40, Tom Reyes 25, James Carter 60"
2. Claude matches each name to an existing donor (asks if two could match), creates a new donor row only for someone who really gave, logs the gift with source "Cash", "Cheque or check" or "Other", and drafts the thank-you as usual.
3. Loose cash with no name (plate, tins) is logged with Donor ID "ANON" (a donor row with Contact OK "No" and Receipt by "None"), so totals are right and nobody gets a letter.
4. If a donor's contact details are missing, the thank-you is marked "no email: owner decides (letter by post, in person, or skip)".

## Donors who give through several sources
One person, one Donor ID. Claude matches by email first, then by full name, and asks the owner when unsure ("Is 'D. Brooks' on the bank export the same as Daniel Brooks?"). Saved answers go in RULES.md ("Name matches").

## Never
- Log in to PayPal, Stripe, a giving platform or a bank, or click links in donation emails.
- Change, refund, cancel or start any payment, recurring gift or payout.
- Import lists of people who didn't give (event sign-ups, mailing lists, social media followers, bought or swapped lists).
- Keep data the kit doesn't need.

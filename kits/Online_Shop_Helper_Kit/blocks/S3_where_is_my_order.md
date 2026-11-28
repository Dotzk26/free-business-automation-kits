# Block S3: Where is my order

**What it does:** for every "where is my order?" question, finds the customer's order in the latest order export (and the shop's own shipping emails), and drafts a calm, factual answer: order date, whether it has shipped, carrier and tracking link, and the seller's stated delivery time for that region.
**Good for:** the most common shop email, answered from real data in seconds instead of looking up each order.
**Starting trust level:** 2 (Draft). The seller sends. Level 3 for email replies only when the seller asks.

## Ask the seller
1. Which order export do you download, and how often? (PLATFORMS.md)
2. Your processing time and delivery times by region (from the brief).
3. What do you tell customers when a parcel seems late? (Your wording, and after how many days you want to handle it yourself.)

## How it runs
1. **Find the order.** Match in this order: order number in the message; the customer's email against the export; their name plus product. Use the newest file in `my-shop/exports/` and `my-shop/orders-from-email.md`. If two orders match, or none: no guess. Draft a short reply asking for the order number (or mark Needs owner if the seller prefers), and flag it.
2. **Check freshness.** Note the export date. If it's older than the limit in RULES.md (default 3 days) and the order isn't shown as shipped, flag "export is [N] days old, check the order before sending" at the top of the item.
3. **Work out the stage, from data only:**
   - **Not shipped, inside processing time:** "Your order is being made / prepared; it's due to ship by [order date + processing time from the brief]."
   - **Not shipped, past processing time:** Needs owner (the seller decides what to say), or the seller's own "running late" wording if the brief has one.
   - **Shipped:** ship date, carrier, tracking number and tracking link from the data, plus "[region] deliveries usually take [time from the brief] after shipping."
   - **Shipped, past the seller's "late" limit:** Needs owner, with a summary (order, ship date, carrier, days since shipping). No promise of a refund or reship.
   - **Marked delivered in the data but the customer says it isn't there:** Needs owner.
4. **Write the draft** in the seller's voice: first name, the stage in one sentence, tracking link if shipped, the expected window from the brief, one helpful line (for example "tracking can take a day to update after drop-off" only if the brief says so), sign-off.
5. **Where it goes:** email: Gmail draft in the customer's thread. Etsy and social: paste text in the REVIEW.
6. **REVIEW item shows:** order number, first name, export date used, stage, and any flag.

## Test
Pick 2 real past "where is my order" emails. Draft both from the export. Check with the seller that the stage and wording are right.

## Safety
- Only data from the export or the shop's own shipping emails. Never state delivered, lost, delayed or customs-held unless the data says so. Never estimate beyond the seller's stated times.
- Only to the person who asked, about their own order, after matching. Never share addresses, phone numbers or another customer's details.
- No refund, reship or compensation promises. Late or lost parcels are Needs owner.
- No scheduled scraping of carrier sites. The tracking link is enough.

# SYSTEM: Unanswered customer messages and review drafts

**What the owner gets:** several times a day, Claude checks the booking or shop inbox (Airbnb, Booking.com, Shopee, Lazada, Facebook Page, website chat) for messages nobody answered, tells the right staff member, and drafts replies. After each completed booking or order, it drafts the owner's review of the guest or a reply to the customer's review.
**Built from:** Block 5 (Watch & alert) + Block 3 (Draft → approve → send) + `bonus/BONUS_review_replies.md`.
**Starting trust level:** 2 (Draft). Staff or the owner send the replies.

## Ask the owner
1. Which inboxes, and who handles each? (staff names and how to reach them: group chat, email)
2. How long is "unanswered"? (for example 30 minutes in the day, 2 hours at night)
3. Common questions and the real answers (check-in, prices, delivery, refunds), in a FAQ file.
4. Review style: short, honest, polite; only real details from the stay or order.

## How it runs
1. Check each inbox at the set times in the owner's logged-in browser, at human pace.
2. Unanswered past the limit: alert the staff member on duty with the guest's question and a suggested reply.
3. After checkout or delivery: draft the review or review reply for approval.
4. Daily: how many messages, average reply time, anything still open.

## Safety
- Never send to guests or customers without approval at Levels 1 to 3. Never write fake or paid reviews; reviews describe only what really happened.
- Never cancel, refund or change prices. Guest data stays private.

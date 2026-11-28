# Block P11: Reminder before the change

**What it does:** drafts **one** short, friendly reminder for each client a few days before their own new price starts (default 7 days before), so the first invoice at the new price is no surprise. Then, on each client's start date, it reminds the **owner** to update that client's price in their own invoicing, booking or subscription system.
**Good for:** no surprised clients on invoice day, and no forgotten price updates on the owner's side.
**Starting trust level:** 2 (Draft) for the client reminder. 1 (Report) for the owner's price update reminder.

## Ask the owner
1. How many days before the new price starts? (Default 7.)
2. A reminder for everyone, or skip some groups? (Default: everyone who was told by email and is still status Told. Grandfathered clients get theirs before their own later date.)
3. Where do you change prices for each client on the day? (Invoicing app, booking app, subscription tool, payment links. Saved as a checklist in the price plan.)

## How it runs
1. **Who:** status **Reminder due** (Reminder due date reached, notice sent, no reminder sent yet). **Never** for Cancelled, Paused, Owner exception, Left out, At risk or Reply needed (the owner deals with those first), or for clients told in person unless the owner asks.
2. **Draft** from `message-templates/06_reminder.md`: 2 to 4 lines, same thread as their notice, with the same new rate and start date as the sheet. No new information, no pressure. Gmail draft to that client only.
3. Add to the REVIEW as "Reminder" items. P9 sends only what the owner approves and sets Reminder sent.
4. **Owner's price updates:** in each day's REVIEW, "Your price updates today" lists clients whose new price starts today or tomorrow, with the place to change it from the checklist. The owner says "done" and Claude notes it in the Log notes. Claude never changes a price anywhere.
5. One reminder only, ever, per client.

## Test
At setup, show what one client's reminder would look like and on which date it would be drafted. Don't send.

## Safety
- One reminder per client. Same numbers as the notice. Re-checked against the sheet just before sending.
- Never a reminder after a cancellation, a pause or an owner exception.

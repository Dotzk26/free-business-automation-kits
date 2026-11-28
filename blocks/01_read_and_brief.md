# Block 1: Read & brief

**What it does:** reads the owner's channels on a schedule, pulls out what matters, ranks it, and delivers a short brief (phone notification, email to self, or calendar event).
**Good for:** mornings that start with 30+ minutes of checking apps; owners who miss messages; teams who need a daily "what's on today".
**Starting trust level:** 1 (Report). It never replies to anyone.

## Ask the owner (only what you don't know yet)
1. Which channels should I read? (email, Messenger/FB Page, IG DMs, WhatsApp Web, Shopee/Lazada chat and orders, Airbnb inbox, calendar, Slack…). Viber and SMS can't be read directly; see HELP.md → "Viber, WhatsApp, SMS and paper".
2. What time do you want it, and how far back should I look? (default: 6:00 AM, last 24 h)
3. What counts as urgent for your business? (unpaid orders, complaints, new bookings, VIP customers, payments due…)
4. Where should the brief go? (phone notification + calendar event at that time is a good default)
5. Anything I should ignore? (newsletters, promos, certain groups)

## How it runs (put this into the task prompt, filled in)
1. Read each source for the window (connector first, then Chrome; open only what's needed).
2. List items as: who/what · why it matters · what the owner should do · deadline.
3. Rank: urgent (today) → important (this week) → FYI. Max 7 lines in the brief; put the rest in `log.md`.
4. Deliver: notification (under 200 characters with the top 3) + full brief in the chosen place.
5. Append a dated entry to `log.md`. Close any tabs opened.

## Test
Run once on the last 24 h. Ask: "Tama ba yung inuna ko? May na-miss ba?" Adjust the urgent rules.

## Variations
- Online seller: orders to ship today, unpaid orders, chats waiting > 2 h, low ratings.
- Service business: today's bookings, cancellations, staff absences, deposits due.
- Coach/freelancer: client messages, deadlines, invoices unpaid.

# Block 8: Customer FAQ & quick replies

**What it does:** gets the same customer questions ("available pa?", "COD?", "how much shipping?", "open today?", "pwede pa-reserve?") answered fast, using the platforms' **own** auto-reply and saved-reply tools first, then Claude for what they don't cover.
**Good for:** online sellers, shops, salons, rentals, any business drowning in repeat questions.
**Starting trust level:** 2 (Draft) for anything Claude writes. Platform auto-replies are set up by the owner.

## Why platform tools first
Customers expect answers in minutes. A scheduled check a few times a day is too slow for chat, and marketplaces limit outside automation. Their built-in tools answer instantly, 24/7, and are allowed:
- **Shopee / Lazada:** chat auto-reply and quick/saved replies (in Seller Center chat settings).
- **Facebook Page / Instagram:** Meta Business Suite → Inbox → Automations (instant reply, FAQs, saved replies, away messages).
- **Airbnb / booking apps:** saved/scheduled messages.
- **Email:** canned replies/templates.
Claude writes the answers; **the owner pastes them into the platform settings and clicks save** (that's an account setting, so the owner does it; Claude can guide click by click).

## Ask the owner
1. Where do customer questions come in? Which questions repeat most? (Ask them to scroll their chats and paste or screenshot 10–20 real questions.)
2. The true answers: stock rules, prices **from their price list**, shipping/COD, hours, location, booking/reservation rules, return policy.
3. What should never be answered by a bot? (complaints, angry customers, custom requests, discounts, medical/skincare advice)
4. Voice: 2–3 replies they've sent that they liked.

## How it works
1. **Answer bank:** create `my-business/automations/<NN>-customer-faq/answer-bank.md` (template below). Short, friendly, in their voice; every fact from the owner.
2. **Set up platform auto-replies:** walk the owner through each platform's settings and paste the matching answers. Test by sending a question from another account if they have one.
3. **Daily "gaps" check (scheduled, Level 1–2):** a few times a day, read the chat inboxes (Chrome, owner's logged-in browser, human pace) and list: unanswered chats older than the owner's limit, questions the answer bank doesn't cover (draft an answer for the owner + suggest adding it to the bank), and anything angry/complaint (alert only, no draft).
4. At Level 3 the owner can approve the drafted replies in one go ("OK all"); Claude sends them. Never Level 4 for complaints, prices not in the list, or health/skin claims.
5. Weekly: suggest new answer-bank entries from the week's questions.

## Answer bank template
| # | Customer asks (examples) | Answer (owner-approved) | Platforms it's set up on | Last checked |
|---|---|---|---|---|
| 1 | "available pa?", "may stock?" | | | |
| 2 | "COD?", "pwede COD?" | | | |
| 3 | "how much shipping?" | | | |

## Test
Run the gaps check once on today's chats. Ask: "Tama ba yung sagot? Ganito ka ba sumagot?"

## Safety
Only facts the owner wrote down. No product-result claims (skin, health, weight), no discounts, no prices outside the price list. Complaints go to the owner.

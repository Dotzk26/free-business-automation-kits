# PLATFORMS: where your shop data comes from, and the safe route for each

Claude reads this in setup Stage 2 and whenever the seller adds a platform or channel. Everything ends in the same place: one item in the REVIEW, one draft, the seller's approval. Claude never logs in to a shop admin or marketplace dashboard by automation.

Menus move around. The export steps below are where the button **usually** is; if it has moved, Claude helps the seller find it with the platform's own help pages. The seller always clicks the download themselves.

## Summary
| Source | Route | Who sends or posts |
|---|---|---|
| Customer emails to the shop (Gmail or Google Workspace) | **Automatic.** Gmail connector finds them at each shop check | Gmail draft: seller taps Send (Level 2) or Claude sends after OK (Level 3) |
| Website contact form, Shopify or WooCommerce contact form | **Automatic** if the form emails a notification to Gmail (most do) | Reply to the customer's email from the form |
| Order notification and shipping emails the platform sends the seller | **Automatic reading** (helps match orders and tracking) | Nothing is sent from these |
| Etsy Messages | **Notification email** in Gmail, then paste route | Seller pastes Claude's draft into Etsy Messages |
| Other marketplace inboxes (Amazon, eBay, others) | Notification email if the platform sends one, otherwise paste route | Seller sends inside the marketplace |
| Instagram, Facebook, WhatsApp, TikTok DMs | **Paste route** | Seller sends in the app |
| Order, product and inventory **exports** (CSV files) | Seller downloads and drops them in `my-shop/exports/` | Nothing is sent; Claude only reads them |
| Pinterest | **Drafts only** (titles, descriptions, alt text) | Seller posts, or uses Pinterest's own scheduler while signed in |

## Gmail: the main inbox
- Customer emails, contact form notifications, order notifications ("New order #1042") and shipping confirmations all help. Claude reads them; it never deletes, archives or forwards anything.
- **Shop email isn't Gmail?** The seller can forward customer and order emails to a Gmail address in their email provider's own settings (HELP.md, "My shop email isn't Gmail"). Claude never changes mail settings.
- **What counts as a customer question:** a person asking about an order, shipping, sizing, returns, exchanges, a product, a custom request, or a digital download. **Not:** platform marketing, payout notices, app newsletters, supplier emails, spam, sales pitches to the seller.
- Search rules live in `my-shop/RULES.md`. Claude refines them with the seller after the first week.

## The exports (the seller downloads; Claude reads)
Drop each file in `my-shop/exports/` with the date in the name, for example `orders-2026-11-24.csv`. If Google Drive for desktop is installed, the seller can point a synced folder there instead, so they can drop files from another computer.

How often (suggested, the seller chooses):
- **Orders export:** every Monday for the weekly report. On busy weeks, also mid-week so "where is my order" answers stay fresh. Claude says how old the export is in every REVIEW.
- **Products and inventory export:** every Monday (for the low-stock heads-up and listing work).
- Template of the columns Claude needs: `templates/exports-checklist.md`.

Where the export usually is:
- **Shopify:** Orders, Export (choose a date range, CSV for Excel or plain CSV). Products, Export (all products, CSV). Inventory levels: Products, Inventory, Export. Shopify sends the file to the seller's email when it's large; the seller saves it to the exports folder.
- **WooCommerce:** Products, Export (the built-in product CSV exporter, includes stock). Orders: Analytics, Orders, Download (a CSV of the date range), or the seller's own order export plugin if they already use one. Claude never installs WordPress plugins.
- **Etsy:** Shop Manager, Settings, Options, Download Data. "Orders" and "Order Items" CSVs for the month, and "Currently for sale listings" CSV. Tracking for Etsy orders is usually in the order CSV columns or Etsy's shipping emails.
- **Squarespace:** Commerce, Orders, Download CSV. Products: Commerce, Inventory, export or download.
- **Wix:** Store Orders, Export. Products: Store Products, the export option in the product list.
- **Big Cartel, Gumroad, Payhip, Ko-fi and others:** most have an orders or sales CSV download in the dashboard. Claude helps find it and maps the columns once.
- **No export at all?** The seller can paste a short list ("order 1042 shipped Nov 12, Royal Mail, tracking AB123") or Claude works from order and shipping emails only, and says so.

Claude maps the platform's column names to its own once, saves the map in RULES.md ("Export column map"), and checks it each week. If the columns change, Claude flags it in the REVIEW instead of guessing.

## Etsy (paste route for messages)
- Etsy emails the seller when a buyer sends a message, usually with the message text. Claude reads that email in Gmail, logs it, and drafts the reply as **paste text** in the REVIEW.
- The seller opens Etsy Messages (app or website), pastes, edits if they like, and sends. Then says "sent 3" so the REVIEW shows it.
- If the notification email doesn't contain the full message, the seller pastes the message to Claude.
- **Never** browser automation on Etsy, on a schedule or otherwise. Never log in to Shop Manager for the seller. Listings: drafts only, see `PLATFORM_RULES.md`.

## Shopify and WooCommerce (email route)
- Contact form messages arrive in Gmail with the customer's email: full email route, Gmail drafts.
- Order emails to the seller ("[Shop] Order #1042 placed by Ana") help match "where is my order" questions to orders.
- If the official Shopify connector or the free Claude for Small Business plugin is set up in the seller's Claude, that's fine and separate. This kit is written and tested to work from Gmail and exports, and never edits the store.

## Instagram, Facebook, WhatsApp, TikTok (paste route)
Meta's Terms say you may not access or collect data from Meta Products by automated means without Meta's permission, even while logged in to your own account; TikTok's terms are similar. So Claude does not read or reply in these inboxes through the browser.
1. The seller copies the message (or a screenshot) and pastes it to Claude: "new question from Instagram: Lea asks if the gold hoops are real gold and how long shipping to Canada takes".
2. Claude drafts the reply from the brief and shows it in the chat and REVIEW (not in Gmail).
3. The seller sends it in the app, then says "sent".

## Pinterest (drafts, and Pinterest's own scheduler)
- Claude drafts pin titles, descriptions, alt text and a suggested board for each product (blocks/S5), saved in `my-shop/pins/`.
- **Default:** the seller creates the pin in Pinterest (app or website), pastes the text, picks the image and the board, and publishes or schedules it with **Pinterest's own scheduler**.
- **Optional, seller in the room:** if the seller is signed in to Pinterest in Chrome and asks Claude in that moment, Claude in Chrome may fill in one approved pin's text in Pinterest's own pin builder at a human pace. The seller checks the image, link and board, and **clicks Publish or Schedule themselves**. Never on a schedule, never more than the pins the seller approved that session, no third-party posting tools.

## Browser use (Claude in Chrome)
Only for Pinterest's own pin builder as above, or to open a public page the seller asks about (for example their own live product page to compare wording). Never shop admins, marketplace dashboards, Etsy, Meta or TikTok. Never on a schedule. Close every tab Claude opened.

## Never
- Log in to, click around in, or change anything in a shop admin or marketplace dashboard.
- Scrape competitors' listings, reviews or customer data.
- Message anyone who didn't contact the shop first (no marketing, no win-back, no bulk sends).
- Use an order's email or name for anything other than answering that customer's own question.

# SOURCES: where the customer list comes from

Claude reads this in setup Stage 1 and whenever the owner brings a new export. Every source ends in the same place: one cleaned working file, `my-business/customers/customers.csv`, with the columns in `templates/customer-columns.md`. **The owner always does the export.** Claude never logs into the owner's shop, booking, till or loyalty system, and never scrapes anything.

## Summary
| Where customers live | How the list gets to Claude | Notes |
|---|---|---|
| Online shop platform (Shopify, WooCommerce, Squarespace, Wix, BigCommerce and similar) | Owner exports customers (and orders, if last order dates aren't in the customer export) as CSV | Many shop exports include a marketing consent column. Use it |
| Booking app (Fresha, Square Appointments, Vagaro, Booksy, Mindbody, Acuity, SimplyBook and similar) | Owner exports the client list (and appointment history if last visit isn't included) | Some apps show last visit in the client list; some need an appointments export |
| Till or POS system (Square, Loyverse, Lightspeed, Toast, Clover and similar) | Owner exports customers or the loyalty list | Cafes often only have emails from loyalty sign-ups or online orders |
| Loyalty or stamp card app | Owner exports members | Check what members agreed to when they joined |
| Newsletter app (Mailchimp, MailerLite, Brevo, Kit and similar) | Owner exports subscribers, **and unsubscribes and bounces** | The unsubscribes go straight to the do-not-email list |
| Google Sheet or Excel kept by hand | Owner shares the file path (Drive for desktop) or saves a copy as CSV or Excel into `my-business/customers/exports/` | Back up before any change. Never overwrite the owner's sheet |
| Paper cards or a notebook | The owner types them into a sheet (or dictates; Claude types into the owner's file) | Only people who gave their email for this purpose |
| Marketplace buyers (Etsy, Amazon, eBay, Shopee, Lazada and similar) | **Not imported for marketing** | See "Marketplace buyers" below |
| Contacts that came from anywhere else (bought lists, scraped lists, business cards from events, a friend's list, social followers) | **Never imported** | See safety_rules.md |

Menus change often. Don't promise an exact click path. Say "most tools have an Export button in the Customers or Clients section; let's check your tool's help page for 'export customers'" and help the owner find it.

## The export, step by step
1. The owner exports the full customer or client list as **CSV** (or Excel), including email, name, last visit or order date, number of visits or orders, and the consent column if there is one.
2. The owner saves it in `my-business/customers/exports/` (or the synced Drive folder named in RULES.md), ideally named like `customers-2026-11-03.csv`.
3. Claude reads it (W1). The original export is **never edited, renamed over or deleted**. Claude writes its own cleaned working file next to it.
4. If last visit or order dates are missing, Claude asks for a second export (orders or appointments) and works out each customer's last date from it.
5. Each month, a fresh export replaces the working file (W1 keeps the old ones). Older exports can be moved to `exports/old/` by Claude if the owner wants; never deleted.

## What Claude keeps (and what it leaves out)
- Kept in the working file: first name, email, first and last visit or order date, number of visits or orders, total spent (optional), what they usually buy in a few words (optional), consent status and where it came from, source, email status, segment.
- **Left out:** full addresses, phone numbers, dates of birth, card details, notes about health, allergies or personal life, staff notes. If the export has these columns, Claude doesn't copy them into the working file.

## Marketplace buyers
Many marketplaces only allow sellers to use a buyer's contact details for that order (delivery, questions, support), not for marketing. For example, Etsy and Amazon have rules like this. So:
- Marketplace buyers are **not** added to the newsletter or win-back lists from order data.
- They can join the owner's list themselves (for example a sign-up link on the owner's own website, where the marketplace's rules allow mentioning it). Then they're normal opted-in subscribers.
- Check the marketplace's own current rules. If unsure, leave them out.

## Phone numbers, Messenger, Instagram and WhatsApp
This kit is email only. Customers with only a phone number or a social handle are counted ("38 customers have no email") but not contacted. Claude never reads or sends Messenger, Instagram or WhatsApp messages by automation (Meta's terms ban automated access), and never sends SMS blasts (text message marketing has its own strict rules in many countries).

## Wi-Fi sign-ups, contests and "enter your email" forms
These count as opt-in only if the form clearly asked for permission to send marketing emails and the person said yes. If the owner can't say what the form said, treat those contacts as Excluded until they opt in another way.

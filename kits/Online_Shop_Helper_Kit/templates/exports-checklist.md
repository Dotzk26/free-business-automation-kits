# Exports checklist: which files, which columns

The seller downloads these from their shop platform and saves them in `my-shop/exports/` with the date in the name (for example `orders-2026-11-24.csv`). Claude reads only the columns below and maps the platform's own column names once (RULES.md, "Export column map"). Where to find each export: PLATFORMS.md.

## 1. Orders export (weekly, plus mid-week on busy weeks)
Date range: the last 30 days (enough for "where is my order" and two weeks of report comparison).

| Claude needs | Used for | Usual names (examples) |
|---|---|---|
| Order number | matching, reports | Name, Order ID, Order Number |
| Order date | processing time, reports | Created at, Sale Date, Date |
| Customer first name | greeting only | Billing Name, Buyer, Full Name (first name kept) |
| Customer email | matching the question to the order | Email, Buyer Email |
| Item name and variant | top products, matching | Lineitem name, Item Name, Variations |
| Quantity | top products | Lineitem quantity, Quantity |
| Order or line total | sales total | Total, Order Total, Item Total |
| Refund amount (if present) | refunds | Refunded Amount, Refund |
| Ship date | where is my order | Fulfilled at, Date Shipped |
| Carrier | where is my order | Shipping Method, Carrier |
| Tracking number | where is my order | Tracking Number, Tracking |
| Fulfillment status | where is my order | Fulfillment Status, Status |

**Ignored on purpose:** street address, phone number, gift messages and private notes. If the platform lets the seller pick columns, they can leave those out.

## 2. Products export (weekly)
| Claude needs | Used for |
|---|---|
| Product title | reports, listing work |
| Variant or option (size, color) | low-stock heads-up |
| SKU (if used) | matching |
| Price | reference only (never changed) |
| Stock quantity (if in this file) | low-stock heads-up |
| Description (if in this file) | improving an existing listing when asked |

## 3. Inventory export (weekly, if separate from products)
| Claude needs | Used for |
|---|---|
| Product and variant, or SKU | matching |
| Quantity available | low-stock heads-up |

## Checks Claude runs on each new file
- Is it newer than the last one? (date in the name or inside the file)
- Are the mapped columns still there? If not, flag in the REVIEW: "Your [platform] export columns changed; let's re-map them."
- Row count looks normal? (A file with 0 rows is flagged, not used.)

## Never
- Edit, move or delete an export file. If the seller wants old files tidied, they move them to `my-shop/exports/archive/` themselves.
- Copy addresses or phone numbers into any other file.

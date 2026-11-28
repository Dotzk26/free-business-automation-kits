# SOURCES: where the numbers come from, and the safe route for each

Claude reads this in setup Stage 2 and whenever the owner adds a source. Every source ends in the same place: one number in that week's row of the KPI sheet, or a blank with a reason. Claude reads; Claude never logs in to money apps for the owner.

## Summary
| Source | What Claude takes | Route | Who does what each week |
|---|---|---|---|
| Sales (POS or till app, online shop, marketplace, booking app with payments, invoices) | Sales total, number of orders or sales, refunds | **A. Drop folder** (default): the owner downloads last week's export (CSV or Excel) into `Inbox/`. **B. Email report:** many apps can email a daily, weekly or monthly summary or export to Gmail (if available in the app). **C. Read-only connector** (if available in this session) | A: owner, about 2 minutes on Monday. B and C: nothing |
| Shop or booking dashboard | Orders, bookings, visits, conversion, new customers (if available in the export) | Same as sales: drop folder, email report or read-only connector | Same |
| Ad spend (Meta, Google, TikTok, marketplace ads and others) | Spend for the week; results only if the owner wants them | **Drop folder**: the owner exports the spend report for last week. Or the platform's own scheduled email report (if available) | Owner exports, or nothing if emailed |
| Inquiries | Count of new inquiries | **Gmail connector**, read-only, with the search rule from RULES.md | Nothing |
| Bookings | Count of bookings (and cancellations if the owner wants) | **Google Calendar connector**, read-only, with the calendar and rule from RULES.md | Nothing |
| Staff hours | Total hours for the week | **The owner's own sheet** (read-only) or a timesheet or POS export in `Inbox/` | Staff or owner keep the sheet as now |
| Anything else (reviews, website visits, covers, classes, deliveries) | One custom number | An export, an email report, or the owner types it ("reviews 4") | Depends |

## Why the drop folder is the default
- It works with **every** app that can export a report, in any country, without paid business software.
- Claude never needs the owner's login, and never runs browser automation on a schedule inside money apps, shops or ads accounts. Many platforms' terms limit automated access, and a 2-minute export is safer than a shortcut that could lock an account.
- The owner sees exactly which file the numbers came from. Every week's files are kept in `Done/<Monday date>/`.

**Claude in Chrome:** only if the owner asks, while signed in and watching, Claude can show them where the export button is in an app. Claude doesn't click Export for them on a schedule and never types logins.

## How to read an export (N2)
1. **Find the date column** and keep only rows inside the week (Monday 00:00 to Sunday 23:59, owner's time zone). If the export covers more days, use only the week. If it covers fewer days than the week, mark the number "partial week" in "Sources and gaps".
2. **Find the amount column.** Agree in setup which column is the sales figure (gross, net, after fees) and write it in RULES.md. Never switch columns on your own.
3. **Refunds, voids, tips, fees, tax, delivery commission:** handle exactly as the numbers brief says. If the export has a type or status column, use it. If unsure, leave the number out and flag it.
4. **Currency:** if the export has more than one currency, don't convert. Report each currency separately in the notes and leave the main cell blank with "mixed currencies" (unless the owner gave a rule).
5. **Duplicates:** the same order ID twice, or two exports covering the same days: count once and say so.
6. **Totals rows:** many exports end with a "Total" row. Don't add it to itself.
7. **Check:** if the app shows its own total for the week (a summary line or the email report), compare. If they differ, use neither and flag "totals don't match: [a] vs [b]".

## Common app exports (examples only; menus change, so the owner shows where theirs is)
- POS and till apps (for example Square, Shopify POS, Loyverse, SumUp, Zettle, Toast, Lightspeed): a sales summary or transactions export by date range, usually CSV.
- Online shops and marketplaces (for example Shopify, WooCommerce, Etsy, Amazon, eBay): an orders export or a payments or sales report by date range.
- Booking apps (for example Fresha, Booksy, Square Appointments, Mindbody, Calendly): an appointments or sales report by date range.
- Ads (for example Meta Ads Manager, Google Ads): a report with a "Spend" or "Cost" column for the chosen dates. Some can be scheduled to email (if available on their account).
- Payment apps (for example PayPal, Stripe): an activity or balance report by date range. Read the export only; Claude never logs in.

If the owner's app isn't listed, ask them to download any report for last week and Claude reads it with them.

## Gmail details (inquiries)
- **What counts:** a new person asking about price, availability, a quote, a booking or a service, or a form notification. Not: receipts, newsletters, suppliers, spam, job seekers, existing clients' routine messages (unless the owner says to include them).
- **Search rule** lives in RULES.md (for example: in the inbox, received last week, not from the owner, from the form sender OR subject has quote, price, booking, available). Claude refines it with the owner after the first 2 weeks.
- **Count only.** Claude doesn't reply, label, archive or move emails in this kit. If the owner wants replies drafted, that's a different job (Claude says so honestly).
- Messenger, Instagram, WhatsApp and calls are not read automatically (Meta's terms ban automated access). If the owner wants those counted, they type the count on Monday ("DM inquiries 6") and the report says "typed by owner".

## Calendar details (bookings)
- **Which calendar** and **what counts** are in RULES.md (all events in the "Bookings" calendar, or events with a word in the title, or events with a guest).
- Count events that **started** in the week. Cancelled or declined events are not counted (count them separately only if the owner wants a "Cancellations" custom number).
- All-day events: counted only if the owner says they are bookings.
- Count only. Claude never creates, moves or deletes events in this kit.

## Staff hours details
- Read the owner's own sheet (read-only) or a timesheet export. Total hours for the week only.
- No names next to hours in the report unless the owner asks. No pay rates, wages or overtime money in the KPI sheet unless the owner asks, and never as advice.
- Missing days in the sheet: total what's there and note "hours sheet has gaps: [days]".

## When a source is missing on Monday
- The cell stays **blank**, never 0, never last week's number, never an estimate.
- "Sources and gaps" says why ("sales export not in Inbox", "ads email didn't arrive", "Gmail not connected").
- The report lists it on the data line: "Not available this week: ad spend."
- The phone notification says what's missing, so the owner can drop the file and say "do last week again".

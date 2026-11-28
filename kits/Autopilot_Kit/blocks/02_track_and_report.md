# Block 2: Track & report

**What it does:** keeps a tracker up to date from the owner's sources (sales, expenses, inventory, staff time, bookings) and sends a short report on a schedule, flagging anything unusual.
**Good for:** owners who only find out at month-end if they made money; inventory that runs out; staff hours computed by hand.
**Starting trust level:** 1 (Report). It updates only the owner's own tracker.

## Ask the owner
1. What do you want to track? (money in/out, stock, staff time, bookings, orders…)
2. Where do the numbers come from? (GCash/bank exports, Shopee/Lazada reports, receipts photos, a sheet staff fill in, booking app…)
3. Do you already have a sheet? If yes, where? (use theirs, don't replace it). If no: Google Sheets (if Drive is connected) or an Excel file in `my-business/`.
4. How often should I update it, and when do you want the report? (e.g. every night 9 PM, weekly Monday 8 AM)
5. What's "unusual" for you? (expense over a set amount in their currency, stock under N, overtime, sales drop vs last week)
6. Currency and categories (offer a starter list; let them edit).

## How it runs
1. Collect new data since the last run (`log.md` has the last date). Never re-add rows already there (match by date + amount + reference).
2. Update the tracker. Keep formulas; don't overwrite the owner's edits.
3. Compute: today/this week vs last; totals by category; anything over their thresholds.
4. Report: 3–5 lines (totals, net, the 1–2 things to look at). Notification + full report in `log.md`.
5. If something can't be read (login page, missing export), say exactly what's missing.

## Test
Run on last week's data. Compare one total with the owner's own number. Fix categories.

## Safety
Reading money data only. Never pay, transfer or change anything in banks/e-wallets. Payroll/tax numbers: add "check with your accountant".

## Variations
- Staff time: staff send "in/out/lunch" in a group chat or form → tracker → weekly hours + simple payslip draft for the owner to approve.
- Inventory: orders reduce stock; alert under the reorder level.

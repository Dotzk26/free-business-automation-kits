# BONUS: Yearly price review

**What the owner gets:** a calm, once-a-year price check instead of a rushed one every few years. Through the year, the owner drops cost changes into one note ("supplies up 6% from March", "new software 40 a month") whenever they notice them. About 8 weeks before the review date the owner picks, Claude prepares a **review pack** from their own numbers: each item's current price, the cost notes since last year, the margin then and now, and how last year's change went (from the wrap-up). The owner decides whether to change prices this year, and if yes, the kit runs again from Stage 4.
**How it works:** a cost notes file the owner adds to anytime, and one scheduled task that runs once a year to build the review pack and tell the owner. If a calendar is connected and the owner says OK, one calendar event marks the review date.
**Starting trust level:** 1 (Report). It writes files and one notification. No client emails. A calendar event only after the owner's OK for that exact event.

## When to offer it
- At the change day wrap-up, or when the owner says "I always leave this too late" or "I want to do this every year".
- Skip it if the owner already has an accountant or adviser who reviews pricing with them each year (offer just the cost notes file).

## The rules that matter
- The review pack shows numbers; it never recommends a price or a %. Same rule as P3.
- Cost notes come only from the owner (or receipts and bills the owner points to). Claude never looks up competitors' prices or "market rates".
- No client is contacted by this bonus. If the owner decides to change prices, the normal kit flow runs, with approval for every email.

## Set it up
Create `my-business/automations/yearly-review/` with `RULES.md` (review date, where cost notes live, what goes in the pack, change log), `cost-notes.md` (dated lines the owner adds), `log.md`, and `TASK.md` (written like `templates/change-day-wrapup-task.md`, run once a year 8 weeks before the review date). Test, then schedule with the owner's approval, as in SETUP Stage 8.

## Ask the owner
1. When should your yearly review be? (Many owners pick the same month as this change; the owner decides.)
2. How early should I prepare the pack? (Default 8 weeks before, so notices can still go out with full notice.)
3. Where do your cost changes show up? (Supplier emails, bills, wages, software subscriptions. Claude reads only what the owner points to, and only the amounts and dates.)
4. Shall I put the review date in your calendar? (Only if connected; one event.)

## How it runs
1. Anytime: the owner says "cost note: products up 8% from April" and Claude adds a dated line to `cost-notes.md`.
2. Once a year, 8 weeks before the review date: build `my-business/automations/yearly-review/pack-[YYYY].md`: items and current prices (from the sheet), cost notes since last year, margin last year and now (if costs are known), last year's wrap-up in 5 lines (told, stayed, changed plan, cancelled, owner exceptions), and dates: "Notices by [date] give 30 days before [review date + 1 month]."
3. Notify the owner: "Your yearly price review pack is ready. Want to look at it this week?"
4. If the owner decides to change prices: start SETUP from Stage 4 with a fresh copy of the sheet (keep last year's file renamed with the year).

## Test
Make a pack now from this year's data, with a review date one year after the change date. Ask: "Would this help you decide next year?"

## Safety
- Numbers only, no price advice. No client contact. No logins.

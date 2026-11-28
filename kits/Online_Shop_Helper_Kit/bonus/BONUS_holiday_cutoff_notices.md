# BONUS: Holiday and busy-season cut-off notices

**What the seller gets:** before each busy season the seller picks (Christmas, Mother's Day, Valentine's Day, Lunar New Year, Black Friday, a summer break or a sick week), Claude drafts the notices that tell customers the **last order dates** and any **shop closures**, from the seller's own dates and carrier times: a shop announcement or banner line, a short line for listing descriptions, an auto-reply text the seller can set up themselves, and a reply snippet that S2 uses for "will it arrive by...?" questions during that season.
**How it works:** the seller gives the dates; Claude works out nothing the seller didn't give, writes the drafts, and adds the season's wording to the shop brief (with start and end dates) so reply drafts quote it exactly.
**Starting trust level:** 2 (Draft), and it never goes higher. Claude never posts announcements, edits listings, or sets auto-replies. The seller does.

## When to offer it
- After the first full week, or when the seller mentions holidays, "last order date", "Christmas orders", time off, or customers asking "will it arrive in time?". Good to offer in October and early November.

## Set it up
Create `my-shop/automations/cutoff-notices/` with `RULES.md` (seasons the seller cares about, where notices go, voice, change log) and `log.md`. Optionally a `TASK.md` (like `templates/shop-run-task.md`) that runs once a month and **only reminds the seller** 6 weeks before each season they listed: "Christmas is in 6 weeks. Want me to draft your cut-off notices? Tell me your last order dates." Schedule only with the seller's approval (SETUP Stage 6).

## Ask the seller (each season)
1. Which season or break, and your **last order dates** per region? (The seller sets them from their own processing time and their carrier's published holiday dates. Claude can show the seller where carriers usually publish them, but the dates come from the seller.)
2. Any shop closure dates? Any change to processing time during the season?
3. Where will you post the notices? (Shop banner or announcement, Etsy shop announcement, listing descriptions, social, email auto-reply.)

## How it runs
1. Write the drafts, in the seller's voice and the listing language:
   - **Banner or announcement** (1 to 2 lines): "Order by [date] for [region] delivery before [holiday] (estimate). Orders after that ship from [date]."
   - **Listing line** (1 line the seller can add to descriptions).
   - **Auto-reply text** for a closure, which the seller sets up themselves in Gmail or their platform.
   - **Reply snippet** for S2: the exact wording to use for "will it arrive by...?" during the season.
2. Add a "Season notice" section to `my-shop/shop-brief.md` with the dates, the snippet and an end date, so S2 uses it only during the season. Show the change to the seller first.
3. Save the drafts to `my-shop/automations/cutoff-notices/<season>-<year>.md`.
4. After the end date, Claude removes the season wording from active use in the brief (moves it to a "Past seasons" section, never deletes) and tells the seller.

## Test
Draft notices for the next season on the seller's calendar with their real dates. Ask "Would you post this?"

## Safety
- Dates only from the seller. Always "estimate" wording; never "guaranteed delivery" unless the seller's own policy uses that exact word.
- No fake urgency ("only 3 left!") or invented sale dates. No marketing emails to past customers; this bonus writes notices for the seller's own shop pages and replies only.
- Draft only. The seller posts and sets any auto-reply themselves.

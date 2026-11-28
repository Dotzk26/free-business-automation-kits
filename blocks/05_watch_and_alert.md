# Block 5: Watch & alert

**What it does:** checks something on a schedule and pings the owner (or tells staff) only when action is needed.
**Good for:** unanswered customer messages, new bad reviews, low stock, missed bookings, website down, competitor price changes, platform announcements.
**Starting trust level:** 1 (Report).

## Ask the owner
1. What should I watch? Be specific (e.g. "Shopee chats unanswered more than 2 hours", "any review under 4 stars", "stock under 10").
2. How often should I check? (every 2 hours during business hours, twice a day…)
3. Who should be told, and how? (owner notification; for staff: a draft message the owner forwards, or at Level 3+ a message in the team chat **only if the owner's never-do list allows Claude to message staff**)
4. When should I stay quiet? (night hours, weekends)

## How it runs
1. Check the source (connector, Chrome page, or file).
2. Compare with the rule and with the last run (`log.md`), so the same item isn't alerted twice.
3. Only if something matches: send one short alert ("2 Shopee chats waiting >2h: Ana (order 1234), Mark"). Otherwise stay silent and just log "checked, nothing".
4. Close tabs opened.

## Test
Run once now. Then ask: "Masyado bang madalas? Kulang?" Adjust the rule.

## Note
Watching every hour uses more Claude usage and needs the computer on. Start with 2–3 checks a day.

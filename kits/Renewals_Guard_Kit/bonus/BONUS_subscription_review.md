# BONUS: Subscription cost review

**What the owner gets:** once a quarter, one clear list of every auto-renewing subscription and contract in the sheet (software, apps, domains, hosting, service contracts): what it costs per year, when it next renews, the last date to cancel, and one question per item: "keep, cancel or shop around?" The owner decides; Claude records the decision and reminds them before the cancel-by date.
**How it works:** reads the deadlines sheet (Cost per year, Auto-renews, Act by) and the owner's receipts in Gmail to fill missing costs. Read-only on money.
**Starting trust level:** 1 (Report) for the review. Level 2 only for a cancellation **email** draft if the owner asks and the vendor cancels by email. Never sends, never cancels.

## When to offer it
- After the first monthly summary, or when the owner says "I pay for too many tools", "what am I paying for?", or asks about a charge they don't recognise.

## Set it up
Create `my-business/automations/subscription-review/` with `RULES.md` (same layout as `templates/guard-RULES.md`, keeping only what applies: which types count as subscriptions, review months, look-ahead, report channel, change log), `log.md`, and `TASK.md` (written like `templates/monthly-summary-task.md`, run on the first working day of each quarter). Test, then schedule with the owner's approval, as in SETUP Stage 6.

## Ask the owner
1. Which counts as a subscription for you? (default: Software, Domain, and any Contract with Auto-renews = Yes)
2. Which months? (default January, April, July, October)
3. Should I look in Gmail for recurring receipts that aren't in the sheet yet? (default yes: they go to Please check as "is this yours?")

## How it runs
1. `deadlines_tool.py status` and pick the auto-renewing rows. Gmail: search recurring receipts from the last 90 days ("receipt", "your subscription", "invoice", "renews") for vendors not in the sheet; add them to Please check, never straight to the sheet.
2. Write `my-business/automations/subscription-review/<YYYY-MM>.md`:
   - a table: item, vendor, cost per term, billing cycle, cost per year, next renewal, cancel-by (act-by), owner's plan;
   - totals: all subscriptions per year; monthly ones per year (from the sheet's Summary rules);
   - "found in Gmail, not in the sheet" (Please check);
   - one line per item: "Keep, cancel or shop around?"
3. The owner answers in their own words. Claude records the plan in "Owner's plan" with `deadlines_tool.py update` and `--owner-words` (their exact words), and makes sure there's a reminder 7 days before each cancel-by date for "Don't renew" items (D5, owner approves).
4. For "cancel" items: say how that vendor cancels if the documents show it (dashboard, email, phone). **Dashboard or phone:** the owner does it; Claude drafts nothing. **Email:** a draft from `templates/drafts/2_non_renewal_or_cancellation_notice.md` only if the owner asks.

## Test
Run it once on the current sheet. Ask "Is anything missing? Anything here you don't recognise?"

## Safety
- No advice on which tool to keep or which cheaper tool to buy. No affiliate or product suggestions.
- Never log in to a dashboard, change a plan, remove a card or cancel. Never click unsubscribe or cancel links in emails.
- Usage notes only from the owner ("used it twice this quarter"); Claude doesn't track the owner's usage.

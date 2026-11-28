# BONUS: FAQ page builder (from your real customer questions)

**What the seller gets:** once a month, Claude looks at the customer questions logged by the shop check, finds the ones asked again and again, and drafts a clear FAQ section the seller can paste into their shop's FAQ page, Etsy shop "FAQs" section or product descriptions. Fewer repeat questions next month.
**How it works:** reads `my-shop/log.md` and the REVIEW files (question types and one-line summaries, never full messages), groups the repeats, and writes answers **only from the shop brief**. Saved as a draft file.
**Starting trust level:** 2 (Draft), and it never goes higher. Claude never edits the live shop. The seller pastes the FAQ in themselves.

## When to offer it
- After the first full week (better after 3 or 4 weeks of data), or when the seller says "I get the same questions all the time" or the weekly report shows one question 3 or more times.

## Set it up
Create `my-shop/automations/faq-builder/` with `RULES.md` (where the FAQ will go, how many questions, voice, never-say list, change log), `log.md`, and `TASK.md` (written like `templates/shop-run-task.md`, run once a month at a time the computer is on). Test, then schedule with the seller's approval, as in SETUP Stage 6. The seller can also just say "build my FAQ" anytime.

## Ask the seller
1. Where will the FAQ go? (Shop FAQ page, Etsy shop FAQs section, product descriptions, a printed card in parcels.) Note any length limits the seller sees on their platform.
2. How many questions? (default: the top 8)
3. Any question you'd rather not answer publicly? (for example wholesale, custom pricing)

## How it runs
1. Count question types and repeats in the last 30 days (or since the last FAQ draft).
2. Pick the top repeats that the brief can answer. For a repeat the brief can't answer, list it under "You need to decide an answer" instead of guessing.
3. Write each Q and A in the seller's voice: the question as customers ask it, a 1 to 3 sentence answer from the brief, a pointer to the policy page where useful.
4. Add a short "Changes since last time" note if an earlier FAQ draft exists.
5. Save to `my-shop/automations/faq-builder/FAQ-draft-<date>.md` and tell the seller in one line: "Your FAQ draft is ready: 8 questions, 1 needs your answer."
6. When the seller has pasted it in, they say "FAQ posted"; Claude notes the date in `log.md`.

## Test
Build one FAQ draft from the setup week's questions (or the brief's FAQ if there isn't enough data yet). Ask "Would you post this?" Save their edits in RULES.md.

## Safety
- Answers only from the shop brief. No new promises, no delivery guarantees, no refund promises, no health claims.
- No customer names, order numbers or quotes from customer messages in the FAQ.
- Draft only. The seller decides what goes live and pastes it in.

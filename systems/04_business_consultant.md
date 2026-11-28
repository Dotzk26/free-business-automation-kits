# MAIN SYSTEM: Business consultant

**What the owner gets:** Claude becomes a business consultant who knows their business: the numbers, the costs, what's working and what isn't. Ask "how do I fix this month?", "should I raise prices?" or "what can I sell fast?" and get advice based on their real figures, not generic tips.
**Built from:** Block 1 (Read & brief). It's a knowledge file (a Claude skill) that Claude reads whenever the owner talks about the business, plus a monthly refresh.
**Starting trust level:** 1 (Report). It only reads and advises. The owner decides everything.

## When to offer it
- The owner asks Claude for business advice, ideas, pricing, offers or "what should I do".
- After the finance log book (`systems/01_finance_logbook.md`) is running, because the consultant gets its numbers from it.

## Ask the owner
1. What the business is, in 2-3 sentences, and what it sells.
2. The monthly numbers: money in, fixed costs, variable costs, profit or loss (from the log book if it's set up).
3. What it owns or can sell from: products, rooms or units, services, skills, audience, equipment, idle capacity.
4. Current plans and goals (launches, ads, hiring, fundraising).
5. What's already been tried, and what happened.

## How Claude builds it
1. Create a skill folder `my-business/skills/business-consultant/` with:
   - `SKILL.md`: a one-paragraph summary of the situation, what the business can sell from, and the **rules for giving advice** (below). Its description says to use it whenever the owner talks about money, pricing, offers, ads, partners or asks for ideas.
   - `reference/business-summary.md` with these sections: what the business is; products or units and their deals; company costs; monthly results; latest month by product or unit; break-even; what's inactive or idle; current plans and their break-even; marketing and ad results; data caveats; open questions for next time.
2. Install it as a personal skill so every Claude chat can use it (Claude shows the owner how; for the Claude website, it can also be zipped and uploaded under Skills).
3. **Rules for giving advice** (written into SKILL.md):
   - Ground every idea in the real numbers. Say how many sales would close this month's gap.
   - Prefer fast, low-cash ideas that use what the business already has.
   - Answer plainly, in the owner's language. No jargon.
   - The numbers are a snapshot: say which month they're from and ask for newer figures if they're old.
   - Never name customers, partners or staff in anything meant to be shared.
   - Money, legal and tax decisions: give options and say "check with your accountant or lawyer".

## How it runs
- Anytime: the owner asks a business question in any Claude chat; Claude reads the skill first and answers from it.
- Monthly (1st of the month): update `business-summary.md` from the finance log book, note what changed, and send the owner 3 lines: the month's result, the biggest change, and one suggested focus.

## Safety
- Advice only. Claude never acts on money, prices or contracts from this system.
- The skill holds private business data. Keep it in the owner's own files; never put it in public repos, posts or shared chats.

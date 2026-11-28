# BONUS: Review replies

**What the owner gets:** every new Google or Facebook review gets a reply drafted in the same voice as their posts (from the brand brief), waiting for their OK. No more reviews left unanswered for weeks.
**How it works:** a daily check finds new reviews, then drafts replies for approval, the same "draft, approve, then act" flow as the content REVIEW.
**Starting trust level:** 2 (Draft). The owner approves every reply. Level 3 (post the approved ones) only when they say the drafts are consistently right. Never Level 4 for negative reviews.

## When to offer it
- After the first full content week, or anytime the owner mentions reviews, ratings, Google Maps, "bad review", "walang time sumagot sa reviews".
- Best for: restaurants, salons, clinics, resorts, rentals, gyms, shops with a Google Business Profile or Facebook Page reviews.

## Set it up
Create `my-business/automations/review-replies/` with `RULES.md` (same layout as `templates/content-RULES.md`, keeping only what applies: exact review pages, schedule, trust level, voice notes, never-say list, change log), `log.md`, and `TASK.md` (written like `templates/daily-run-task.md`: read RULES, log and safety_rules.md first; the steps below; close tabs at the end). Test, then schedule with the owner's approval, as in SETUP Stage 6.

## Ask the owner
1. Where are your reviews? (Google Business Profile, Facebook Page, delivery apps, Airbnb/Booking, other.) Are you already signed in to those in Chrome? (Claude never signs in or types passwords.)
2. Show me 2 or 3 replies you wrote before that you liked. (Or use the brand brief voice.) Signed with a name or the business name?
3. How often should I check? (default once a day, e.g. 6 PM)
4. What must never be said? (discounts, refunds, admitting fault on legal or health matters, staff names)
5. For a complaint, what do you want offered? (e.g. "message us at [number] so we can fix it"; never promise money or freebies without the owner)

## How it runs
1. Open each review page in Chrome (tabs Claude opens), list reviews with no owner reply yet. Skip anything already in `log.md`.
2. Sort: 4 to 5 stars (thank + one specific detail they mentioned), 3 stars (thank + what we'll improve), 1 to 2 stars (calm, no arguing, invite to a private chat, flagged URGENT).
3. Draft each reply: short, personal (mention what they said), in the brand voice, the owner's name or business name at the end if that's their style.
4. Send the owner one notification: "4 review replies ready (1 urgent)" with the drafts in `my-business/automations/review-replies/drafts/DATE.md`. It can share the same morning moment as the content REVIEW.
5. Post only the replies the owner approves ("OK all", "OK 1, 3", or their edits). Log each one (date, platform, reviewer first name, stars, posted yes/no).
6. Close the tabs it opened.

## Test
Draft replies for the last 3 reviews, don't post. Ask: "Ganito ka ba sumagot? Ano babaguhin?" (in their language). Save the voice notes in RULES.md.

## Safety
- Never post a reply the owner hasn't approved. Never reply to a review that mentions health, injury, food poisoning, legal threats or a refund demand: flag it to the owner only.
- Never invent facts ("we've retrained the staff") or offer money, discounts or freebies.
- Never copy reviewer personal details anywhere outside the platform. Never write fake reviews or ask customers for 5 stars in exchange for anything.

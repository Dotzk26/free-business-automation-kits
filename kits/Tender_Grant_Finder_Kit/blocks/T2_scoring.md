# Block T2: Scoring

**What it does:** scores each new opportunity from T1 against the owner's own rules in `my-business/scoring-rules.md`: sector, size, location, deadline and eligibility, plus knockout rules. Gives a score out of 100 and a one-line "why".
**Good for:** cutting a pile of alerts down to the few worth opening.
**Starting trust level:** 1 (Report). It only writes scores to the owner's sheet and files.

## Ask the owner
(Done in setup Stage 3; ask again only to change.)
1. How important is each of the 5 criteria to you? (weights, default 30 / 20 / 15 / 15 / 20)
2. What instantly rules an opportunity out? (knockouts)
3. Where do you draw the line? (default: 70+ Shortlist, 50 to 69 Maybe, under 50 Skip; top 3 per day)

## How it runs
1. **Knockouts first.** Check every knockout rule in scoring-rules.md against what the alert says. If one clearly applies, the result is **No-go (knockout)** with the rule named, and no score is needed. If the alert doesn't say enough to tell, don't knock it out; mark "check: [rule]".
2. **Score each criterion 0 to 5** using the score guide in scoring-rules.md:
   - **Sector:** how closely the work matches the owner's sectors and keywords (and codes, if listed).
   - **Size:** value or grant amount against the owner's minimum, sweet spot and maximum.
   - **Location:** delivery place against where the owner works (remote work counts if allowed).
   - **Deadline:** working days left against the owner's minimum prep days and busy periods.
   - **Eligibility:** legal form, set-asides, required certificates, insurance and registrations against what the profile says the owner holds.
3. **Unknowns:** if the alert doesn't give a value, location or deadline, score that criterion **2 (unknown)** and add "open the notice to check [item]" to the why. Never fill unknowns with guesses.
4. **Total:** weighted score out of 100 = sum of (criterion score x weight) / (5 x sum of weights) x 100, rounded. The opportunity sheet does the same sum with a formula.
5. **Band:** Shortlist / Maybe / Skip from the thresholds. Then sort the day's Shortlist and Maybe by score and deadline (nearer deadline first when scores tie).
6. **Why:** one plain line per opportunity, saying the top reason and the main doubt. Example: "Strong sector match (office cleaning, 3 sites), value in your range; doubt: asks for ISO 14001, not in your profile."
7. **Capacity check:** if the owner already has as many Go bids open as their monthly capacity in the profile, add one line to the shortlist: "You already have [N] bids in progress."
8. Hand the scored list to T3 and T4.

## Test
Score the Stage 6 test alerts, then ask the owner to rank the same alerts themselves. Where they differ, ask why and adjust weights, keywords, the score guide or knockouts. Re-score until the top picks match. Log each change in scoring-rules.md.

## Safety
- A score is a fit check for the owner's time, not a prediction of winning. Never write "you will win" or "high chance".
- Scores use only the alert text, the documents the owner saved and the owner's profile. No outside research on buyers or competitors.
- Eligibility is the owner's call. When unsure, flag; never knock out on a guess and never mark eligible on a guess.

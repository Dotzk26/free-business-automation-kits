# Scoring rules for [business or organization name]

Claude scores every opportunity with these rules (block T2). The same weights live on the **Weights** tab of the opportunity sheet. Change them anytime: say "change my scoring". A score is a fit check for your time, not a prediction of winning.

## 1. Knockouts (any one = No-go, no score)
If the alert clearly shows one of these, Claude marks it **No-go (knockout)** and names the rule. If the alert doesn't say enough to tell, Claude marks "check" instead of knocking it out.
- [ ] Requires a certificate or accreditation we don't hold: [list the ones you don't have, e.g. ISO 14001, security clearance]
- [ ] Delivery outside where we can work: [areas]
- [ ] Fewer than [10] working days to the submission deadline
- [ ] Value above [amount] (more than we can deliver or finance)
- [ ] Value below [amount] (not worth the bid effort)
- [ ] Legal form not eligible (e.g. "registered charities only" when we're a company)
- [ ] Turnover or insurance minimum above ours: [our figures, owner's own]
- [ ] On our never-bid list: [buyers, sectors, contract types]
- [ ] [owner's own]

## 2. The 5 criteria (each scored 0 to 5)
| Criterion | Weight (default) | Our weight |
|---|---|---|
| Sector fit | 30 | |
| Size fit | 20 | |
| Location fit | 15 | |
| Deadline fit | 15 | |
| Eligibility fit | 20 | |

**Weighted score (0 to 100)** = sum of (score x weight) / (5 x sum of weights) x 100.

## 3. Score guide (adapt the words to your business)
**Sector fit**
- 5: core work, our exact keywords or codes ([list])
- 4: mostly our work, a small part we'd subcontract or learn
- 3: related work we've done once or twice
- 2: unknown from the alert (open the notice)
- 1: mostly outside our work
- 0: not our work

**Size fit** (our sweet spot: [amount] to [amount])
- 5: inside the sweet spot
- 4: a little above or below
- 3: at the edge of what we'd take
- 2: value not given
- 1: far from our range but not a knockout
- 0: (knockout covers this)

**Location fit**
- 5: our home area, or remote delivery allowed
- 4: an area we already serve
- 3: reachable with travel costs
- 2: location not given
- 1: possible only with a partner
- 0: (knockout covers this)

**Deadline fit** (our minimum prep: [10] working days)
- 5: 20 or more working days left, no clash with busy periods
- 4: 15 to 19 working days
- 3: 10 to 14 working days, or a clash with a busy period
- 2: deadline not given
- 1: just above the minimum and a clash
- 0: (knockout covers this)

**Eligibility fit**
- 5: everything asked for is in our profile (and set-asides we qualify for, if any)
- 4: one small item to check
- 3: one item we'd need to get before the deadline (e.g. renew insurance)
- 2: eligibility not stated in the alert
- 1: several items missing
- 0: (knockout covers this)

## 4. Bands
- **Shortlist:** [70] and above (top [3] per day go on the shortlist)
- **Maybe:** [50] to [69] (one line each)
- **Skip:** under [50] (counted, kept in the sheet)

## 5. Tie-breaks
1. Nearer deadline first. 2. Buyers or funders we've worked with before (owner's list). 3. Higher sector fit.

## Change log
| Date | Change | Why (owner's words) |
|---|---|---|

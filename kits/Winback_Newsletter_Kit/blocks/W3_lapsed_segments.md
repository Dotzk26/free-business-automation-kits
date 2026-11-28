# Block W3: Lapsed customers and segments

**What it does:** finds customers who stopped coming or buying, based on their last visit or order date and the business's normal visit cycle, and groups them so each group gets the right message.
**Good for:** knowing who you're losing before they're gone for good.
**Starting trust level:** 1 (Report). It reads the working file and writes segment files. Nothing is sent.

## Ask the owner
1. How often does a regular usually come back or buy again? (the visit cycle, from the brief)
2. Who counts as a VIP for you? (default: the top 10% by number of visits or orders, or anyone the owner names)
3. Do you want a gentle reminder 14 days after a win-back email to people who didn't come back? (default no)
4. Anyone who should never get a win-back email? (friends and family, staff, business clients)

## Default segments
Based on the visit cycle **C** (for example a cafe 1 week, a salon 6 weeks, a boutique 3 months). Adjust with the owner and save in RULES.md.

| Segment | Who (default) | Emailed? |
|---|---|---|
| Active | last visit within 2 x C | No (they're fine; they get the newsletter) |
| One-time, never back | exactly 1 visit or order, last one between 2 x C and 6 x C ago | Yes: win-back email 1 |
| Regulars slipping | 2 or more visits, last one between 2 x C and 4 x C ago | Yes: win-back email 2 |
| Lapsed | anyone not in the groups above whose last visit is between 4 x C and 12 months ago | Yes: win-back email 3 |
| VIPs gone quiet | VIP and last visit over 2 x C ago | Yes: win-back email 4, more personal; the owner may prefer to write these themselves |
| Long gone | last visit over 12 months ago | No, by default. Only the "still want to hear from us?" email, if the owner chooses and consent allows |

Short cycles (a cafe): use at least 3 weeks for "slipping" so people on holiday aren't chased. Long cycles (furniture, yearly services): ask the owner, as the defaults may not fit.

## How it runs
1. Read the working file. Only rows with Email status **OK to email** can go into an emailed segment. Re-check every row against `do-not-email.csv`.
2. **Skip** anyone who: got a win-back email in this lapse already; got 2 win-back emails in the last 6 months; is on the owner's never list; gets the newsletter within 7 days (unless the owner said otherwise); came back since the last run.
3. Put each remaining person in **one** segment, checking in this order: Long gone (not emailed), VIPs gone quiet, Regulars slipping, One-time never back, Lapsed.
4. **Write segment files** to `my-business/segments/<date>/<segment>.csv` with first name and email only (for Route A import), and update the "Segment" and "Last win-back" columns in the working file after the owner confirms sending.
5. **Came back:** at each run, anyone with a newer visit than their last win-back email is marked "Came back" in the working file. Count them for W8, but never claim the email caused it.
6. **Report** for the REVIEW: count per segment, up to 3 first names per segment as examples, how many were skipped and why (counts only).

## Test
In setup, show the counts per segment with the default windows. Ask: "Do these groups make sense? Is anyone in the wrong group?" Adjust the windows until the owner agrees, and save them in RULES.md.

## Safety
- Only "OK to email" people, always re-checked against the do-not-email list.
- Segments use dates and visit counts only. Never segment by health, age, religion, ethnicity or anything sensitive.
- No "came back because of our email" claims in reports. Say "came back after the email" and only as a count.

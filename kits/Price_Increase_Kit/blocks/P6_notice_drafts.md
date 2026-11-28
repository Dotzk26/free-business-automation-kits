# Block P6: Notice drafts

**What it does:** writes one personal price change notice per client, from the template for their group, in the owner's voice and the client email language, with **their own** item, current price, new price and start date from the sheet. Each notice is a Gmail draft to that client only, listed in the REVIEW for the owner's OK.
**Good for:** a clear, kind notice for every client, without the awkward blank page and without missing anyone.
**Starting trust level:** 2 (Draft). Nothing is sent until the owner approves (P9).

## Ask the owner
1. How should notices sound? (Warm and personal, or short and businesslike; from the brief.)
2. The reason, what stays the same, and the thank-you lines (from the brief; only what the owner said).
3. Options to mention if any (fewer visits, a different package), or none.
4. All notices in one REVIEW, or in batches over a few days? (Default: batches up to the daily limit, longest notice period first.)

## How it runs
1. **Who:** clients with status **Notice due** (or Not yet, if the owner asks to prepare early), not "Check first", not Leave out, not Tell in person. Group rows by Client ID: a client with 2 items gets one notice that lists both.
2. **Which template** (`message-templates/`): Long-term `01`, Standard `02`, Recent `03`, VIP `04`, Grandfathered `05`. The owner's approved examples in RULES.md win over the templates.
3. **Fill from the sheet only:** first name, item(s), current rate, new rate (New rate used), start date (New rate starts), and for grandfathered clients the "stays until" date (Grandfather until). Currency and date format from setup. Check every number against the sheet before saving the draft.
4. **Write it:** 80 to 160 words before the footer. The new price and the start date appear in the first 3 sentences. A truthful subject line ("Your [item] price from [date]"). The reason in one or two sentences in the owner's words (only if they gave one), what stays the same, the thank-you that fits the group, how to ask questions, the sign-off, and the business details footer. No pressure, no comparisons, no promises the owner didn't make.
5. **Gmail draft** to that client only (no CC, no BCC), as a new email, not a reply in an old invoice thread unless the owner prefers that.
6. **Tell in person list:** clients with no email or Do not email get a short script instead (`message-templates/10_tell_in_person_script.md`), listed at the end of the REVIEW.
7. Hand over to P8. Note in the log: client, template, draft created.

## Test
At setup (Stage 7): 3 clients from different groups. Read each draft's numbers aloud against the sheet with the owner.

## Safety
- Prices and dates only from the sheet, which comes only from the owner's price plan.
- Every notice is approved by the owner before it goes (P8, P9).
- No group emails. One client, one email.

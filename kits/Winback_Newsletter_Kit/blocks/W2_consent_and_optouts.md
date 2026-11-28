# Block W2: Consent and the do-not-email list

**What it does:** gives every customer an Email status (OK to email / Excluded / Do not email / No email address), keeps the do-not-email list up to date from every source, and makes sure nobody who opted out is ever in a draft, segment file or send.
**Good for:** peace of mind. One list that always wins.
**Starting trust level:** 1 (Report). It only updates the owner's own files.

## Ask the owner (setup Stage 2, with CONSENT.md)
1. Where does consent come from? (the export's consent or "accepts marketing" column, a sign-up form, a loyalty app, your own records)
2. For existing customers without a recorded yes: do your local rules let you email them? (Show CONSENT.md for their country, "check your local rules, this is not legal advice". Record the answer and date in RULES.md. Unsure means no.)
3. Has anyone asked you to stop emailing them? Do you have unsubscribes or bounces in a newsletter app? (Export them.)
4. Should I read your Gmail for "unsubscribe" or "stop" replies at each run? (Only if Gmail is connected.)

## How it runs
1. **Collect opt-outs** since the last run, from every source:
   - the newest unsubscribe and bounce export from the owner's newsletter app in `my-business/customers/exports/` (if any);
   - Gmail (if connected): replies to the owner's marketing emails containing unsubscribe, stop, remove me, no more emails, or the same in the owner's languages; and bounce notices for emails sent from Gmail;
   - anything the owner said in chat ("Tom unsubscribed");
   - "no" or "unsubscribed" values in the latest customer export.
2. **Add each one** to `my-business/customers/do-not-email.csv` (email, date, how). Never remove a row unless the owner says that person opted back in themselves (note how).
3. **Set Email status** in the working file for every customer:
   - **Do not email:** on the do-not-email list (always wins);
   - **No email address:** missing or clearly invalid email;
   - **OK to email:** consent column says yes, or a recorded sign-up, or the owner recorded that local rules allow emailing existing customers who haven't opted out (RULES.md, with date);
   - **Excluded:** everyone else (no recorded yes and no owner decision), plus children, staff, suppliers and test accounts.
4. **Clean the waiting work:** remove any Do not email person from waiting segment files, drafts and Gmail batches. If a Gmail draft exists for them, tell the owner in the REVIEW ("Draft for t***@ is no longer valid, please don't send it"); Claude doesn't delete it.
5. **Report** counts only: OK to email, Excluded, Do not email (new this month), No email address.

## Test
In setup, run it once and show the counts. Ask the owner to name one person who opted out (if any) and check they show as Do not email.

## Safety
- The do-not-email list wins over everything, including the owner's request to "just email everyone". Explain kindly why.
- Never guess consent. Unknown means Excluded.
- Never delete the do-not-email list or rows in it.

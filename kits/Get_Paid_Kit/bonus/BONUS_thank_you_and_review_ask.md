# BONUS: Thank you for paying (with an honest review ask)

**What the owner gets:** when an invoice is marked Paid, Claude drafts a short, warm thank-you note in the owner's voice. If the owner wants, it adds one polite line asking for an honest review where the owner collects them (Google, a directory, LinkedIn recommendation). Clients feel appreciated, and reviews come from real clients without any pushing.
**How it works:** Paid invoices from the sheet become thank-you drafts in the REVIEW; the owner approves; P6 sends them. Same "draft, approve, then send" flow.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved thank-yous) only when the owner asks. Never Level 4.

## Why it doesn't duplicate the main kit
The main kit stops at "Paid". This bonus starts there: it's a relationship message, never a payment message. It never mentions money owed.

## When to offer it
- After the first full week, or when the owner says they want more reviews, more repeat clients, or "I never thank people properly".

## Set it up
Create `my-business/automations/thank-you/` with `RULES.md` (same layout as `templates/getpaid-RULES.md`, keeping only what applies: when to send, review link, who gets the review line, voice, never-say list, change log), `log.md` and `TASK.md` (it can run inside the daily check). Test, then schedule with the owner's approval, as in SETUP Stage 6.

## Ask the owner
1. Thank everyone who pays, or only some? (e.g. only invoices over a set amount, only first-time clients, not retainer clients every month)
2. When? (default: the next morning after the owner marks Paid, inside OK hours)
3. Do you want a review line? If yes, **the owner pastes the review link** (their Google review link or profile page) into the brief.
4. Show me 1 or 2 thank-you notes you liked.

## How it runs
1. Each daily check, list invoices marked Paid since the last run that fit the owner's rule and haven't been thanked yet (Reminders log).
2. Skip a client only if they asked to stop or were thanked in the last 30 days. If the invoice was disputed or paid after a final notice, list it in the REVIEW as "Thank-you: your call" so the owner decides whether to send the whole note. The review line is never removed on its own for clients who seem unhappy: it's either in the note or the note isn't sent.
3. Draft 40 to 80 words: thanks for the payment and the work together, one specific detail about the job (from the sheet or notes; nothing private), and an open door ("If you need anything else, just reply.").
4. **Review line (optional, the same for every client, never only for happy ones):** "If you have a minute, an honest review here would mean a lot: [owner's link]. No pressure at all."
5. Put the drafts in the REVIEW. After approval, P6 sends them. Log each one.

## Test
Draft thank-yous for 3 recently paid invoices (don't send). Check the voice with the owner and fix RULES.md.

## Safety (reviews)
- **Never offer anything for a review:** no discounts, gifts, free extras, entries or "thank you" credits. Incentives for reviews are against platform rules and, in many countries, consumer law (the US FTC's rule on consumer reviews bans incentives tied to positive reviews, fake reviews and review suppression).
- **Never ask for a positive or 5-star review.** Ask for an honest one.
- **No review gating:** if the owner turns the review line on, it goes to every paid client who fits the owner's rule, not only to clients Claude thinks are happy. Never send unhappy clients somewhere else.
- **Never write reviews** for anyone, never suggest wording for the client's review, never post reviews.
- Never mention money owed or other invoices in a thank-you.

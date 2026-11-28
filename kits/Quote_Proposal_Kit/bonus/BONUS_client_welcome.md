# BONUS: Client welcome after a yes

**What the owner gets:** when a quote is accepted, a warm welcome email drafted for the owner's OK, with the next steps in the owner's own words, and a short "what we need from you" checklist built from the accepted quote (for example tile choices and access for a renovation, the day's timeline and key photos list for a wedding, logins handover and brand files for an agency). Plus a private kickoff checklist for the owner so nothing is forgotten before the start.
**How it works:** watches the quote tracker for Status "Accepted", reads the accepted quote and the owner's welcome notes, drafts the email and the two checklists, and lists them in the REVIEW. Same "draft, approve, then send" flow as quotes.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved welcome emails) only when the owner asks. Never Level 4.

## When to offer it
- After the first full week, or when the owner mentions onboarding, "clients keep asking what happens next", or forgetting things before a job starts.

## How it differs from the main kit
The main kit stops when a quote is accepted. This bonus starts there. It doesn't send contracts or invoices and doesn't take payments: if the owner's next step is their own contract, deposit or invoice, the welcome email says exactly what the owner wrote ("You'll receive our booking agreement and deposit details from me today") and the owner sends those themselves.

## The rules that matter
- Facts only from the accepted quote, the price book and the owner's welcome notes. No new prices, dates, promises or terms.
- Start dates, shoot dates or launch dates only if the owner confirmed them in writing.
- Never ask the client to send passwords, card numbers or ID documents by email. If the owner needs account access (agencies), the email says the owner will explain the safe way to share access on a call.
- One welcome email per accepted quote. Stop words mean no further emails.

## Set it up
Create `my-business/automations/client-welcome/` with `RULES.md` (same layout as `templates/quote-RULES.md`, keeping only what applies: trigger, welcome notes, checklist items per job type, send hours, voice notes, never-say list, change log), `log.md`, and `TASK.md` (written like `templates/quote-check-task.md`; it can run as a step inside the existing quote check instead of a separate schedule, which saves usage). Test, then schedule with the owner's approval, as in SETUP Stage 7.

## Ask the owner
1. What happens after a client says yes? (step by step, in your words: contract, deposit, booking a date, a kickoff call)
2. What do you always need from a new client before you start? (per job type)
3. What do you always need to do yourself before a start? (order materials, block the calendar, brief a second photographer, set up a client folder)
4. Any client types who don't get this email? (repeat clients, commercial accounts)

## How it runs
1. At each quote check, list quotes that turned "Accepted" since the last run and have no welcome yet.
2. Draft the **welcome email**: first name, a genuine thank-you for choosing them, the job in a few words with the quote number, the owner's next steps word for word, the "what we need from you" checklist (3 to 7 items, from the accepted quote and the owner's list), and the sign-off. Email clients: Gmail draft in the quote thread. Paste clients: text in the REVIEW.
3. Write the **owner's kickoff checklist** to the quote folder (`kickoff.md`): items from the owner's list plus anything from the accepted quote that needs ordering or booking.
4. Add both to the REVIEW as "Welcome" items. Send only what the owner approves (Q6 rules). Tracker Notes: "Welcome sent".
5. If the client replies with questions, draft answers from the brief only; anything else is Needs owner.

## Test
Draft a welcome for the last accepted quote, don't send. Check the voice and the checklists with the owner and save their edits in RULES.md.

## Safety
- Only clients who accepted a quote. No new prices or terms. No contracts, invoices or payment requests written by Claude.
- Nothing is sent without the owner's OK.

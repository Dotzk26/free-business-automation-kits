# BONUS: Welcome emails for new customers

**What the owner gets:** once a month (or every 2 weeks), a short, warm welcome email drafted for every new customer or new subscriber who said yes to emails: thank you, what to expect from the newsletter, one useful thing (a tip, the booking link, opening hours). It turns first-timers into people who know you, before they become "One-time, never back".
**How it works:** reads the customer export for new rows since the last run (first date in the last period, Email status OK to email), drafts one welcome email (Route A: one email for a "new customers" segment file; Route B: one Gmail draft per person, under 50), and lists it in the REVIEW. Same "draft, approve, owner sends" flow as everything else.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved Gmail drafts) only on the Gmail route and only when the owner asks. Never Level 4.

## When to offer it
- After the first newsletter is approved, or when the owner mentions new customers, first-time visitors or "people sign up and never hear from us".
- Skip it if the owner's newsletter app already sends an automatic welcome email to new subscribers (many apps can); say so honestly so people don't get two.

## The rules that matter
- Only new customers with Email status OK to email, checked against do-not-email.csv.
- One welcome email per person, ever. No follow-up series.
- Offers only from the brief (a "welcome" offer must be in the offer table with dates).
- A new customer gets the welcome email instead of a win-back email; W3 skips anyone welcomed in the last 30 days.

## Set it up
Create `my-business/automations/welcome/` with `RULES.md` (keeping only what applies: where new customers come from, the period, the offer if any, voice notes, never-say list, change log), `log.md`, and `TASK.md` (written like `templates/winback-task.md`, steps W1, W2, then the welcome draft and W7), run monthly just after the win-back check. Test, then schedule with the owner's approval, as in SETUP Stage 7.

## Ask the owner
1. What should a new customer know about you? (the one thing regulars love, how to book, opening hours, the loyalty card)
2. Is there a welcome offer? (only if they want one; it goes in the brief's offer table with dates)
3. How often? (monthly by default; every 2 weeks if they get a lot of new customers)

## The email (starting point)
**Subject options:** "Welcome to [business name], [FIRST NAME]" · "Thanks for choosing [business name]" · "Nice to meet you"
> Hi [FIRST NAME],
>
> Thanks for [visiting / your first order / joining our list]. We're so glad you found us.
>
> Once a month we'll send you a short note with what's new, a useful tip and the occasional offer. That's it, no flood of emails.
>
> [One useful thing: the regulars' favourite, how to book, hours, the loyalty card.]
>
> [Welcome offer, only if in the brief, exact wording and end date.]
>
> [Sign-off]
> [Footer with unsubscribe]

## Test
Draft the welcome email for last month's new customers, don't send. Check the voice with the owner and save it in RULES.md.

## Safety
- Same consent and do-not-email rules as every other email. One welcome per person. Owner approves, owner sends.

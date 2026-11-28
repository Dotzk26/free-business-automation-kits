# Block R5: Due email drafts

**What it does:** writes one personal "your service is due" email for each customer on the due list, in the owner's voice: their first name, the service and when it was last done, when it's due, 2 open times (R4) or the booking link, one easy next step, the opt-out line and the business footer. Also writes the one follow-up for customers who didn't reply. Every email becomes a **Gmail draft**; nothing is sent here.
**Good for:** owners who mean to "send those reminders" every month and never get to it.
**Starting trust level:** 2 (Draft). Drafts only.

## Ask the owner (mostly done in the business brief)
1. Customer email language and tone; greeting and sign-off; name to sign with.
2. 2 or 3 customer emails they liked (saved as "Approved examples" in RULES.md).
3. Price in the reminder or not? (Default: not.)
4. What a reminder must never say (their never-say list).

## How it runs
1. Read `my-business/business-brief.md`, the "Email notes" and "Approved examples" in RULES.md, and `message-templates/` every run.
2. **Due email** (types Remind now, Due very soon, Overdue), from `message-templates/01_service_due.md`:
   - **Subject:** truthful and specific: "Your yearly AC tune-up is due in April".
   - **Greeting** with their first name.
   - **Why now** in 1 line: "It's been about a year since we serviced your AC (March 2026)." Use "about" if the date is rough.
   - **Why it matters** only if the brief gives a true reason in the owner's words. No scare tactics.
   - **2 times or the link:** "I can do Tue 14 April at 9 AM or Thu 16 April at 1 PM. Want one of those?" or the booking link.
   - **Price** only if the brief says to include it, exactly as listed.
   - **One next step** ("Just reply with the time that suits you") and the sign-off.
   - **Why you're getting this, the opt-out line and the footer** (`EMAIL_RULES.md`).
   Keep it short: 60 to 110 words before the footer.
3. **Two services due:** one email that names both, with one set of times sized for both jobs.
4. **Follow-up** (type Follow-up due), from `message-templates/02_follow_up.md`: in the same thread, 2 or 3 short lines, no pressure, fresh times or the link, the opt-out line and footer. Only one, ever, per cycle.
5. **Create the draft:** a Gmail draft to the customer's own address only, no CC or BCC. Follow-ups go in the same thread as the due email.
6. Update the sheet note: "Draft ready [date]" (Reminder sent is set only when the email is really sent, R7).

## Test
Draft emails for 3 real customers who are due. Ask: "Is this how you'd write it? What would you change?" (in their language). Save the owner's edits as "Approved examples" in RULES.md.

## Safety
- Real services, real dates, real times, real prices only. Never invent discounts, deadlines, warranty rules or safety risks.
- Never pretend to be a human the owner isn't; sign with the name the owner chose.
- Never send here. Never attach files that aren't in the brief's "files I can send" list.

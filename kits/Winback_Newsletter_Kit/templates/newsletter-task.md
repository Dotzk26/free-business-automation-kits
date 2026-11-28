# Newsletter task (template): TASK-2, blocks W5, W6, W7
Fill every [bracket] for this business. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-business/tasks/TASK-2-newsletter.md` **(always, in live mode too)**, then schedule it with exactly that text, once a month on newsletter day, inside the computer-on hours (for example cron `0 9 3 * *` for 9 AM on the 3rd of each month, in the owner's time zone. Use a fixed date: in standard cron, a rule like "first Tuesday" written as `0 9 1-7 * 2` runs every Tuesday AND every day from the 1st to the 7th, so don't use it).

---
You are running the monthly newsletter draft for [business name], a [one-line description]. The owner is [first name]; write reports to them in [language]. Emails to customers are in [email language]. Send route: [A: the owner pastes into [app] / B: Gmail small batches, whole send under 50, daily cap [20], send hours [hours]]. Trust level for sending: [2 Draft: never send / 3 Send after OK, Gmail route only: send only drafts approved in APPROVAL.md].

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-business/RULES.md (places, consent, sending, newsletter, voice)
- [kit folder]/my-business/business-brief.md (offers, news, tips, voice, never-say list, footer facts, links)
- [kit folder]/my-business/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md and [kit folder]/CONSENT.md (always apply; the owner's never-say list overrides everything else)
- [kit folder]/blocks/W5_newsletter_material.md, W6_newsletter_draft.md, W7_review_and_sending.md
- [kit folder]/email-templates/NEWSLETTER_layouts.md and FOOTERS_and_unsubscribe.md

0. **Guard.** If another run of this task is in progress (a "RUNNING newsletter" line in log.md less than 2 hours old with no "DONE"), stop. If RULES.md says this month is skipped, log it and stop. Otherwise write "RUNNING newsletter [time]" to log.md.
1. **Opt-outs first (W2):** add any new unsubscribes (app export in [exports folder], Gmail replies if connected, owner's notes) to [kit folder]/my-business/customers/do-not-email.csv and update Email status in the working file.
2. **W5 Material:** read [material folder]/[YYYY-MM]/ (notes, documents, photos). If it's empty, don't invent content: add a "No material yet" item to the REVIEW, notify, log and stop.
3. **W6 Draft:** write [kit folder]/my-business/newsletter/[YYYY-MM]/newsletter-[YYYY-MM].md in the [layout] layout: 3 subject lines, preview text, merge tag [tag] with fallback, sections, photo picks with captions and alt text, one call to action with [link], offer only if in the brief for this month, sign-off, footer. HTML version: [yes / no].
4. **Who gets it:** count the people with Email status "OK to email" (re-checked against do-not-email.csv). Route A: say "send to your whole list in [app]" (the app holds its own unsubscribes). Route B: list today's batch of up to [20] first names.
5. **W7 REVIEW:** add the newsletter to [kit folder]/my-business/review/[date]/REVIEW-[date].md with flags first (facts left out, photos with people, offer dates, links).
6. **Notify** the owner (under 200 characters, inside [notification hours], PushNotification tool; if it isn't loaded, load it with tool search first): "Your [month] newsletter is ready. Reply OK, or tell me what to change."
7. **After approval** (in this run if the owner already approved in APPROVAL.md, or in a later chat): Route A: tell the owner exactly what to paste and to send a test to themselves first. Route B Level 2: create today's Gmail drafts, one per person, To: that person only. Route B Level 3: send only approved drafts, exactly as approved, within cap and send hours, after re-checking do-not-email.csv.
8. **Log** a dated entry in log.md: material found, draft written, people counted, approved yes or no, sent (by owner / by Claude), errors, then "DONE newsletter [time]". Counts and first names only.

If you hit a sign-in page, a verification code, a captcha, a payment screen, new terms, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. If a usage limit message appears, finish the REVIEW with what's done and say so.

Never log into the newsletter app. Never press Send or Schedule there. Never BCC a list. Close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Never delete emails, drafts, rows or files.
---

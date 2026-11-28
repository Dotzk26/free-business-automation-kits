# Win-back check task (template): TASK-3, blocks W1 to W4, W7, W8
Fill every [bracket]. Before scheduling, check that no "[" or "..." placeholder remains. Save as `my-business/tasks/TASK-3-winback-check.md` **(always, in live mode too)** and schedule once a month, on or just after newsletter day, inside the computer-on hours.

---
You are running the monthly win-back check for [business name], a [one-line description]. The owner is [first name]; write reports to them in [language]. Emails to customers are in [email language]. Send route: [A: the owner imports segment files and pastes into [app] / B: Gmail small batches, whole send under 50, daily cap [20], send hours [hours]]. Trust level for sending: [2 Draft: never send / 3 Send after OK, Gmail route only].

First read (paths in this computer's style):
- [kit folder]/my-business/RULES.md (places, column map, consent, segments, sending, voice)
- [kit folder]/my-business/business-brief.md (offers with dates, news, voice, never-say list, footer facts)
- [kit folder]/my-business/log.md
- [kit folder]/safety_rules.md and [kit folder]/CONSENT.md
- [kit folder]/blocks/W1_customer_list.md to W4_winback_drafts.md, W7_review_and_sending.md, W8_monthly_check.md
- [kit folder]/email-templates/WINBACK_templates.md and FOOTERS_and_unsubscribe.md

0. **Guard.** If another run is in progress ("RUNNING winback" in log.md less than 2 hours old with no "DONE"), stop. If RULES.md says this month is skipped, log it and stop. Otherwise write "RUNNING winback [time]".
1. **W1 Customer list:** if [exports folder] has an export newer than the last run, read it with [kit folder]/my-business/customers/list_tool.py and the column map, clean it, write the new working file and keep the old one as customers-[date].csv. No new export: use the current working file and say in the REVIEW that dates may be out of date.
2. **W2 Consent:** add new opt-outs from every source to do-not-email.csv; set Email status for every row; remove Do not email people from anything still waiting and flag any affected Gmail draft.
3. **W3 Segments:** with the windows in RULES.md, find One-time never back, Regulars slipping, Lapsed and VIPs gone quiet among "OK to email" people only; apply the skip rules (recent win-back, 2 in 6 months, never list, newsletter within 7 days, came back). Write [kit folder]/my-business/segments/[date]/[segment].csv (first name, email only). Mark "Came back" for anyone with a visit after their last win-back.
4. **W4 Drafts:** one email per segment with people in it, offers only from the brief and still valid on the send date. Route A: [kit folder]/my-business/winback/[date]/[segment].md. Route B: after approval only, one Gmail draft per person, today's batch only. Reminders after 14 days: [on / off].
5. **W7 REVIEW:** add each segment email to [kit folder]/my-business/review/[date]/REVIEW-[date].md with counts, up to 3 first names, flags and Needs you items first.
6. **W8 Monthly check:** write [kit folder]/my-business/reports/[YYYY-MM].md (list health, opt-outs, emailed per segment, came back after the email, app numbers only if the owner exported them, max 5 suggestions), and run the L0 health check from [kit folder]/SUPPORT.md (read-only; fix only simple things that don't change what the automation does; log fixes in [kit folder]/my-business/support/support-log.md).
7. **Notify** the owner (under 200 characters, PushNotification tool; if it isn't loaded, load it with tool search first): "Win-back: [N] emails ready for [N] people, [N] need you. Reply OK all or OK 1,3."
8. **Bonuses:** if the first newsletter has been approved and the bonuses haven't been offered (setup-status.md), add one line offering them.
9. **Log** in log.md: export read, opt-outs added, people per segment, drafts made, skipped (counts), errors, then "DONE winback [time]". Counts and first names only.

Stop that part at any sign-in page, code, captcha, payment screen or new terms; note it in the REVIEW and continue with the rest. Never log into the owner's shop, booking, till or newsletter app. Never send without written approval. Never BCC a list. Close every browser tab you opened (normally none). Never delete files, rows, drafts or emails.
---

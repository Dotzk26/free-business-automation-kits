# Repeat Service Reminders RULES for [business name]

**What it does (owner's words):** 
**Trust level for sending (R7):** [2 Draft: owner sends / 3 Send after OK]. Since: [date]
**Business brief:** [full path]/my-business/business-brief.md
**Report channel:** [phone notification / email to ...]
**Approval method:** [A: reply in the Claude app / B: owner sends from Gmail Drafts / both]
**Country and email rules (EMAIL_RULES.md):** [country], [what messages must include]

## Exact places (required, no vague names)
- Sending email (Gmail): [address]
- Service sheet: [full path to Service_Due.xlsx / Google Sheet name]
- Sheet tool: [kit folder]/my-business/service-due/sheet_tool.py
- Job history folder: [kit folder]/my-business/job-history/   (originals in /originals/)
- Job history sources: [field service app export: name / own sheet / Gmail invoices / typed]
- Import mapping (columns in the export): [date = ..., name = ..., email = ..., area = ..., service = ...]
- Service name mapping: [export name: our service type, ...]
- Gmail invoice search rules (if used): [e.g. from:me OR from:(invoices@app) subject:(invoice OR receipt) newer than last run]
- Paste inbox: [kit folder]/my-business/service-due/paste-inbox.md
- Calendar(s) for busy times: 
- Booking link: 
- REVIEW folder: [kit folder]/my-business/service-due/<date>/  (Drive copy: [path or none])

## Timing
- Weekly due check: [Monday 8 AM]
- Reply check: [work days 9 AM and 3 PM]
- Monthly summary: [the 1st, 8 AM]
- Remind from [28] days before due, until [14] days before due; overdue customers: [email if less than 120 days overdue / list only]
- Follow-up after [7] days without a reply (one only); No reply after [7] more days
- Send hours: [e.g. 8 AM to 6 PM, Mon to Fri]   Daily send limit: [30]
- Season rules: [e.g. no AC reminders Nov to Feb: hold them until March 1]
- Notification quiet hours: 

## Open times (R4)
- Work days and hours: 
- Minimum notice: 
- Offer window: [from 7 days out to due date plus 14 days]
- Job lengths and travel buffer: 
- Never offer: 
- Offer: [2 times / link / both]
- Calendar event title: [Service, first name, area]

## Email notes (R5)
- Customer email language: 
- Greeting and sign-off: 
- Sign as: 
- Price in the reminder: [no / yes, from the price list dated ...]
- Length: [60 to 110 words before the footer]
- "Why you're getting this" line: [e.g. "You're getting this because we serviced your [service] in [month year]."]
- Opt-out line: [e.g. "Prefer not to get these reminders? Reply 'stop' and I'll take you off the list."]
- Business details footer: [business name · contact email · postal address if required]
- Files I can send: [none / list]
- Approved examples (owner-approved emails, add the best ones each month):
  1. 
  2. 
  3. 

## Never email
- Opt-out = Yes, Closed, Booked, Declined this time, "Check first" in Notes, open complaints
- [owner's own items, e.g. commercial accounts, family and friends]

## Needs owner (never drafted)
- Complaints, refunds, damage, warranty questions, price arguments, data or deletion requests
- [owner's own items]

## Never say (this business)
- Everything in `safety_rules.md`
- [owner's own never-say items from the brief]

## Change log
| Date | Change | Asked by |
|---|---|---|

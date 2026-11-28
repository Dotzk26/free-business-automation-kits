# Maintenance Desk RULES for [business name]

**What it does (owner's words):** 
**Trust level for sending (M7):** [2 Draft: owner sends / 3 Send after OK]. Since: [date]
**Property brief:** [full path]/my-business/property-brief.md
**Report channel:** [phone notification / email to ...]
**Approval method:** [A: reply in the Claude app / B: owner sends from Gmail Drafts / both]
**Local emergency number(s):** [number per property]

## Exact places (required, no vague names)
- Request inbox: [address]
- Gmail search rules: [e.g. in:inbox newer than last run, not from:me, (subject:"Repair request (form)" OR from:(tenant and staff addresses) OR (leak OR broken OR "not working" OR repair OR fix OR heater OR aircon OR lock OR pest OR mould)) plus replies in threads of open jobs]
- Senders that are never repair requests: [booking platform marketing, rent reminders, suppliers, newsletters]
- Contractor senders (from the Contacts tab): [addresses]
- Form route: [A: "Repair request (form)" emails / B: response sheet [name], read only / none]
- Paste inbox: [kit folder]/my-business/desk/paste-inbox.md
- Maintenance sheet: [full path to Maintenance.xlsx / Google Sheet name]
- Sheet tool: [kit folder]/my-business/desk/maintenance_tool.py with [kit folder]/my-business/.venv
- Calendar for preventive reminders: [name]
- REVIEW folder: [kit folder]/my-business/desk/<date>/  (Drive copy: [path or none])

## Timing
- Desk check: [every 1 hour / every 2 hours], [days], [from] to [to]
- Send hours, tenants and guests (quiet hours outside them): [e.g. 8 AM to 8 PM]
- Send hours, contractors: [e.g. 7 AM to 6 PM, Mon to Sat]
- Daily send limit: [30]
- Follow up after (days without an update): Emergency [1], Urgent [1], Normal [3], Low [7] (same as the Start tab)
- Contractor follow-ups per job: max [2]
- "Is it fixed?" message after Done: [yes / tenants only / no]; suggest Closed after [3] days
- Preventive check: first desk check of the day; reminders [7] days before (monthly tests: [1st of the month])
- Monthly summary: [day, time]
- Notification quiet hours (emergency alerts always go through): 

## Who does what (M5)
| Category | Property | Default contact (Contacts tab name) | Ask owner first? |
|---|---|---|---|
| | | | |
- Jobs the owner does personally: 
- Ask the owner first when: [cost over amount / job types]
- Contractor may get the tenant's or guest's first name and phone: [no (default) / yes]

## Message notes (M4, M5, M8)
- Message language (and "match their language": yes / no): 
- Greeting and sign-off: 
- Sign as: 
- What we may promise in acknowledgments: [e.g. "we'll be in touch within 1 working day" / nothing]
- Emergency line in every acknowledgment: [yes / no]
- What we ask for: [photo / access times / pets at home]
- Files I can send: [none / list]
- Approved examples (owner-approved messages, add the best ones each week):
  1. 
  2. 
  3. 

## Urgency rules (M2)
- Emergency: only from the emergency check (EMERGENCIES.md) plus: [owner's extra items]
- Urgent: [e.g. no hot water, no heating or cooling, a lock that won't close, a fridge stopped, a non-emergency leak, a guest arriving within 24 hours]
- Low: [cosmetic, nice to have]
- Everything else: Normal

## Needs owner (neutral acknowledgment only)
- Complaints, disputes about who pays, deposits, rent, legal letters, insurance claims, accessibility or accommodation requests, anything with a lawyer, inspector or official
- [owner's own items]

## Never say (this property)
- Everything in `safety_rules.md` and `EMERGENCIES.md`
- [owner's own never-say items from the brief]

## Change log
| Date | Change | Asked by |
|---|---|---|

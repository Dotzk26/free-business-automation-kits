# Appointment Reminder RULES for [business name]

**What it does (owner's words):** 
**Trust level for sending (A7):** [2 Draft: owner sends / 3 Send after OK]. Since: [date]
**Business brief:** [full path]/my-business/business-brief.md
**Health settings:** [on / off]
**Report channel:** [phone notification / email to own address / both]
**Approval method:** [A: reply in the Claude app / B: owner sends from Gmail Drafts / both]

## Exact places (required, no vague names)
- Sending Gmail address: 
- Appointment calendar(s) and "is an appointment" rule: [e.g. calendar "Bookings"; events with a guest email; skip titles starting "Personal" or "Break"]
- Where the client email is: [event guest / description line "Email:" / booking email / export column]
- Booking tool email senders and subject patterns: [new: ... / change: ... / cancel: ... / no-show: ...]
- Export folder, file pattern, interval and time zone: [path, e.g. bookings-*.csv, daily, local time]
- Export column map: [date=..., time=..., client=..., email=..., service=..., staff=..., status=...]
- Paste inbox: [kit folder]/my-business/appointments/paste-inbox.md
- Appointment sheet: [Google Sheet name / full path to appointments.xlsx]
- Sheet tool (Excel route): [kit folder]/my-business/appointments/sheet_tool.py
- REVIEW and SCHEDULE folder: [kit folder]/my-business/appointments/<date>/  (Drive copy: [path or none])
- Booking link: 

## Reminder split (no double reminders)
| Source or service | 48h | 24h | Texts | Notes |
|---|---|---|---|---|
| [e.g. booking tool] | [Claude / tool / none] | [Claude / tool / none] | [tool sends / none] (Claude never sends texts) | |

## Timing
- Morning run: [time], [days]
- Reply check: [times], [days]
- Reminder 1: [48] hours before (drafted the morning [2] days before)
- Reminder 2: [24] hours before (drafted the morning of the day before; before [10 AM] appointments may go the afternoon before)
- Confirmation deadline: [noon the day before]
- Minimum lead for any reminder: [3] hours before the appointment
- Send hours: [e.g. 8 AM to 7 PM]   Daily send limit: [60]
- Late cancel window: under [24] hours
- Rebook message after no-show: [yes / no], [next morning]; after late cancel: [yes / no]
- Repeat no-show limit: [2] in [90] days, then Needs owner
- Weekly check: [day, time]
- Notification quiet hours: 

## Reschedule times (A5)
- Work days and hours (per staff member if needed): 
- Minimum notice: 
- Offer window: [next 7 days]
- Service lengths and buffers: 
- Never offer: 
- Offer: [times / link / both], [2 or 3] options
- Who updates bookings after an approved change: [owner in the booking tool / Claude in Google Calendar after OK for that exact change]
- Event title format (if Claude edits the calendar): [first name, neutral label]

## Services (label in messages and prep notes)
| Service (as booked) | Label in messages | Length | Prep notes |
|---|---|---|---|

## Message wording (adapted from message-templates/, owner-approved)
- 48h: 
- 24h: 
- Reschedule offer (unconfirmed): 
- Reschedule offer (change requested): 
- Reschedule done: 
- No-show rebook: 
- Late cancel reply: 
- Policy line (exact wording, where used): 
- Sign-off and name: 
- "No reminders" line: 
- Approved examples (add the best ones each week):
  1. 
  2. 
  3. 

## Needs owner (never drafted)
- Complaints, fee or refund questions, health details, children's wellbeing, angry replies, repeat no-shows
- [owner's own items]

## Never say (this business)
- Everything in `safety_rules.md` (no fees or money owed, no health details, no shaming)
- [owner's own items from the brief]

## Change log
| Date | Change | Asked by |
|---|---|---|

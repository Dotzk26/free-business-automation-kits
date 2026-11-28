# SYSTEM: Staff time tracking and payslip drafts

**What the owner gets:** staff log in, out and lunch in one place; Claude keeps the attendance sheet, flags lates and missing logouts, and drafts payslips on payday for the owner to check.
**Built from:** Block 2 (Track & report).
**Starting trust level:** 1 (Report). The owner approves every payslip and does the paying.

## Ask the owner
1. How do staff log time now? (group chat messages like "in 8:02", a Google Form, a shared sheet, a time clock export)
2. Schedules, break rules, rate per day or hour, overtime and late rules.
3. Payday dates and what a payslip should show.

## How it runs
1. Daily: read the logs (read only if it's a chat), update the attendance sheet, flag missing logouts and lates in the evening report.
2. Payday: compute hours and pay from the owner's written rules; draft each payslip; the owner checks and pays.
3. Weekly: one line per staff member (days, hours, lates).

## Safety
- Claude never pays anyone or changes rates. Unclear entries are flagged, never guessed.
- Payroll and tax rules: "check with your accountant". Staff data stays in the owner's files.

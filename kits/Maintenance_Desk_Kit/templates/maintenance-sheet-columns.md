# Maintenance sheet layout

File: `Maintenance.xlsx`, copied from `templates/Maintenance_TEMPLATE.xlsx` in setup Stage 4 (Excel in the owner's Google Drive folder, Excel on this computer, or the same layout in Google Sheets if a tool can edit it). The formulas work in Excel and Google Sheets. Claude updates it with `maintenance_tool.py`, which works out the formula values itself with the same rules (openpyxl can't read formula results).

Grey headers are formulas: never typed over. Dates are YYYY-MM-DD in the owner's time zone.

## Start (settings, yellow cells)
| Cell | Setting | Default |
|---|---|---|
| B4 | Business or property name | |
| B5 | Currency | |
| B6 | Language for messages | English |
| B7 | Today | `=TODAY()` (only change it to look ahead, then put it back) |
| B8 | Cost summary month: first day | last month |
| B9 | Cost summary month: ends before | formula |
| B10 to B13 | Follow up after (days): Emergency, Urgent, Normal, Low | 1, 1, 3, 7 |
| B14 | Preventive "Due soon" window (days) | 14 |

## Requests (one row per job, rows 5 to 504)
| Col | Column | What goes in it | Example (fictional) |
|---|---|---|---|
| A | Job ID | J-0001, J-0002... never reused | J-0036 |
| B | Date in | When the request arrived | 2026-11-24 |
| C | Property | Exactly as on the Units tab | 14 Alder Court |
| D | Unit | Exactly as on the Units tab | 2A |
| E | Reported by (first name) | First name only | Marcus |
| F | Role | Tenant / Guest / Staff / Owner / Cleaner / Neighbor / Other | Tenant |
| G | Channel | Email / Form / WhatsApp (paste) / Airbnb (paste) / Booking.com (paste) / Text (paste) / Phone (paste) / Owner noticed / Other | Email |
| H | Issue (a few words) | No private details | Dishwasher not draining |
| I | Category | From the Lists tab | Appliance |
| J | Photos link | Where the photos already are | Gmail thread / Drive folder link |
| K | Urgency | Emergency / Urgent / Normal / Low | Normal |
| L | Status | New / Acknowledged / Job sent / Scheduled / In progress / Waiting on parts / Needs owner / Done / Closed / Cancelled | Job sent |
| M | Assigned to | Name as on the Contacts tab, or Owner | Appliance Fix Co |
| N | Job request sent | Date | 2026-11-25 |
| O | Scheduled for | Date the contractor confirmed | |
| P | Done date | Date the job was finished | |
| Q | Cost | From the owner's invoice or receipt only | 140.00 |
| R | Paid by | Owner / Insurance / Warranty / Owner decides / Other | Owner |
| S | Receipt or invoice | Reference or link | Invoice DE-2207 |
| T | Last update | Date of the last change (the tool sets it) | 2026-11-25 |
| U | Days open | formula: Done date (or today) minus Date in | 7 |
| V | Days since update | formula: today minus Last update (blank when Done, Closed or Cancelled) | 6 |
| W | Follow-up | formula: "Follow up" when Days since update reaches the Start tab days for its urgency; a Scheduled job only once its date has passed; "Owner to decide" for Needs owner | Follow up |
| X | Notes | Short notes about the job | No date yet |

## Units
Property · Unit · Type (Long-term rental / Short-term rental / Shop / Office / Common area / Other) · Notes. One row per unit (up to 100). The spelling here is what the Cost per unit tab matches.

## Cost per unit (all formulas)
Per unit: jobs reported this month, jobs done this month, cost this month, cost this year to date, open jobs now. "This month" = the Start tab's summary month, by Done date for costs. A totals row ("All units") and a "Not matched to a unit" row (jobs whose Property or Unit spelling doesn't match the Units tab).

## Preventive (rows 5 to 204)
Task ID · Property · Unit (or All) · Task · Every (months) · Last done · Next due (formula) · Days to due (formula) · Status (formula: Overdue / Due soon / OK / Set last done / Set how often) · Who does it · Calendar reminder · Notes.

## Contacts
Name · Trade · Company · Email · Phone (only if the owner wants it here) · How to reach (Email / WhatsApp / Text / Phone / Other) · Covers (properties) · Rates or terms (from the owner) · Owner approved (Yes) · Notes. Job requests go only to rows with Owner approved = Yes.

## Summary (all formulas)
Jobs by status, open jobs by urgency, jobs to follow up, jobs waiting for the owner, preventive tasks overdue and due soon, cost in the summary month.

**Never in the sheet:** full message text, health details, anything about who a tenant or guest is (family, religion, nationality and similar), door, lockbox, alarm or gate codes, Wi-Fi passwords, card or bank details, ID numbers, phone numbers unless the owner asked for them.

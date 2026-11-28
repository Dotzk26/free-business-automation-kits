# KPI sheet: tabs and columns (Weekly_KPI_TEMPLATE.xlsx)

Formulas use only IF, OR, INDEX, MATCH, IFERROR, AVERAGEIFS, SUMIFS, COUNTIFS, SUMPRODUCT, ISNUMBER, DATE and NA, so they work in Excel and Google Sheets. The template was tested with a formula engine on fictional weeks (sales, gaps and all) before shipping.

**Blank means "not available".** Every formula stays blank when an input it needs is blank, instead of showing a false 0.

## Start
| Cell | What | Who |
|---|---|---|
| B4 | Business name | owner / Claude in setup |
| B5 | Currency (shown in headers and notes) | owner / Claude in setup |
| B6 | Year shown on the Months tab | owner / Claude each January |
| B7 | "Up or down" threshold (default 10%) | owner |
| B8, B9 | Names of custom numbers 1 and 2 (for example New reviews, Website visits, Covers) | owner / Claude in setup |
| B10 | Week starts on (Monday) | info |
| B13 to B17 | At a glance: weeks filled, latest week start, weeks checked by owner, not checked yet, weeks with sales missing | formulas |

## Weeks (one row per week, from row 5; room for 156 weeks)
| Col | Header | Who | Notes |
|---|---|---|---|
| A | Week start | Claude | the Monday, a real date |
| B | Week end | formula | A + 6 |
| C | Sales (money in) | Claude | as defined in the numbers brief |
| D | Orders or sales count | Claude | each order ID once |
| E | Refunds | Claude | positive number |
| F | Ad spend | Claude | all platforms, home currency |
| G | Inquiries | Claude | Gmail count (+ typed counts) |
| H | Bookings | Claude | Calendar count or booking export |
| I | New customers (if available) | Claude | only if a source shows it directly |
| J | Staff hours | Claude | total hours |
| K, L | Custom 1, Custom 2 | Claude | names come from Start B8 and B9 |
| M | Net sales | formula | C minus E (blank if either is blank) |
| N | Average sale | formula | C / D |
| O | Bookings per inquiry (rough) | formula | H / G; rough because not every booking comes from an inquiry |
| P | Ad spend as % of sales | formula | F / C |
| Q | Sales per staff hour | formula | C / J |
| R | Sources and gaps (notes) | Claude | where numbers came from, why a cell is blank |
| S | Checked by owner | owner | "Yes" |
| T | Added on | Claude | date of the run |

## Dashboard
- B3 "Week to show": `=Start!B14` (the latest week). The owner can type another Monday to look back.
- Rows 8 to 22: every number with This week, Last week, Change, Change %, the 4-week average (the 4 weeks before the week shown, numbers only) and Up / Down / About the same / not known.
- Rows 27 to 39: the last 12 weeks for the charts (`#N/A` = no number that week, so the chart shows a gap).
- Charts: "Sales, last 12 weeks" (line) and "Orders, inquiries and bookings" (columns).

## Months
- One row per month of the year on Start B6. A week counts in the month it starts in.
- Weeks counted, Weeks missing sales, sums of sales, orders, refunds, ad spend, inquiries, bookings, new customers, staff hours, net sales (weeks with both sales and refunds), average sale, sales vs previous month.
- Year row and a "Sales by month" chart.
- Month totals can differ a little from an app's own calendar-month report, because weeks cross month ends. The month-in-review shows both when the app's report is available.

## Rules for Claude
- Write only Weeks columns A, C to L, R and T, in this week's row. Never type into grey formula columns, S, Dashboard, Months or Start (except setup and the January year change, with the owner's OK).
- Backup before every write. Never delete rows. Never sort.

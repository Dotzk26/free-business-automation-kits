# Block N5: The 5-line report

**What it does:** writes the weekly report in exactly 5 lines, in the owner's language, plus one short data line, and sends the owner a phone notification. The same shape every Monday, so it takes 30 seconds to read.
**Good for:** knowing how the week went before the new week gets busy.
**Starting trust level:** 1 (Report) for the owner. Level 2 (a Gmail draft the owner sends) only if the owner set up sharing with a partner, manager or accountant.

## The 5 lines (layout in `templates/WEEKLY_REPORT-template.md`)
1. **The week:** the main numbers in one line, with last week in brackets. "Sales 6,480 (7,020) · orders 1,240 (1,335) · inquiries 13 (15) · bookings 5 (9)."
2. **Up:** the clearest real rise from N4, with the number and, if known, the reason. "Inquiries 15, up 50% on last week and above the 4-week average (11); your flyer week is in the notes." If nothing really went up: "Nothing really went up this week."
3. **Down:** the clearest real drop from N4, same style. "Bookings 5, down from 9 last week and below the 4-week average (6.75). No known reason." If nothing really went down: "Nothing really went down this week."
4. **Look at:** the one look-at item from N4. "Bookings per inquiry fell to 38% from 60%: about as many people asked, fewer booked."
5. **Suggestion (your call):** one small, practical idea, or "No suggestion this week." "Maybe check how fast this week's inquiries got a reply."

(Example numbers. A change only counts as up or down if it passes the threshold against last week and agrees with the 4-week average; see N4.)

**Data line** (under the 5 lines, small): "Not available this week: refunds. Typed by you: DM inquiries 3. Sheet updated: Weekly_Numbers.xlsx, week of Nov 16."

## Ask the owner
1. Which numbers go in line 1, and in what order? (3 to 5 numbers)
2. Want the suggestion line? (default yes; topics to avoid)
3. How should I tell you? (Claude phone app notification is best; or an email to yourself as a Gmail draft you open, never sent by Claude)
4. Anyone else who should get it? (Level 2 draft each week, the owner sends; or no one)

## How it runs
1. Write the report from N4 into `my-business/numbers/reports/<Monday date>.md` and a copy in `Weekly Numbers/Reports/`.
2. **Rules for every line:** real numbers from the sheet only, rounded the way the owner likes (no decimals for big amounts), currency from the Start tab, no customer or staff names unless the owner asked, "not known" rather than a guess, no line longer than about 25 words.
3. **Notify** in under 200 characters: "Week of Nov 16: sales 6,480 (down 8%), bookings 5. 1 thing to look at. Ads export missing. Report in Weekly Numbers/Reports." (example numbers; PushNotification tool; if it isn't loaded, load it with tool search first)
4. **Sharing (Level 2 only):** create a Gmail draft to the person in RULES.md with the 5 lines (and only the numbers the owner allowed for that person). Tell the owner it's in Drafts. Claude never sends it.
5. **Log** the run in `my-business/numbers/log.md`.

## Test
In setup Stage 5, write the first report, show it, adjust line 1 and the wording until the owner says it's useful. Practice the notification once.

## Safety
- Exactly what the numbers show; no hype, no "great week!" unless the owner likes that tone and the numbers back it.
- No financial, tax or hiring advice. Money questions: "a question for your accountant".
- Never sent to anyone by Claude. Drafts only, for people on the owner's list.

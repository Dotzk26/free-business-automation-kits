# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the seller. Explain the problem in one plain sentence.

## No scheduled tasks tool
The regular shop check needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the seller says "check my shop now".

## My shop email isn't Gmail
- The kit reads Gmail or Google Workspace through the official connector. If customer and order emails arrive at another provider (Outlook, Yahoo, a hosting mailbox), the seller can set up **forwarding** of all mail, or only shop mail, to a Gmail address in that provider's own settings. Show them where the setting usually is; they do it. Claude never changes mail settings.
- Replies: if the seller wants replies to come "from" the shop address, Gmail has a "Send mail as" setting the seller can set up themselves (Gmail settings, Accounts). Otherwise drafts are sent from Gmail, or the seller copies them into their usual mail app.
- Many platforms let the seller change the "customer email" or "sender email" address in the shop's own settings; that's the seller's choice and the seller's click.

## The Gmail connector isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat (connector toggle in the chat).
- If access was denied, reconnect and approve the permissions the kit needs (reading mail, creating drafts).

## A customer question was missed
1. Find the email by hand (sender, subject, date). Was it in the inbox, or in Spam, Promotions or another mailbox?
2. Does it match RULES.md's search rules? If a form or marketplace uses a new sender or subject, add it.
3. Was it an Etsy, Instagram or WhatsApp message? Etsy needs the notification email turned on in the seller's Etsy settings (the seller checks); social messages only reach Claude by the paste route (PLATFORMS.md).
4. Was the computer off at the time? It's picked up at the next check; if it's older than 7 days, add it by hand.
5. Add the question now, draft the reply, and note the fix in the change log.

## Order not found
- Is the newest orders export older than the order? Ask for a fresh export (or check `orders-from-email.md`).
- Did the customer write from a different email than the one on the order? Draft the "send me your order number" reply (reply-templates C).
- Is the order on another platform the seller didn't export (for example Etsy and Shopify both)? Add that export.
- Was the date range of the export too short? Ask for the last 30 days.

## Wrong order matched
S1 if it was sent. Then: check the match order in S3 (order number first, then email, then name plus product), and the column map in RULES.md. Two orders for the same customer: the draft must ask which one, never pick. Add a test with the two orders and re-run S3.

## Weekly report numbers look wrong
- Export date range: does it cover the full week? Did the seller export "this month" on day 3?
- Currency: multi-currency shops may export each order in the buyer's currency. Say so in the report and total by currency.
- Sales vs payouts: the export shows sales before platform fees and taxes unless it has net columns. The report says "before fees".
- Refunds: some exports show refunds in a separate file or only on the order's status. If unclear, write "not known".
- One order with many items: count orders by order number, items by quantity.

## Low-stock list looks wrong
- Is the stock column from today's export? Products exports can be older than the inventory export; use the newest stock data.
- Made-to-order, print-on-demand and digital products often show 0 or blank stock. Add them to the skip list.
- Variants: the level applies per variant (size, color), unless the seller asked for product totals.
- Remember: this is a heads-up only. Claude never reorders, never changes stock, never contacts suppliers.

## The export won't open or looks scrambled
- The file may be open in Excel (close it), still downloading, or zipped (the seller unzips it).
- Odd characters: the file may not be UTF-8. Read it with the right encoding, or ask the seller to re-export as "CSV (plain)".
- Very large file: use the optional Python route from SETUP (built-in `csv` module), reading only the mapped columns.

## Etsy notification emails stopped
The seller checks their Etsy email notification settings themselves (Claude never logs in to Etsy). Until fixed, the seller pastes Etsy messages.

## Drafts aren't showing on the phone
- Gmail app, menu, **Drafts**. Drafts sync within a minute or two.
- Same Google account on phone and computer?
- Paste replies (Etsy, social) are never in Gmail; they're in the REVIEW and the chat.

## No phone notifications
- **Normal when the seller is at the computer:** the notification tool may skip the push if they're actively using Claude there. The REVIEW file is always in `my-shop/review/<date>/`.
- The Claude mobile app must be signed in with the same account; allow notifications in the phone's settings. Remote Control may need to be on for pushes to reach the phone.
- Fallback: the seller checks Gmail Drafts a few times a day.

## Scheduling was blocked ("permission denied" when creating a scheduled task)
Creating a task that runs on its own is a big step, so Claude's safety check may stop it until the seller approves.
1. Explain in plain words what the task will do, when, and that it only writes drafts, the REVIEW list and the report.
2. Ask them to approve when Claude shows the permission prompt. If no prompt appears, the seller can switch this chat to a mode that asks for permission (permission/mode selector in the Claude app), then say "try again".
3. Or the seller creates it themselves: Claude app, Scheduled tasks, New, paste the TASK file text and set the time Claude suggests.
Never try to get around the block another way.

## Task didn't run
- Was the computer on, awake, and the Claude app open at that time? (Check the sleep setting.)
- Was it paused? Check the scheduled tasks list.
- Usage limit reached? Check less often.
- Run it once by hand ("check my shop now") to see the error, then read `my-shop/log.md`.

## Laptop lid closed or on battery
Closing the lid sleeps the laptop, and checks won't run.
- **Windows:** the seller can set "When I close the lid: Do nothing" for "Plugged in" (Control Panel, Power Options, Choose what closing the lid does).
- **Mac:** a MacBook sleeps when the lid is closed (unless plugged in with an external display, keyboard and mouse). Keep it open in work hours.
- **"Check my shop now" habit:** when the seller opens the laptop, they say "check my shop now". The check catches up on everything since the last run.

## Gmail sending limits
Gmail has daily sending limits and isn't made for bulk email. This kit only replies to customers who wrote in, with a daily cap (default 30). If Gmail warns about limits, stop sending for the day and tell the seller.

## Sign-in page, verification code or captcha appeared
Normal. Stop and ask the seller to log in or enter the code themselves. Never type it for them. Then re-run.

## The seller asks Claude to "just update the listing" or "refund this one"
Explain kindly that this kit never changes the shop or issues refunds, so a mistake can't reach the live shop or move money. Offer the draft text or the steps, and the seller does it on the platform.

## The seller asks for many listings at once
Write them one at a time, each from the seller's own notes, each saved as its own draft with the checklist. Remind them that some platforms (Etsy especially) remove bot-made listings without human involvement, so each one gets their own review and edit before posting.

## Installed a tool but the terminal says "not found"
PATH didn't refresh. On Windows, close and reopen the Claude app (or open a new terminal). On Mac, open a new terminal window.

## winget not available (Windows)
Ask the seller to update "App Installer" from the Microsoft Store, or give them the official download link for the tool (python.org for Python).

## A customer asks for their data to be deleted
Mark "Needs owner". The seller decides and acts on their platform and in Gmail. Claude never deletes.

## The result was wrong
Ask exactly what was wrong, update RULES.md or the shop brief, test once more, and add a line to the change log.

## The seller wants to undo everything
Pause all scheduled tasks (don't delete files). Their emails stay in Gmail, drafts stay in Drafts, their data stays in `my-shop/`. Nothing on the shop was ever changed by the kit.

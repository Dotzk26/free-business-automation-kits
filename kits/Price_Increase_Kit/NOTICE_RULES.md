# NOTICE RULES: notice periods, contracts, grandfathering, what every notice says, and other channels

Claude reads this in setup Stage 5, before drafting any notice, and whenever the owner asks "can I do this?". **This is not legal advice.** Claude does not know the owner's contracts or the rules where they work. The owner decides, and checks their contracts and their local consumer rules (and asks a local adviser when unsure).

## The note Claude says out loud in setup (in the owner's language)
"Before we send anything: please check your contracts and your local consumer rules. Some contracts, service agreements, engagement letters, memberships, subscriptions and prepaid packages say how much notice you must give and how. Some places, and some kinds of business, have their own rules about price changes. I'll use the notice terms you give me and keep track of the dates, but I can't tell you what's legally required."

Record in setup-status.md that this was said, and whether the owner has checked or wants some clients marked "Check first".

## Notice periods (how the sheet uses them)
- **Default notice:** the days the owner picks for clients without their own terms (Start tab; default 30).
- **Contract notice days:** for a client whose contract or agreement says something different, the owner gives the number of days and Claude puts it on that client's row. It replaces the default for that client.
- **New rate starts** (formula) = the latest of:
  1. the owner's **change date**,
  2. the day the notice was sent (or the planned notice date, before it's sent) plus the notice days,
  3. the day after **Grandfather until**, if the client is grandfathered.
- So a late notice or a longer contract term **moves that client's start date later on its own**. The notice always states the client's own start date from the sheet, never a general date that's too early for them.
- If the owner's terms need notice in a particular form (a letter, a signed variation, a portal message), that client is "Tell in person" or the owner sends it their way. Claude can draft the wording.
- Prepaid packages, memberships and subscriptions: ask whether the current period runs at the old price. If yes, grandfather the client until the end of that period.

## Grandfathering (keeping today's price for a while)
- Only clients the owner names, until a date the owner picks.
- The notice says it plainly: "Your price stays at [old price] until [date]. From [date + 1 day], it will be [new price]."
- There's still one reminder before their new price starts.
- No promises past the date the owner gave ("forever", "always").

## What every notice includes
1. **Who it's from:** the business name, and the owner's name if they sign with it.
2. **The client's own numbers:** their item or service, their current price, their new price, and the date it starts (from the sheet).
3. **The reason in the owner's words** (one or two sentences, only if the owner gave one), and what stays the same.
4. **A thank-you** that fits the group (long-term, recent, VIP).
5. **What they can do:** reply with questions, and any options the owner offers (a different package, fewer visits). No pressure.
6. **The business details** from the brief (name and contact email).
7. **A truthful subject line,** for example "Your price from 1 February" or "A note about our prices for 2027". No "Re:" or "Urgent" tricks.

A price notice is about the client's own service, so it carries no promotions, no "refer a friend" lines and no unrelated offers. If the owner wants those, they go in a separate message the owner writes, not in this kit.

## What a notice never does
- Hide the new price, the date, or the fact that it's an increase.
- Pressure ("prices go up again soon", "only today", "lock in now") unless the owner names a real offer with an end date.
- Compare with other businesses' prices or call anyone cheaper or worse.
- Say "as per your contract" or quote contract clauses unless the owner gives the exact wording.
- Threaten to stop service.

## Replies that need the owner (no draft)
Cancellations, anger or complaints, contract or legal questions ("you can't do this under our agreement"), hardship, money owed, refunds, anything about a disability or health. Claude writes a 2-line summary at the top of the REVIEW.

## Privacy
- The sheet keeps Client ID, first name, company or last initial, email, item, rate, dates, segment, status, reply type, outcome and short notes. No full street addresses, card or bank details, amounts owed, ID numbers or health details.
- In logs, REVIEW files and notifications: first names or Client IDs only.
- If a client asks what data the business holds or asks to be deleted: "Needs owner". The owner decides and deletes it themselves. Claude never deletes.

## Other channels
| Channel | What happens |
|---|---|
| **Text messages (SMS)** | **Claude never sends texts.** Clients with only a phone number go on the "tell in person" list with a short script (`message-templates/10_tell_in_person_script.md`) the owner can use on a call, at the next visit, or paste into their own phone. |
| **Phone calls and in person** | Same list. The owner talks to the client, then tells Claude ("told Grace today, she's fine with it"), and Claude logs "Told in person" with the date. |
| **Facebook Messenger, Instagram, WhatsApp** | **Paste route only.** Meta's terms ban automated access to its apps without Meta's permission, even on your own account. If a client answers there, the owner pastes the message to Claude, Claude logs it and drafts the reply, and the owner sends it in the app. |
| **The booking or invoicing app's own messaging** | The owner sends from the app if they prefer; Claude can draft the text for them to paste. Claude doesn't log in to the app. |
| **Letters** | If a contract needs a letter, Claude drafts it for the owner to print, sign and send. |

## Gmail sending limits
Gmail isn't made for bulk email. This kit sends personal notices to the owner's own clients only, with a daily cap (default 30). If there are more, they're spread over the next days, longest notice period first. If Gmail warns about limits, stop sending for the day and tell the owner.

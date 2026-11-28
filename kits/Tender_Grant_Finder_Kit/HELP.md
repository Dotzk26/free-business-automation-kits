# HELP: fixes for common problems (Claude reads this first when something fails)

Try the fix, test again, and only then ask the owner. Explain the problem in one plain sentence.

## No scheduled tasks tool
The daily finder needs the Claude **desktop app** (Code tab) with scheduled tasks.
- Make sure they're in the desktop app, not the website: Code tab, Local, this kit folder.
- Update the Claude app to the latest version, restart it, open the folder again, say "set me up".
- Until it works, everything can still run by hand: the owner says "check my alerts now".

## Scheduling was blocked
Creating a scheduled task needs the owner's approval. In some permission modes Claude's safety check blocks it.
- Tell the owner what the task does (reads alerts, writes the sheet and shortlist, nothing submitted or sent), then ask them to approve the prompt.
- If it's still blocked, the owner can create it themselves: Claude app, Scheduled, New task, paste the text of the TASK file, set the time. Walk them through it.

## My email isn't Gmail
- The kit reads Gmail or Google Workspace through the official connector. Two options, both done by the owner: subscribe to the portal alerts with a Gmail address, or forward alert emails from their usual provider to Gmail in that provider's own settings (Outlook, Yahoo and most hosting mailboxes have a forwarding or rules setting). Claude never changes mail settings.
- If a Microsoft or other mail connector exists for their plan (if available), tell the owner honestly that this kit's steps are written and tested for Gmail.

## A connector (Gmail, Calendar or Drive) isn't showing
- After connecting in Settings, Connectors, start a **new chat** in this folder; new tools load at the start of a chat.
- Check the connector is turned on for this chat (connector toggle in the chat).
- If access was denied, reconnect and approve the permissions the kit needs (reading mail, reading and creating calendar events).

## No alert emails arriving
1. Search Gmail for the source's sender, including Spam, Promotions and All Mail. If found there, the owner can mark it "not spam" or create a filter themselves.
2. The owner signs in to the portal and checks the saved search or alert is **on**, has the right email address and isn't paused. Some portals stop alerts after a while or when an account is inactive.
3. Filters too narrow: some portals only notify when every chosen filter matches. Suggest broader keywords or categories; scoring will narrow them.
4. Some portals have had notification outages (CanadaBuys, for one, has posted notices about interrupted emails). Suggest the owner checks the portal by hand once a week and pastes anything relevant.
5. Note the fix in RULES.md.

## A good opportunity was skipped
1. Find the alert email. Was it received? If not, see "No alert emails arriving".
2. Check the log for the reason: knockout (which rule?), low score (which criterion?), or not recognized as an opportunity (layout).
3. Knockout too broad: rewrite the rule (for example "ISO 14001 required" should not fire when the notice says "or equivalent"). Missing keyword: add it. Then re-score and show the owner.
4. Add it to the sheet by hand with the right score, and note the fix in the scoring change log.

## Wrong deadline or value
- The alert email may round or summarize. The **documents** are the source of truth; ask the owner to save them in the bid folder, then re-read.
- Time zones: use the zone written in the documents. If missing, flag it and set the calendar event a day early.
- If a portal changed its email layout, update the layout note for that source in RULES.md and re-read the last 3 alerts from it.

## A draft said something untrue
S1. Then:
1. Find the sentence and its `[Source]` tag. No tag: Claude broke the honesty rule; remove the sentence and recheck the whole draft.
2. Tag present: open the source file. Is the fact really there? Is it out of date? Fix PROOF_INDEX.md (mark old facts, add dates).
3. Ask the owner what is true, save it to the proof library with "owner said, [date]", and redo the draft.
4. Add a line to RULES.md if needed (for example "never mention project X").

## Sheet is locked
- The Excel file is open on this or another computer, or Drive is syncing it. Ask the owner to close it in Excel; wait a minute and retry.
- If it keeps happening, write new rows to `my-business/opportunities/pending-rows.md` and add them at the next run.

## Task didn't run
- Computer off or asleep at the run time, Claude app closed, task disabled, a permission prompt waiting, or a usage limit. Check the scheduled task's history and log.md.
- Move the run to a time the computer is reliably on. The next run catches up (14 days look-back).

## A document can't be read
- Scanned PDFs (images) may not have text. Ask the owner whether the portal offers a text or Word version, or ask them to type the key questions into the checklist.
- Password-protected files: the owner opens them; Claude never asks for the password.
- Very large files: read the specification and question sections first; list anything skipped in the checklist.

## winget not available
- Windows 10 or 11 without the App Installer: the owner can install "App Installer" from the Microsoft Store (they click), or install Python from python.org (official source). Ask before installing anything.

## Usage limit messages
- Long answer drafts use the most usage. Keep T7 out of the scheduled run (the default) and draft in a chat when the owner asks.
- Fewer runs (once a day), fewer sources, or the Max plan.

## Laptop lid closed or on battery
- Scheduled runs need the computer awake. Keep it plugged in with the lid open at the run time, or run by hand: "check my alerts now".

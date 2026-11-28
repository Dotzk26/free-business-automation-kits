# Block O5: Intake checklist (Google Form or checklist doc)

**What it does:** gives each new client the owner's intake checklist for their service, as a link to the owner's free Google Form, a checklist doc in the client folder, or a simple list in the welcome email, and adds every item to the tracker so Claude knows what is still missing.
**Good for:** collecting everything once, instead of ten separate emails.
**Starting trust level:** 1 (Report) for preparing the checklist and the tracker items. The checklist reaches the client only inside an approved email (O4, O8).

## Ask the owner
1. Per service: what do you always need from a new client before you start? (4 to 12 items: information, answers, files, access, choices)
2. Which items are sensitive? (ID, tax or bank papers, health information.) They go through your secure route only, never the form or email.
3. Google Form, checklist doc, or a list in the email? (Form is best when you ask questions; a doc or list is fine for files and access.)
4. Any item that's optional, or only for some clients?

## How it runs
1. **Setup, once per service:** fill `templates/intake/intake-checklist-template.md` into `my-business/intake/[service]-checklist.md`. For the form route, write `my-business/intake/[service]-form-text.md` from `templates/intake/google-form-text.md`; the owner creates the form (or Claude does, if a Forms tool is available and the owner says yes) and gives Claude the share link, saved in RULES.md.
2. **For each new client:** copy the service's items to the tracker (O2, `add-items`), status Missing. Mark sensitive ones "secure route".
3. **Doc route:** save `Intake checklist - [Client name]` in the client folder (Google Doc if a Drive tool can create one; Word file with python-docx if the owner said yes to installing it). Items as a tick list, each with one line on how to send it.
4. **Form route:** the welcome email carries the form link and a short list of anything the form doesn't cover (files, access).
5. **Answers coming back** (CHANNELS.md, Part 2): form notification emails, reply emails, files in the client folder, invite emails, or the owner's words. Mark items Received (O2) with the date and how. If unsure ("is `IMG_2041.png` the logo?"), ask in the REVIEW.
6. **Access items:** the checklist explains the platform's own way to invite the owner (for example "Add me as a user in your website's settings: [owner's email]"). When the invite email arrives, the item is Received; the owner accepts it themselves.

## Test
Build the checklist for one service with the owner. If they chose the form route, create the form together and send one test answer to see the notification arrive in Gmail.

## Safety
- No questions in forms or emails asking for passwords, ID numbers, tax numbers, card or bank numbers, or health details.
- Form answers stay in the owner's Google account. The tracker gets item names and status only, never the answers.
- The checklist comes from the owner's own list. Claude never says what a law, tax office, lender or authority requires.

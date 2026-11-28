# Block P8: Share with staff

**What it does:** after the owner approves a document, gets it ready for staff in the way the owner shares: a copy in the `Staff copies/` folder, a copy-ready text for the group chat, or a print-ready checklist. The owner does the sharing.
**Good for:** staff always seeing the latest approved version, and never a draft.
**Starting trust level:** 2 (Draft): Claude prepares, the owner moves, posts or prints. Level 3 (Copy after OK): Claude copies approved files into `Staff copies/` only.

## Ask the owner
1. How do staff get documents? (shared Drive folder, group chat, printed, email, in person)
2. If a shared folder: have you shared `Staff copies/` with staff as **view only**? (They do it in Google Drive; Claude never changes sharing. Show them where: right-click the folder, Share, add people, set "Viewer".)

## How it runs
1. Only for items approved in the current REVIEW (P4).
2. **Level 2:** tell the owner exactly what to do: "Move SOP-03 v1.1 into Staff copies and remove v1.0", or "Copy the text under item 4 into your team chat", or "Print CHECKLIST-03".
3. **Level 3:** copy the approved file into `Staff copies/`; move the older version from `Staff copies/` to `Archive/`. Never touch other files. Log it.
4. **Group chat text:** short, phone-friendly, no links unless the owner wants the Drive link, no codes. The owner copies and sends.
5. **Print:** the checklist file is one page, large text.
6. Add "Shared: [date], [route]" in the index.

## Test
Share the first approved SOP the owner's way, once, together.

## Safety
- Claude never sends messages, never shares files with people, never changes sharing settings.
- Drafts never go into `Staff copies/`.
- If a staff member says they saw a draft or a wrong version: SUPPORT.md, Severity 1.

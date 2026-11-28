# Block C4: To confirm (the owner checks unclear files)

**What it does:** keeps one short list of files Claude couldn't match for sure, asks the owner in plain words, and updates the tracker from the owner's answers.
**Good for:** catching the wrong month, the wrong person or an unreadable photo before the file is counted.
**Starting trust level:** 1 (Report). Only the owner's words move a To confirm item to Received or back to Missing.

## Ask the owner
1. How do you want to answer? (in the REVIEW reply: "C1 fine, C2 wrong month", or one by one in the chat)

## How it runs
1. Each check, add new To confirm lines to the tracker's To confirm tab (`chaser_tool.py confirm`) and to the top of the day's REVIEW, numbered C1, C2... so they don't mix with draft numbers.
2. Each line: client reference, which item (or "extra file"), file name, where, the reason in one line, and the question ("Is this the January statement?").
3. **Owner answers:**
   - "fine" / "yes": `update-item` Status Received, Checked by Owner, `--owner-words` with their words.
   - "wrong month" / "not it": back to Missing; the next reminder mentions it kindly ("the statement we got was for December; could you send January?") only if the owner says so.
   - "add it as an item": `add-items` for that client.
   - "not needed": Not needed, with the owner's words.
   Mark the To confirm line Done with the owner's answer.
4. No answer: the item stays To confirm. The client's status shows **Confirm files** when nothing else is missing; the weekly summary lists To confirm items older than 3 days.

## Test
In setup, answer 1 or 2 real To confirm items together and show the tracker change.

## Safety
- A client saying "that's the right one" in an email is information for the owner, not a confirmation. Only the owner confirms.
- Never describe document contents in the To confirm line ("shows income of..."). Name, period and reason only.

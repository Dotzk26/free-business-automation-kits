# BONUS: Complete file index

**What the owner gets:** when a client's status turns Complete, Claude writes a one-page index of that client's documents: each checklist item, the file name, where it is (Drive folder, Gmail or portal), the date it arrived and who checked it. The owner can use it to start the work, hand the file to a colleague or reviewer, or check nothing is missing before sending an application on.
**How it works:** reads the client's Items rows and the To confirm answers from the tracker, and lists the files in the client's folder. Writes the index as a file in the owner's own `my-business/` folder (and, if the owner wants, a copy as a Google Doc in the client's own Drive folder). Optionally drafts the thank-you email (pattern 4) for the owner's OK.
**Starting trust level:** 1 (Report) for the index. 2 (Draft) for the optional thank-you email.

## When to offer it
- After the first weekly summary, or when the owner mentions handing files to a colleague, a reviewer, a lender or underwriter, or "checking everything is there before I start".

## The rules that matter (read before setup)
- **Names and places only.** The index lists document names, file names, locations, dates and who checked them. Never amounts, ID or account numbers, or anything copied from inside a document.
- **The owner sends it on.** Claude never emails the index or any document to a lender, insurer, authority or colleague. If the owner wants to share it, they do.
- **Extra files** in the client's folder that aren't on the checklist are listed separately ("not on the checklist") so nothing is lost or counted twice.

## Set it up
Create `my-business/automations/file-index/` with `RULES.md` (where indexes are saved, whether a Google Doc copy goes in the client folder, thank-you email yes or no, change log) and `log.md`. Add one step to the end of TASK-1: "For each client that turned Complete since the last run, write the file index." Show the owner the TASK change and get a yes before updating the scheduled task.

## Ask the owner
1. Where should indexes go? (default `my-business/indexes/<client>-<job>.md`; or also a Google Doc in the client's folder, if a tool can create one)
2. Thank-you email when complete: yes or no? (wording from the brief)
3. Anything else on the index? (the deadline, the service, the date complete)

## How it runs
1. For each client that turned Complete since the last run: read their Items rows (document, detail, file name, where, date, checked by) and the closed To confirm lines.
2. List the client's folder; mark files that match an item and list the rest under "not on the checklist".
3. Write the index: client reference, service, date complete, a table of items, the extra files, and one line: "Index of names and locations only. Documents stay in the owner's Drive, Gmail or portal."
4. If the owner wants the thank-you email: draft it in Gmail (pattern 4) and add it to the REVIEW.
5. Log it (client reference, date, index path).

## Test
Write the index for one complete client from the setup batch and ask "Is this useful? Anything to add?"

## Safety
- Read only on documents. Never copies contents, never moves files, never shares folders, never sends documents to anyone.

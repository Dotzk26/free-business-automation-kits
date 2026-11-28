# Block P4: Playbook index and approval

**What it does:** keeps one index of every SOP and plan (number, task, role, version, status, approved by, last reviewed, next review), and puts every new or changed draft into a short numbered REVIEW list for the owner to approve.
**Good for:** knowing what exists, what's approved, and what's waiting, at a glance.
**Starting trust level:** 2 (Draft). Nothing becomes Approved without the owner's written OK.

## Ask the owner
1. Who approves? (the owner, or a manager they name; written in RULES.md)
2. How do you want to approve? (reply "OK 1, 3" in the Claude app on the computer or phone; or "approved" in the chat after reading the file)
3. How should I tell you a REVIEW is ready? (Claude phone app notification; or just in the chat)

## How it runs
1. **Index:** `Playbook Index.xlsx` (or `.md`) in the playbook folder, columns from `templates/playbook-index-columns.md`. One row per document. Never delete rows; retired ones get status Retired.
2. **REVIEW file:** `my-business/reviews/REVIEW-<date>.md` from `templates/REVIEW-template.md`. Each item: number, type (new SOP / changed SOP / onboarding plan / task list / still-true check), title, link to the file, what changed (for changes), and the open "[owner to confirm]" points. Numbers keep running through the day, so "OK 3" always means the same item.
3. **Notify** in under 200 characters, only if something is new: "2 playbook drafts ready, 1 question for you. Reply OK all, OK 1, or tell me what to change." (PushNotification tool; if it isn't loaded, load it with tool search first.)
4. **On approval** (exact words written to `my-business/reviews/APPROVAL-<date>.md` with the time):
   - remove "Draft" from the file, set the version (1.0 for new; 1.1 for small changes; 2.0 for a new way of doing the task),
   - index: status Approved, approved by, date, last reviewed today, next review today plus 90 days (or the cycle in RULES.md),
   - the previous version moves to `Archive/` (never deleted),
   - then P8 (share with staff) at the trust level in RULES.md.
5. **Changes requested:** edit, show only what changed, ask for a final OK on that item.
6. **No reply:** nothing changes. One reminder at the owner's chosen time.
7. Log it in `my-business/log.md`.

## Test
In setup, approve the first SOP together and check the index row and the file name.

## Safety
- Only the approver's own written words count, only for the items they name, in the current REVIEW.
- An "[owner to confirm]" point in a safety step blocks approval of that SOP until the owner fills it or removes the step.

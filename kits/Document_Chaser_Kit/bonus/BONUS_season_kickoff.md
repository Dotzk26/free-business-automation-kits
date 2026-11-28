# BONUS: Season kickoff letters

**What the owner gets:** at the start of a season (tax season, a new month of books, a renewal round), Claude prepares every returning client's new job in the tracker from last round's list, and drafts a personal kickoff email per client: "Here's what we'll need this year", based on what they sent last time, for the owner's OK.
**How it works:** reads last round's completed client rows and their items, copies each client into a new row for the new round (never reusing the old row), adjusts the periods ("tax year 2026" becomes "tax year 2027"), and drafts first requests in batches the owner approves. Same "draft, approve, then send" flow as the reminders.
**Starting trust level:** 2 (Draft). Level 3 only if the main chaser is already at Level 3 and the owner asks. Never Level 4.

## When to offer it
- After the first weekly summary, or when the owner mentions the start of tax season, "everyone needs their letter in January", or a new month.

## The rules that matter (read before setup)
- **Last year's list is a starting point, not a rule.** Each client's new list is checked by the owner before any email: things change (a new job, a sold rental). The draft says "Based on last year, we'll likely need the following. If anything has changed, just tell me."
- **Only clients the owner picks** for the new round. Clients who left, asked to stop, or were Manual only are skipped.
- **Batches the owner can read:** at most 10 kickoff drafts per REVIEW, so approval stays real.
- No new data: periods and document names only. Never copy amounts or details from last year's documents.

## Set it up
Create `my-business/automations/season-kickoff/` with `RULES.md` (which service, which clients, the new period wording, batch size, voice notes, change log), `log.md`, and `TASK.md` (written like `templates/chase-run-task.md`, run once when the owner says "start the season", not on a schedule unless the owner wants a yearly or monthly reminder). Test on 3 clients first.

## Ask the owner
1. Which service and which round? (for example individual returns, tax year 2027; or monthly books, March)
2. Which clients come back? (Claude lists last round's clients; the owner says "all except...")
3. What changes for everyone this round? (a new checklist line, a new portal, a different deadline wording)
4. When should the first batch go out, and how many per day?

## How it runs
1. List last round's clients (status Complete or Owner to call) with their items, grouped by service.
2. For each client the owner picked: `add-client` for the new round (same service, new period in the name or Notes), then `add-items` from last round's items with the new period, plus any new checklist lines the owner added. Items that were Not needed last time stay off, but the draft asks "still not needed?".
3. Show the owner the new lists in one table per batch; the owner corrects.
4. Draft the kickoff email per client (pattern `templates/emails/1_first_request.md` with the line "Based on last year...") in Gmail Drafts, and list them in the REVIEW.
5. After approval and sending, log each one as reminder number 0. From then on the normal chaser takes over.

## Test
Prepare 3 returning clients, show the lists and drafts, don't send. Save the owner's wording in RULES.md.

## Safety
- Only the owner's existing clients, only those picked. One client per email. No bulk sends.
- Never assume a client still has the same income, accounts or situation; the draft always invites changes.

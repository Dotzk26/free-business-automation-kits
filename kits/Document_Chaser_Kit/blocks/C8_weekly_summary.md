# Block C8: Weekly summary

**What it does:** once a week, a short summary for the owner from the tracker: who is complete, who is missing what, who is overdue, who needs a call, To confirm items waiting, and reminders sent. Plus a short health check of the setup.
**Good for:** a Monday-morning picture of the season without opening anything.
**Starting trust level:** 1 (Report). It reads the tracker and the log and writes a summary. It changes nothing.

## Ask the owner
1. Which day and time? (for example Monday 8 AM)
2. Phone notification only, or also an email to your own address? (Default: notification and a file. An email to the owner's own address is the only email this kit sends without per-message approval, and only if the owner chooses it; it contains client references, document names and counts, never document contents.)

## How it runs
1. **Count** from `chaser_tool.py status` and the Reminders log for the week: clients by status, documents received this week, still missing, % received overall, reminders sent (by owner or Claude), new To confirm items. "Not known" when a number can't be worked out; never guess.
2. **Lists** (client reference and document names only):
   - **Owner to call:** all reminders used, still missing items.
   - **Overdue:** deadline passed, still missing items.
   - **Nearly there:** 1 or 2 items missing.
   - **To confirm older than 3 days.**
   - **Needs owner** items still open, and paused clients.
3. **Suggestions** (max 3): for example "3 clients are missing the same document: add a line about where to find it?", "No answer to the last 2 reminders: call instead?". Suggestions only; the owner says yes before any change.
4. **Write** the summary to `my-business/chaser/weekly/<date>.md` from `templates/WEEKLY_SUMMARY-template.md`.
5. **Notify** in under 200 characters: "This week: 12 of 20 clients complete, 5 waiting, 2 overdue, 1 to call. 3 files to confirm. Open Claude for details." (example numbers)
6. Run the short health check from SUPPORT.md L0 and add any problem to the summary.

## Test
Run it on the setup clients. Ask "Does this match what you know?"

## Safety
- Read only. No sending to clients. No tracker changes beyond the weekly backup.
- No promises about deadlines being met. Numbers are what the tracker and log show.

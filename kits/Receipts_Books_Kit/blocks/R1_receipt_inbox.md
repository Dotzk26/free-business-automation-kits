# Block R1: Receipt inbox

**What it does:** gives the owner one simple place to drop receipts from the phone (a Google Drive folder), plus an optional subfolder per payer, and gathers everything new for the nightly run.
**Good for:** owners whose receipts live in wallets, pockets, car doors and email.
**Starting trust level:** 1 (Report). It only reads, copies and moves files inside the owner's own `Receipts and Books` folder. It never deletes.

## Ask the owner
1. Which Google account should the business receipts live in? (Same account on phone and computer.)
2. Who pays for business things? Only you, or also a partner, staff (paid back later), a business card and a personal card? (If more than one, offer a subfolder per payer so "Paid by" is never a guess.)
3. Do you also get e-receipts by email? (Online orders, software, travel, utilities. If yes, see Route C in READING_SETUP.md.)
4. Do you have old receipts from earlier this month or year you want in the sheet? (Plan a catch-up batch in SETUP Stage 5; don't do a year in one night.)
5. Anything you snap that is personal, not business? (Use the `Personal` subfolder or tell Claude, and it is recorded as "Owner personal (not business)" or skipped, the owner's choice.)

## How it runs
1. **Folders** (made once in setup, see SETUP Stage 1):
   ```
   Receipts and Books/
     Receipts Inbox/          (snap receipts here)
       <payer subfolders>/    (optional, e.g. Business card/, Personal card/, Cash/, Staff (Ana)/)
     Income Inbox/            (sales reports, payout statements, paid invoices; see R6)
     Receipts Done/           (Claude moves processed receipts here, one folder per month: 2026-11/)
     Income Done/             (same for income files)
     Books/                   (the sheet, summaries, month-end packs, backups)
     Quick entries            (a Google Doc or text file for receipts the owner types instead, Route D)
   ```
2. **Gather:** list every file in `Receipts Inbox/` and its subfolders that is not yet in the processed list (`my-business/books/processed.csv`: file name, size, modified time, entry ID). Catch up on nights the computer was off.
3. **Skip** files that are still uploading or are 0 bytes (try again next run), and files that aren't receipts (a selfie, a screenshot of a chat): put those in Please check as "not a receipt?" and leave them in the inbox.
4. **Note the payer** from the subfolder name (mapped to a nickname in the brief).
5. **Hand off** the list to R2 (read). After R4 has written the row, **move** the file to `Receipts Done/<YYYY-MM of the receipt date>/` (never delete, never rename the original). Files that went to Please check stay in the inbox until the owner answers, then move.
6. If no new receipts arrived: say so in one line in the summary ("No new receipts today"). Don't nag.

## Test
Owner snaps 1 receipt into `Receipts Inbox` and 1 into a payer subfolder (if they use them). Find both on the computer, show name, size and type, and confirm the owner sees the folders in the Drive phone app.

## Safety
- Never delete or rename the owner's receipts. Moves only inside `Receipts and Books/`.
- Never move a file before its row is written and the processed list is updated.
- Tell the owner when Drive storage is getting full; they clear it themselves.

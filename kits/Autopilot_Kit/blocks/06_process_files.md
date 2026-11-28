# Block 6: Process files

**What it does:** turns files the owner drops in a folder into finished work: receipts → expense rows, order screenshots → order log, raw photos → resized/branded product photos, forms → a clean list, invoices → a summary.
**Good for:** paperwork that piles up; owners who take photos of everything.
**Starting trust level:** 1 (Report). It only creates new files and rows; it never edits or deletes the originals.

## Ask the owner
1. What files do you get, and how many a week? (receipt photos, PDFs, screenshots, CSV exports, raw photos/videos)
2. Where should you drop them? (default: `my-business/inbox/<type>/`, or a Google Drive folder if Drive is connected)
3. What should come out? (rows in the expense tracker, a renamed and filed PDF, a branded photo, a weekly summary)
4. How should finished files be named and where should they go?

## How it runs
1. Look for new files in the drop folder (compare with `log.md`).
2. Read each one (Claude can read images and PDFs). Extract what's needed. If something is unclear (blurry receipt), list it for the owner instead of guessing.
3. Write the output (rows, files). Move processed originals to `inbox/<type>/done/` (move, never delete).
4. Short report: "Processed 12 receipts, ₱8,450 total; 1 unreadable (photo_33.jpg)".
5. Heavy files (video, many images): check free memory first; one at a time.

## Test
Process 3 real files with the owner watching. Check the extracted numbers together.

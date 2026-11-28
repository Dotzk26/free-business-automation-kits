# READING SETUP: how Claude reads receipts (core part of this kit)

Read this before SETUP Stage 2, and whenever receipts can't be read.

## Why this file exists
Anthropic's help page for the Google Workspace connectors says that when Claude reads Drive files through the **Drive connector**, it extracts text only and **skips images** (source: support.claude.com, "Use Google Workspace connectors"). A receipt photo is an image. So this kit does **not** rely on the Drive connector to read receipt photos.

Instead, receipts are read from the **Google Drive for desktop synced folder** on the owner's own computer. There, a receipt photo is an ordinary local image file (JPG or PNG) or PDF, and Claude can open it directly with its own file-reading tool in this Code session.

This works in Anthropic's tools today as far as we know, but tools change and every computer is different. That's why setup always starts with **a test on 3 of the owner's real receipts**. If the test fails, the kit switches to a backup route. Never promise the owner a route that hasn't passed the test on their computer.

## The routes (in order of preference)

| Route | How receipts arrive | How Claude reads them | Good for |
|---|---|---|---|
| **A. Photo to synced folder** (main) | Owner snaps a photo in the Google Drive phone app (upload, or the camera button if available) into `Receipts Inbox` | Opens the local JPG/PNG/PDF in the synced Drive folder on the computer | Paper receipts, the default |
| **B. Phone scan to PDF** (backup 1) | Owner uses a scan feature (the Google Drive app's Scan button if available on their phone, or the phone's own document scanner, such as the iPhone Notes or Files app scanner) and saves the PDF into `Receipts Inbox` | Opens the local PDF (PDFs with a text layer are easiest; a scanned PDF is read as a page image) | When photos are blurry, HEIC files won't open, or Route A fails the test |
| **C. Forward e-receipts by email** (backup 2, and for online purchases) | Owner forwards e-receipts to their own Gmail with a label like `Receipts` (or a filter they set up themselves) | Reads the email text with the Gmail connector (if available); PDF attachments are saved to `Receipts Inbox` by the owner, or opened by Claude if the connector can read attachments (if available) | Online orders, software, travel bookings, utilities |
| **D. Owner types it** (last resort) | Owner writes one line in the phone, e.g. "Taxi 14.50 cash 12 Nov client visit", in a `Quick entries` note in Drive (a Google Doc or text file) | Reads the text | Lost receipts, tiny cash costs (the row is marked "No receipt") |

Most owners use **A for paper and C for email**. Record the routes that passed in `my-business/setup-status.md`.

## Before the test: get the synced folder right
1. Google Drive for desktop is installed and signed in to the **same Google account** as the phone (SETUP Stage 1).
2. Find the synced path:
   - Windows: usually a `G:` drive, `G:\My Drive\Receipts and Books\`. Check with `Get-PSDrive -PSProvider FileSystem`.
   - Mac: `~/Library/CloudStorage/GoogleDrive-<account>/My Drive/Receipts and Books/`.
3. **Make the `Receipts and Books` folder available offline** (right-click the folder in File Explorer or Finder, Google Drive, "Available offline"; the owner clicks). In "stream" mode a file may only download when opened, which is usually fine but slower; offline is more reliable for the nightly run.
4. Phone photo format: iPhones often save **HEIC**. If HEIC files won't open in the test, the owner can switch the camera to "Most Compatible" (Settings, Camera, Formats; they change it themselves), or Claude converts a copy to JPG (see "HEIC files" below). Uploading through the Google Drive app may also convert to JPG (behaviour can vary).

## The 3-receipt test (SETUP Stage 2)
Ask the owner for **3 real receipts**, as different as possible:
1. a printed shop or till receipt (the most common),
2. a hard one: faded, crumpled, long, or handwritten,
3. an e-receipt or invoice (email or PDF), if they have one.

Steps:
1. Owner snaps receipts 1 and 2 with the Drive phone app into `Receipts Inbox`, and forwards or saves receipt 3.
2. On the computer, wait until the files appear in the synced `Receipts Inbox` (usually under a minute on Wi-Fi). List the folder and show the file names, sizes and types.
3. **Open each file with your own file-reading tool** (the local path, not the Drive connector). For each receipt, write down: date, vendor, total, tax shown (if any), payment method shown (nickname only, never card digits), currency, and how sure you are (high / medium / low).
4. Ask the owner to look at the paper receipt and confirm each field. Count a receipt as **passed** only if date, vendor and total are all right.
5. Results:
   - **3 of 3 passed** (or 2 of 3, with the hard one honestly marked "low" and sent to Please check): Route A works. Mark it in setup-status.md.
   - **The image wouldn't open at all**: work through "If images can't be read" below, then retest.
   - **It opened but misread amounts**: retake with the tips below (flat, bright, whole receipt in frame); if still wrong, try Route B for that kind of receipt.
6. Save the test result in `my-business/setup-status.md` and `my-business/books/log.md`: route, file types, what was read, what the owner corrected.

Never skip the test, even if the owner is in a hurry. It is the most important 10 minutes of setup.

## If images can't be read
Work down this list, one step at a time, retesting after each:
1. **File not really on the computer yet** (stream mode placeholder, still uploading): check the phone upload finished; make the folder available offline; wait and list again.
2. **HEIC or another format your tool can't open**: convert a **copy** to JPG and read the copy (the original stays untouched). With the owner's OK to install: create the venv (SETUP, commands table) and install `pillow` and `pillow-heif`, then convert. On a Mac, `sips -s format jpeg <file> --out <copy>.jpg` works without installing anything. Or the owner switches the camera to "Most Compatible".
3. **Very large photo**: make a smaller working copy (for example 2000 px on the long side) and read that.
4. **Your file-reading tool can't open images in this session at all**: tell the owner plainly. Switch to **Route B** (scan to PDF) for paper receipts and **Route C** (email) for e-receipts, and test again with the same 3 receipts.
5. **Nothing works**: Route D (owner types short lines) still gives them a clean sheet, the duplicate check and the month-end pack. Say honestly that the kit is less automatic this way, and remind them of the 7-day setup guarantee (TERMS.md).

## Photo tips for the owner (say them once in setup, and again if misreads happen)
- One receipt per photo, flat on a dark table, whole receipt in the frame, good light, no shadow of the phone.
- Long receipts: two photos are fine, name them `...-1` and `...-2`, or use the scanner (Route B).
- Thermal receipts fade within months. Snap them the same day.
- Snap the paper even if you paid by card. The card statement doesn't show what you bought.

## Reading rules (every night)
- Read only from the local file or the email text. Never invent a missing value.
- Total = the final amount paid (after discounts, including tax and tips). If the receipt shows several totals and it's unclear which is paid, send it to Please check.
- Date: use the purchase date on the receipt, not the upload date. Ambiguous formats (03/04) follow the owner's date style in the brief; if still unclear, Please check.
- Currency: if it differs from the owner's home currency, record the original amount and currency in the notes and leave the home-currency amount for the owner or accountant (Please check: "foreign currency").
- Tax: copy the tax amount only if the receipt prints it clearly. Never calculate tax.
- Card digits: never copy them into any file or log, not even the last 4. "Paid by" comes from (1) the inbox subfolder the owner snapped into (for example `Receipts Inbox/Personal card/`, see R1), then (2) what the receipt shows in words (cash, card brand, e-wallet name) matched to the payment nicknames in the brief, then (3) the brief's default. If two of the owner's payment methods could match, write "Please check: which card?" instead of guessing.
- Confidence low on any key field: row status "Please check" with a reason in plain words.

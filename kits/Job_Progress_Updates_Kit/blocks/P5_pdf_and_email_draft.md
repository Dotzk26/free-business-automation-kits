# Block P5: PDF and email draft

**What it does:** builds a simple PDF with the update text and the picked photos, saves it in the job's `Updates/` folder, and creates the email draft in Gmail (or the paste text in the REVIEW).
**Good for:** a tidy, same-every-week update clients can open on a phone and keep.
**Starting trust level:** 2 (Draft). Drafts only; nothing is sent here.

## Ask the owner
1. PDF, photos inline in the email, or both? (default: PDF attached, text in the email body)
2. Business name and a short contact line for the PDF header (no logo needed; a logo file is optional).
3. If the Gmail tool can't attach files: attach the PDF yourself from Drive, or share the client's `Updates/` folder yourself and include its link? (CHANNELS.md)

## How it runs
1. **Build the PDF** with the venv Python:
   `"<venv python>" "<kit>/tools/make_update_pdf.py" --spec "<kit>/my-business/jobs/<id>/<date>-pdf.json" --out "<job>/Updates/<id>_<date>_update.pdf"`
   The spec (JSON) holds: business name, contact line, job name, client first name, date, title, the 5 parts as short paragraphs, and the photo list with captions (working copies from `my-business/work/`). Run `make_update_pdf.py --example` once to see the format. One or two pages, photos 2 per row.
2. **Open the PDF** (or its page count and file size) to check it was made. Keep it under about 8 MB so it goes through email; the tool shrinks photos for this.
3. **Email clients:** create a Gmail draft **to the client in the job card only**: subject and body from P4, PDF attached if the tool supports attachments (if available). If not, the draft body ends with the line the owner chose (for example "PDF: attach from Drive, Updates folder") and the REVIEW reminds the owner to attach it before sending.
4. **Paste clients:** no Gmail draft. The REVIEW shows the paste text and the photo file names (and the PDF path) to attach in the app.
5. Note the draft (or paste) in the Job Sheet's Updates tab with Status "Waiting for OK" (P8).

## Test
In setup Stage 6, build one PDF, open it with the owner, and create one Gmail draft. Ask them to open the draft on the phone.

## Safety
- Draft to the client only. No CC, BCC or forwards the owner didn't ask for.
- Only the picked photos go into the PDF, never the whole folder.
- The PDF never shows the client's full street address, phone number, prices (unless the owner's note gave them for this update) or anything on the "leave out" list.

# BONUS: Handover pack at the end of a job

**What the owner gets:** when a job is finished, a tidy handover PDF and email draft for the client: before and after photos from the same spots, a short summary of what was done (from the sent updates), the dates, and the owner's own care or warranty notes. Also a copy for the owner's records, so "what did we hand over and when?" is easy to answer later.
**How it works:** reads the job's sent updates, the job card and the Job Sheet, finds before and after photo pairs (P3 notes them each week), builds the PDF with `tools/make_update_pdf.py`, and adds the email draft to the REVIEW. Same "draft, approve, then send" flow.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends the approved pack) only when the owner asks. Never Level 4.

## When to offer it
- After the first 2 weekly runs, or when the owner says "job finished", mentions handovers, sign-off, warranty paperwork, or wanting before and after photos.

## The rules that matter (read before setup)
- **Facts only from the owner:** the summary uses sent updates and the owner's notes. Care instructions, warranty terms and product details only from text the owner gives (or a document the owner puts in the job's `Notes/` folder and tells Claude to use). Claude never writes warranty terms or legal wording.
- **Photos:** same rules as P3. Before photos taken before work started may show the client's belongings; leave those out unless the owner says the photo is fine.
- **Marketing use:** the pack is for the client. Using the photos on a website or social media is a separate decision for the owner and the client; this bonus doesn't post anything anywhere.
- No invoice, payment request or final bill in the pack (those stay in the owner's own invoicing tool).

## Set it up
Create `my-business/automations/handover-pack/` with `RULES.md` (same layout as `templates/update-RULES.md`, keeping only what applies: what a handover includes, care and warranty text source, delivery, voice notes, never-say list, change log) and `log.md`. It runs on request ("job finished: J-214"), not on a schedule. Test once on a finished or nearly finished job.

## Ask the owner
1. What should every handover include? (default: summary, before and after pairs, key dates, care notes, who to call)
2. Where do your care or warranty notes come from? (a document you write once, per job type; Claude never writes them)
3. Email with PDF, printed, or both?
4. Should the handover go to anyone else the job card names (for example the property owner and the manager)?

## How it runs
1. When the owner says "job finished: [job]", set Job status "Finished" in the Job Sheet (with the owner's OK).
2. Collect: all sent updates for the job, milestone dates, the job card scope, and before and after photo pairs (same spot, first and last week).
3. Write the handover from the owner's facts: what was done (5 to 8 lines), the start and finish dates, the before and after pairs with captions, the owner's care notes word for word, and the owner's contact line.
4. Build the PDF into the job's `Updates/` folder (`<id>_handover.pdf`), create the Gmail draft (or paste text), add it to the REVIEW as "Handover".
5. Send only what the owner approves (P7 rules). Log it in the Job Sheet's Updates tab (Type "Handover").

## Test
Draft a handover for one job, don't send. Check the photo pairs and the wording with the owner and save the layout in RULES.md.

## Safety
- No facts, warranty terms or care advice that the owner didn't give.
- Only to the client(s) in the job card. Nothing posted publicly.

# Block W6: Monthly newsletter draft

**What it does:** turns the month's material into a short, friendly newsletter in the owner's voice, ready to paste into their newsletter app (or, for tiny lists, as personal Gmail drafts).
**Good for:** staying in touch every month without staring at a blank page.
**Starting trust level:** 2 (Draft). Drafts only. Nothing is sent here.

## Ask the owner
1. Which layout? (from `email-templates/NEWSLETTER_layouts.md`: the Quick update, the Story, or the Shop window)
2. How long? (default: 150 to 300 words; most people read newsletters on their phone)
3. What's the one thing you want readers to do this month? (book, visit, shop the new items, come to the event)
4. Newsletter name, if any (for example "The Fern Monthly").

## How it runs
1. Read the material summary (W5), the brief, the RULES.md "Approved examples" and last month's newsletter.
2. Write `my-business/newsletter/<YYYY-MM>/newsletter-<YYYY-MM>.md`:
   - **3 subject line options** (honest, specific, under about 50 characters) and **preview text**;
   - **Greeting** with the first name tag and fallback;
   - **Sections** from the chosen layout, each with a short heading, 2 to 4 lines, and the photo pick with caption and alt text;
   - **One main call to action** with button text and the real link from the brief;
   - **An offer** only if it's in the brief for this month, worded exactly, with its end date;
   - **Sign-off** and the footer from `email-templates/FOOTERS_and_unsubscribe.md`.
3. If the owner's app has a code block and they want it, also write `newsletter-<YYYY-MM>.html` (simple layout, no scripts, no hidden text).
4. **Route B (whole send under 50):** after approval, create one Gmail draft per person, To: that person only, inside the daily cap. Keep to 1 or 2 small photos.
5. Add the newsletter to the REVIEW (W7) with flags: facts not found in the brief (left out), photos with people (OK confirmed?), offer end dates, links to check.

## Test
In setup, draft the first newsletter from the owner's 2 photos and 2 lines of news. Edit until they're happy and save the approved version as the voice reference in RULES.md.

## Safety
- Only facts from the material and the brief. If something sounds good but isn't in either, it stays out.
- No fake urgency, no invented offers, no claims the owner can't back up, no copied text or photos.
- Never send here.

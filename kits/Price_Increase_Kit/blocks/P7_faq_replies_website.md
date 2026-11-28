# Block P7: FAQ, pushback replies and website text

**What it does:** prepares the words the owner will need once notices go out: a short **FAQ** (why, when, what's included, what if I can't afford it), **reply templates** for the usual pushback ("that's too much", "can you keep my price?", "I found someone cheaper", "I'll have to cancel", "why now?"), and **new text for the website or price page**. All in the owner's voice, from the business brief.
**Good for:** answering calmly the same day instead of worrying over every reply.
**Starting trust level:** 2 (Draft). Files and drafts only. The owner pastes the website text; Claude never edits the website.

## Ask the owner
1. Where do clients see your prices? (Website page, booking page, menu, quote template, social profile.) Paste or save the current text.
2. What will you say if someone says it's too much? (Options the owner offers: fewer visits, a smaller package, a different plan, pausing. Or none.)
3. Will you hold anyone's price if they ask? (Yes for whom, no, or "ask me each time": default "ask me each time", so those replies go to the owner.)
4. Anything you never want said? (From the brief's never-say list.)

## How it runs
1. **FAQ** (`my-business/faq.md`, from `message-templates/07_faq.md`): 5 to 8 questions with the owner's real answers. Used in notices (a link or a few lines, if the owner wants) and in replies.
2. **Reply templates** (`my-business/reply-templates.md`, from `message-templates/08_pushback_replies.md`): one short, kind template per reply type, with only the options the owner offers. Each says which replies always go to the owner instead (cancellations, anger, contract questions, hardship).
3. **Website and price page text** (`my-business/website-price-text.md`, from `message-templates/09_website_price_page.md`): the new price list or menu in the same layout the owner uses now, with the "from [date]" line if they want one. Claude checks every number against the price plan. The owner pastes it on the day they choose (usually the change date, or straight away for new clients if the owner says so).
4. Show each file to the owner and adjust until they're happy. Save the approved versions; P10 uses them.

## Test
At setup (Stage 6): show the FAQ and 2 reply templates. Ask: "Would you be comfortable sending this as it is?"

## Safety
- Answers only from the brief and the owner's decisions. No new discounts, holds or promises.
- The website text is a draft. Claude never logs in to the website, booking page or app to change prices.

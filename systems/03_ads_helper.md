# MAIN SYSTEM: Ads helper (Meta ads)

**What the owner gets:** Claude sets up the whole Facebook and Instagram ad campaign as drafts in Meta Ads Manager (campaign, ad sets, one ad per creative, clear names, tracking links), then checks the results after a few days and tells the owner which ads to keep and which to pause. The owner sets the budget and clicks Publish.
**Built from:** Block 4 (Create & schedule) + Block 2 (Track & report), using Claude in Chrome on the owner's own logged-in Ads Manager.
**Starting trust level:** 2 (Draft). Claude never publishes, never spends, never changes a budget.

## When to offer it
- The owner wants to run ads but finds Ads Manager confusing, or ran ads before without knowing which ones worked.
- They already have content that works (see `systems/02_content_4x.md`): good ads usually come from posts that already did well.

## Ask the owner
1. What's the goal? (messages, bookings or sales on the website, leads, page growth)
2. Which ad account and page? (the owner is logged in to Ads Manager in their own Chrome)
3. Budget and dates: the owner decides. Claude writes them into the draft only as the owner states them.
4. Who is the customer? (location, age range, interests, language)
5. Which creatives? (best reels and photos; Claude can suggest from the top posts)
6. Where should people land? (website page, Messenger, WhatsApp, form)

## How Claude builds it
1. Create the campaign, ad sets and ads **as drafts**.
2. **One ad per creative** (one per video, one per image), named in plain words by its hook ("Video - Tagaytay view under 3K"), never codes, so results are easy to read.
3. Add a tracking tag (UTM) per ad to the website link, so the owner's analytics show which ad sent each visitor.
4. **Turn off Meta's automatic AI changes** (AI-generated text and image variations, auto-crops, browser add-ons) unless the owner wants them. Meta sometimes turns some back on, so Claude re-checks every ad before reporting it's done.
5. Write a short summary for the owner: what's in the draft, the budget they gave, and where to click **Publish** themselves.

## How it runs (after the owner publishes)
- After 3 days (or the day the owner picks), a **read-only** check: per ad status, spend, impressions, clicks, click rate, landing page views, cost per result, and sales or bookings from the owner's own dashboard.
- Report: the 4 to 6 best ads to keep, which to pause, and one suggestion to test next. The owner approves every change.
- Optional rule set in advance by the owner, for example: "If there are 0 sales after 3 days, recommend pausing the sales campaign and write a fix plan." Claude still asks before pausing.

## Safety
- Never click Publish, "Review and publish", or anything that spends money or changes a budget or payment method. After selecting a row in Ads Manager, take a fresh screenshot before clicking any toolbar button, because the buttons move.
- Never touch campaigns or drafts that aren't part of this job.
- Don't edit the text of a live ad; that restarts Meta's review. Suggest a new ad instead.
- Never type card details or passwords. If a login or payment screen appears, stop and tell the owner.
- Ad claims must be true (real prices, real offers, no fake reviews or results).

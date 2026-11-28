# Block S5: Pinterest pin drafts

**What it does:** when the seller asks, writes pin drafts for a product: pin titles, descriptions, alt text, a suggested board and the link to the seller's own product page. Saved as a file the seller copies into Pinterest.
**Good for:** sellers who know Pinterest brings shoppers but never find time to write pins.
**Starting trust level:** 2 (Draft), and it never goes higher. **Not scheduled**: runs only when the seller asks. No automated posting.

## Ask the seller (each time, briefly)
1. Which product, and the link to its live product page?
2. How many pins? (default 3, each with a different angle: the product itself, a use or gift idea, a detail or style angle)
3. Which board(s)? (from the brief)
4. Which images will you use? (The seller picks and uploads the images themselves.)

## How it runs
1. **Read first:** the brief's "Listings and pins" section, `PLATFORM_RULES.md` (Pinterest part), `templates/pin-draft-template.md`.
2. **Write each pin:**
   - **Title:** clear, with the main search words, up to 100 characters (Pinterest's limit; the first 40 or so show in feeds).
   - **Description:** 1 to 3 natural sentences with search words a shopper would use, up to 500 characters, no hashtag walls, no claims the product page doesn't make.
   - **Alt text:** what the image shows.
   - **Board** and **link** (the seller's own product page only).
3. **Save** to `my-shop/pins/<date>-<product>.md`.
4. **How the seller posts (default):** in Pinterest (app or website), Create pin, upload the image, paste title, description, alt text and link, pick the board, then Publish or use **Pinterest's own scheduler** (the "publish later" option).
5. **Optional, only when the seller is signed in and asks right now:** Claude in Chrome may open Pinterest's own pin builder and fill the text fields for **one approved pin at a time**, at a human pace, while the seller watches. Before the seller clicks, Claude reads back the board, link and text it filled in. **The seller clicks Publish or Schedule themselves.** Close the tab afterwards. Never on a schedule, never more pins than the seller approved that session, never third-party posting tools or bots.

## Test
In setup: 3 pin drafts for one product. Show where the scheduler is in Pinterest. Don't post.

## Safety
- No automated posting. No following, liking, commenting, group board spam or repinning bots.
- Links only to the seller's own product pages. No claims beyond the product page.
- If the image was made with AI, remind the seller to check Pinterest's current labeling rules.

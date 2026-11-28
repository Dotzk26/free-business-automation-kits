# Block S4: Listing drafts (product descriptions and SEO titles)

> **Drafts only. The seller edits and posts them. Follow your platform's AI and listing rules, review every draft, and disclose AI use where your platform requires it (see `PLATFORM_RULES.md`, especially for Etsy).**

**What it does:** when the seller asks, writes a listing draft for one product: 3 title options (search-friendly and readable), a product description, tags or keywords, bullet facts, and image alt text, from the seller's own notes and photos. Saved as a file the seller edits.
**Good for:** new products and tired old listings, without starting from a blank page.
**Starting trust level:** 2 (Draft), and it never goes higher. Claude never posts, uploads, publishes or edits a live listing. **Not scheduled**: runs only when the seller asks.

## Ask the seller (each time, briefly)
1. Which product? Your notes: what it is, materials, size and weight, colors or variants, who it's for, how it's made (by you, with a production partner, print-on-demand, AI-assisted design).
2. Photos? (Drop them in `my-shop/listings/photos/`; Claude reads them to describe what's visible, never to guess materials.)
3. Which platform is it for? (Title length, tag count and rules differ.)
4. New listing, or improving an existing one? (If existing, paste the current text.)

## How it runs
1. **Read first:** `PLATFORM_RULES.md` (always), the brief's "Listings and pins" and "Platform notes" sections, and `templates/listing-draft-template.md`.
2. **Platform check before writing:**
   - If the item is an AI-written pattern, recipe, instructions, e-book or how-to guide **for sale on Etsy**, stop and explain kindly that Etsy bans it; offer to help with something else.
   - If the item might be on a platform's prohibited list, or the notes include brand names, characters, famous people, sports teams or song lyrics, flag it at the top and ask before writing.
3. **Write the draft** in the listing language and the seller's voice:
   - **3 title options:** the main search words first, then the most useful details (material, style, size, who it's for). Readable, no keyword stuffing, within the platform's limit (Etsy up to 140 characters; Etsy suggests shorter, clear titles).
   - **Description:** an opening line a customer would care about, then facts (materials, size, care, personalization, processing time from the brief), then shipping and returns in one line each with a pointer to the seller's policies.
   - **Tags or keywords:** up to the platform's limit (Etsy: 13 tags, up to 20 characters each), real phrases a buyer would type, no trademarks.
   - **Alt text** for each photo: plain description of what's visible.
   - **Unknown facts:** "[seller to fill: weight]", never a guess.
   - **AI note:** a reminder line: "If AI helped make this item, choose the matching option in your platform's listing form and say so in the description. Check whether your platform also asks you to disclose AI help with the text."
4. **Save** to `my-shop/listings/drafts/<date>-<product>.md`, with the PLATFORM_RULES.md short checklist at the top, unticked.
5. **Show** the seller the draft in chat and say: "This is a draft for you to edit. Please check the facts, follow your platform's rules, and post it yourself."
6. **Volume:** one product at a time, from the seller's own notes. No batch generation of many listings in one go. If the seller asks for many at once, write them one by one, each with its own notes, and remind them to review each one before posting.

## Test
In setup: one listing draft for one real product. Save the seller's edits as listing notes in the brief.

## Safety
- Never post, publish, upload, schedule or edit a listing on any platform. Never log in to a shop admin.
- Never write "handmade by me" (or similar) unless the seller said so. Never invent materials, sizes, origin, certifications or health claims.
- Never copy text from other sellers' listings. Never write sold patterns, recipes or instructions for Etsy.
- The checklist at the top stays unticked; only the seller ticks it.

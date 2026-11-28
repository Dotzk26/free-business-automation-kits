# Block C4: Photo posts and carousels

**What it does:** turns the best photos (and strong video frames) into single photo posts with a big headline, and carousels of 3 to 10 slides that tell one small story.
**Good for:** menus, price lists, new arrivals, room and amenity tours, "3 looks", before and after with consent, promos.
**Starting trust level:** 2 (Draft). Posts go into the REVIEW file; nothing is posted here.
**Works on every computer profile** (light work, done with Python and Pillow in the kit's venv).

## Ask the owner
1. Square (1080x1080) or portrait (1080x1350) for feed posts? (Portrait shows bigger in the feed; default 1080x1350.)
2. Headline style: on every post, or only on slide 1 of carousels? Logo on posts or not? (From the brand brief.)
3. Which carousel types fit you? (e.g. salon: "3 looks this week"; food: "today's menu", "how we make it"; resort: "room tour, slide by slide"; boutique: "new arrivals"; real estate: "the unit in 6 photos"; gym: "class schedule")
4. Any text you always want on a slide? (branch name, booking link, "message us to book")

## How it runs
1. Pick the photos from C2's pick list (hero photo first). Strong frames from videos can be used too (extract a sharp frame with ffmpeg).
2. **Single photo post:** crop to the chosen size without cutting off the subject; light touch-ups only (straighten, exposure); never change what the product or result really looks like. Add the headline: big, centered or in a clean band, high contrast, brand colors and font, inside safe margins (about 80 px from each edge). Keep the original untouched.
3. **Carousel:** 3 to 10 slides, one idea. Slide 1 = hook headline over the best photo. Middle slides = one detail each (a short label per slide is enough). Last slide = CTA from the brief (e.g. "Book via Messenger", "Order on [app]", "Link in bio"). Same style on all slides. Skip flyer-like, watermarked or text-heavy photos.
4. **Text rules:** real facts and real prices only (from the brief's price list; if a price isn't there, leave it out). No claims the owner can't back up.
5. Save to `Content Autopilot/2 Ready/<date>/photos/` as `P1-<short-name>.jpg` and `C1-<short-name>/slide1.jpg` to `slideN.jpg`. JPG, sRGB, under the platform's size limit.
6. Light on memory: process one image at a time; more than 20 images counts as heavy work (check memory first).

## Test
Make 1 photo post and 1 carousel from the test batch. Ask "Headline readable on your phone? Colors right? Anything you'd change?" Save the answers in RULES.md under "Photo style".

## Safety
- No identifiable customers, clients or children without consent. Blur or crop private info.
- No editing that changes a result (hair, skin, body, food portion) in a misleading way.
- Real prices only.

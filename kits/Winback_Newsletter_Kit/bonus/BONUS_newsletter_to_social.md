# BONUS: Social posts from your newsletter

**What the owner gets:** every time a newsletter is approved, Claude turns it into 3 short social captions (for example one for the new item, one for the tip, one for the event) and one Google Business Profile update, each with a photo pick from the same folder. **The owner posts them by hand** in their own apps. One piece of writing, used twice.
**How it works:** reads the approved newsletter and the material folder, writes `my-business/newsletter/<YYYY-MM>/social-posts.md`, and adds it to the REVIEW. Nothing is posted by Claude.
**Starting trust level:** 2 (Draft). There is no Level 3 for this bonus: Claude never posts, schedules or logs into any social app.

## When to offer it
- After the first newsletter is approved, or when the owner mentions social media, "I never know what to post", or their Google profile.

## The rules that matter
- **Claude never posts.** Facebook, Instagram, Messenger and WhatsApp are never touched by automation (Meta's terms ban automated access), and Claude doesn't log into Google Business Profile, TikTok, X, LinkedIn or any other app. The owner copies and posts.
- Same facts rule as the newsletter: only what's in the approved newsletter, the material folder and the brief. No invented offers, no fake urgency, no "best in town".
- No hashtags stuffing: at most 3 to 5 relevant hashtags if the owner uses them.
- Photos only from the owner's folder; people only with their OK.

## Set it up
Add to `my-business/RULES.md` a short "Social posts" section: which apps the owner posts on, caption length, hashtags yes or no, emoji yes or no, voice notes. Add one step to `TASK-2-newsletter.md`: "After the newsletter is approved, write social-posts.md (BONUS_newsletter_to_social.md) and add it to the REVIEW." Ask the owner before updating the scheduled task.

## Ask the owner
1. Where do you post? (Facebook Page, Instagram, Google Business Profile, others)
2. Short and punchy, or a little story? (and emoji or hashtags, yes or no)
3. Should every caption point to the same link (booking, shop) or no link?

## The output (example layout)
```
POST 1 (Instagram / Facebook): the new item
Photo: IMG_2041.jpg
Caption: [2 to 4 lines] [hashtags if used]

POST 2: the tip of the month
Photo: [pick]
Caption: [...]

POST 3: the event or opening hours change
Photo: [pick]
Caption: [...]

GOOGLE BUSINESS PROFILE UPDATE
Text: [under about 300 words, plain, with the button type the owner picks in Google: Book / Learn more / Order]
Photo: [pick]
```

## Test
Make the social posts from the first approved newsletter. Ask the owner which one they'd post first and save their edits as voice notes in RULES.md.

## Safety
- Claude writes, the owner posts. Never post, schedule, comment, like, follow or message on any platform.
- No claims beyond the approved newsletter.

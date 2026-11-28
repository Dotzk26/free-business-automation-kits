# Block C2: Pick the best shots

**What it does:** looks through the day's raw media and picks only the strong shots: sharp, bright, steady, showing what the customer gets. Skips shaky, dark, blurry, tilted and filler shots instead of forcing them into a post.
**Good for:** owners who upload 50 clips and want the 5 good seconds of each.
**Starting trust level:** 1 (Report). It only reads media and writes a pick list.

## Ask the owner
1. What are your "selling shots"? (salon: finished hair, the chair and mirror, color close-up; food: the plated dish, the pour, the steam, the full table; resort: the pool, the view, the made bed, the room wide shot)
2. What should never be the main shot? (messy counter, empty corners, staff on break, the parking lot)
3. Vertical only, or is horizontal OK too? (Horizontal can be cropped to vertical, but loses the sides.)

## How it runs
1. **Technical checks** (ffprobe, on each file in the media list):
   - resolution: skip videos under 720p as the main shot; warn in the REVIEW;
   - length: clips under 1 second are skipped;
   - orientation: note vertical vs horizontal; horizontal needs a center crop or a blurred-background frame.
2. **Frame sheets:** for every video, make a contact sheet of frames (for example 1 frame per second, tiled, with ffmpeg's `fps` and `tile` filters) at a small size, and look at it. For photos, look at a small preview.
3. **Judge each shot** (visual check of the frame sheet):
   - skip: blurry or out of focus, too dark or blown out, shaky, tilted horizon, floor or ceiling shots, motion blur from whip pans, fingers over the lens, private info visible, people without consent;
   - prefer: steady, level, well lit, the hero subject filling the frame (the dish, the hairstyle, the pool, the room);
   - inside a good clip, pick its **strongest steady stretch** (not just the first seconds). Write the in and out points.
4. **Score and rank:** hero shot (opens a reel or is slide 1), support shots (middle), closing shot (ends on a strong frame, never a wall or blank corner). Save the pick list to `my-business/content/<date>/picks.md`: file, in/out times, role, why picked, any warning.
5. **Not enough good shots?** Use fewer, longer good shots; reuse a good unused shot from the last 7 days; or switch that slot to a photo post. Never pad with weak shots. Note it in the REVIEW ("only 3 good clips today; tip: shoot near a window, hold the phone still for 5 seconds").
6. Keep memory light: make frame sheets one video at a time, small size, and delete only Claude's own temporary frame images afterward (never the owner's files).

## Test
Run on the first test batch. Show the frame sheets and the pick list. Ask "Are these the shots you would choose? Which would you swap?" Save the answers as "Good shot / bad shot" notes in RULES.md.

## Safety
- Skip any media with an identifiable customer, client or child that isn't consent-cleared.
- Skip shots showing private info (receipts, screens, addresses, plate numbers) unless they can be cropped out cleanly.

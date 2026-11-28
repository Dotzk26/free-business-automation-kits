# PHOTO READING: how Claude sees site photos (core part of this kit)

Read this before SETUP Stage 2, and whenever photos can't be read.

## Why this file exists
Anthropic's help page for the Google Workspace connectors says that when Claude reads Drive files through the **Drive connector**, it extracts text only and **skips images** (source: support.claude.com, "Use Google Workspace connectors"). Site photos are images. So this kit does **not** rely on the Drive connector to see photos.

Instead, photos are read from the **Google Drive for desktop synced folder** on the owner's own computer. There, a site photo is an ordinary local image file (JPG or PNG), and Claude can open it directly with its own file-reading tool in this Code session. The Drive connector is still useful for reading Google Docs notes as text (CHANNELS.md).

This works in Anthropic's tools today as far as we know, but tools change and every computer is different. That's why setup always starts with **a test on 3 of the owner's real site photos**. If the test fails, the kit switches to a backup route. Never promise the owner a route that hasn't passed the test on their computer.

## The routes (in order of preference)

| Route | How photos arrive | How Claude reads them | Good for |
|---|---|---|---|
| **A. Drive app upload to synced folder** (main) | Owner or crew uploads from the phone with the Google Drive app into the job's `Photos/` folder | Opens the local JPG/PNG in the synced Drive folder on the computer | Every job, the default |
| **B. Phone photos backed up, then moved** (backup 1) | Owner's phone already backs up photos to Google (for example Google Photos); the owner saves the chosen ones into the job's `Photos/` folder (Drive app "Upload" or "Save to Drive") | Same as A once the files are in the folder | Owners who don't want to change habits |
| **C. Computer copy** (backup 2) | Owner plugs in the phone or uses AirDrop or Nearby Share and drops photos into the job's `Photos/` folder on the computer | Opens the local files | When phone uploads fail or the site has no signal |

Most owners use **A**. Record the route that passed in `my-business/setup-status.md`. Note: Google Photos itself is not read by this kit.

## Before the test: get the synced folder right
1. Google Drive for desktop is installed and signed in to the **same Google account** the phones upload to (SETUP Stage 1).
2. Find the synced path:
   - Windows: usually `G:\My Drive\Job Updates\`. Check with `Get-PSDrive -PSProvider FileSystem`.
   - Mac: `~/Library/CloudStorage/GoogleDrive-<account>/My Drive/Job Updates/`.
3. **Make the `Job Updates` folder available offline** (right-click the folder in File Explorer or Finder, Google Drive, "Available offline"; the owner clicks). In "stream" mode a file may only download when opened, which is usually fine but slower; offline is more reliable for the weekly run. If disk space is tight, make only the active jobs' folders offline.
4. Phone photo format: iPhones often save **HEIC**. If HEIC files won't open in the test, the owner can switch the camera to "Most Compatible" (Settings, Camera, Formats; they change it themselves), or Claude converts a **copy** to JPG (see below). Uploading through the Google Drive app may also convert to JPG (behaviour can vary).

## The 3-photo test (SETUP Stage 2)
Ask the owner for **3 real site photos**, as different as possible:
1. a normal, bright photo of finished or in-progress work,
2. a hard one: dim (inside, evening), a bit shaky, or taken from far away,
3. a photo with a person in it, or a house number, or paperwork on a bench (to test that Claude leaves it out).

Steps:
1. Create `Job Updates/_Test/Photos/` in the synced folder (ask first). Owner takes or picks the 3 photos and uploads them with the Drive phone app into that folder.
2. On the computer, wait until the files appear in the synced folder (usually under a minute on Wi-Fi). List the folder and show the file names, sizes and types.
3. **Open each file with your own file-reading tool** (the local path, not the Drive connector). For each photo, write: what it shows in plain words (for example "kitchen wall, tiles half done, tile cutter on the floor"), whether it is bright and steady enough for a client, and whether it shows anything that must be left out (faces, house number with street, plate, paperwork, codes, personal belongings).
4. Run `tools/photo_check.py` on the folder (venv from SETUP). It prints a brightness and sharpness score per photo and makes smaller working copies in `my-business/work/` without touching the originals.
5. Ask the owner: "Did I see what you shot? Would you have picked the same ones for a client?" Count the test as **passed** if all 3 opened and your description matched what the owner says is in each photo.
6. Results:
   - **3 of 3 passed**: Route A works. Mark it in setup-status.md.
   - **An image wouldn't open**: work through "If images can't be read" below, then retest.
   - **It opened but you misjudged it** (called a dark photo fine, missed a face): note what the owner said, add it to RULES.md "Photo notes", and retest with 1 new photo.
7. Save the test result in `my-business/setup-status.md` and `my-business/log.md`: route, file types, what you saw, what the owner corrected.

Never skip the test, even if the owner is in a hurry. It is the most important 10 minutes of setup.

## If images can't be read
Work down this list, one step at a time, retesting after each:
1. **File not really on the computer yet** (stream mode placeholder, still uploading): check the phone upload finished; make the folder available offline; wait and list again.
2. **HEIC or another format your tool can't open**: convert a **copy** to JPG and read the copy (the original stays untouched). With the owner's OK to install: `pillow-heif` in the venv, then `photo_check.py --convert`. On a Mac, `sips -s format jpeg <file> --out <copy>.jpg` works without installing anything. Or the owner switches the camera to "Most Compatible".
3. **Very large photo**: `photo_check.py` already makes a working copy (2000 px on the long side) in `my-business/work/`; read that.
4. **Your file-reading tool can't open images in this session at all**: tell the owner plainly. The kit can still run in **notes-only mode**: the owner (or crew) marks the 3 to 6 photos to send by moving them into a `Photos/Send/` subfolder, Claude writes the update from the notes and builds the PDF from exactly those files (it can place them without viewing them). Say honestly that photo picking is then manual, and that faces and private details must be checked by the owner.
5. **Nothing works**: say so honestly and remind them of the 7-day setup guarantee (TERMS.md).

## Photo tips for the crew (say them once in setup, and again if photos are poor)
- Hold the phone steady, landscape (sideways) for rooms and gardens, and step back so the whole area is in the frame.
- Turn on the lights or open the blinds inside. Avoid shooting straight into the sun.
- Same spot, same angle each week makes great before and after shots (the bonus handover pack uses them).
- Wipe the lens. Dust on site makes photos hazy.
- Keep people out of shot, or ask first. Don't photograph neighbours, their houses, cars or plates.
- Upload the same day, into the right job's `Photos/` folder.

## Reading rules (every run)
- Read only the local files. Never invent what's in a photo you couldn't open.
- **A photo never adds facts.** It can illustrate what the owner's note says ("tiling done" plus a photo of tiles). It never becomes a fact on its own ("the photo looks finished, so tiling is done" is not allowed). If a photo seems to contradict a note, flag it in the REVIEW and use the note.
- Use photos taken since the last sent update for that job (file date or EXIF date, whichever is clearer; if dates are unclear, ask in the REVIEW).
- Never move, rename or delete the owner's photos. Working copies go in `my-business/work/` and can be cleared by the owner.
- Photos in `Not for client/` are never used.

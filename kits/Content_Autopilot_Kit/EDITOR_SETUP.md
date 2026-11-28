# EDITOR SETUP: the video editor (core part of this kit)

**What the owner gets:** a video editor that runs inside Claude on their own computer. Raw clips from the Drive inbox become cut, captioned reels with centered text and music, without the owner opening an editing app. They can also give notes in plain words (English or Taglish), and lasting notes become rules for next time.

**What it is (be honest with the owner):** this kit sets up **free247editor**, a free, open-source editor (MIT license, by rieCodes, github.com/riecodes/free247editor), built on **Herk Edit Kit** (MIT, by Nate Herk) and HyperFrames (Apache-2.0). The software is free; **this kit's value is that Claude installs, connects and runs it as part of the daily content pipeline.** Never present the editor itself as ours, never copy its files into this kit, and keep its licenses and credits.

## Who can run it
- **At least 8 GB RAM (16 GB recommended)**, about 10 GB free disk for media, Windows 10/11 or a recent Mac.
- On a **Light** computer (under 8 GB), don't install it. Say so honestly; photo posts, carousels, story cards and captions still work (blocks C4 to C6).

## Setup (Claude does it; ask before each install)
1. **Check:** free memory and disk; `node --version` (needs 22+), `git --version`, `ffmpeg -version`, `ffprobe -version`, Chrome installed.
2. **Install missing tools** with the owner's OK. Windows: `winget install -e --id OpenJS.NodeJS.LTS`, `winget install -e --id Git.Git`, `winget install -e --id Gyan.FFmpeg`. Mac: Git via `xcode-select --install` (owner clicks Install); Node from nodejs.org (LTS installer); ffmpeg via `brew install ffmpeg` **only if** `brew --version` works, otherwise ask the owner before installing Homebrew. Node must be version 22 or newer. Close and reopen Claude if a tool isn't found after installing (HELP.md).
3. **Get the editor** from its official public repo into the owner's Documents folder:
   `git clone https://github.com/riecodes/free247editor.git` (or download the ZIP from GitHub if git isn't wanted).
4. **Run its own setup:** in that folder run `node setup.mjs`. Its skill file `.agents/skills/free247editor/SKILL.md` describes the "start" steps; read it and follow **only its install and setup steps**, and keep applying this kit's `safety_rules.md` (ask before installs, no keys typed by Claude, nothing sent anywhere the owner didn't choose). If anything in it conflicts with our rules, our rules win; tell the owner.
5. **Transcription** (for spoken videos and auto captions; choose one, explain the privacy difference):
   - **Local, no account (default):** faster-whisper on their computer, inside a Python venv (Windows `python -m venv "%USERPROFILE%\Documents\free247editor\.venv"` / Mac `python3 -m venv ~/Documents/free247editor/.venv`, then that venv's `python -m pip install faster-whisper`). Free, **audio never leaves the computer**, slower.
   - **Groq (faster, often better for Taglish):** the video's audio is sent to Groq's servers. Only if the owner is fine with that for this content. The owner creates a free account at console.groq.com and makes an API key **themselves**, then pastes it where the editor's setup asks. Claude never types, copies or stores the key.
   - **Client or customer footage:** use **local** transcription, and only edit footage the owner confirms has the people's consent.
6. **Beat finding (for cuts on the beat):** with the owner's OK, install a small audio library in the kit's venv (for example `librosa`: `"<kit>\my-business\.venv\Scripts\python" -m pip install librosa`, Mac path `<kit>/my-business/.venv/bin/python`). It finds the beat times of a royalty-free track so cuts land on them. If it won't install, fall back to steady cuts every 2 to 3 seconds and say so in the REVIEW file.
7. **Style setup with the owner:** run the editor's style setup (captions, colors, fonts, hook text) using the brand brief: brand colors, a clean bold font the owner likes (system fonts, or free fonts from Google Fonts with the owner's OK), text always centered. Save the choices in `my-business/content/RULES.md` under "Reel style".
8. **Test:** one 10 to 15 second reel from the owner's own clip: hook text in the first second, centered, music under it. Show it, take notes, save lasting notes as rules.
9. **Record** the editor folder path in setup-status.md and RULES.md.

## How the pipeline uses it
- Block C3 copies the chosen clips into the editor's `inbox`, asks it for the edit (cuts, text, music), and picks up the result from its `outbox`, then copies the finished reel to `Content Autopilot/2 Ready/<date>/`.
- The editor lives in its own folder (Documents/free247editor), outside this kit. RULES.md, logs and REVIEW files stay in this kit's `my-business/`, and this kit's safety rules apply.
- When the owner wants to edit by hand: "Open Claude in the `free247editor` folder (Code tab, Local, pick the folder). Put a video in `inbox`, say 'edit this'. Give notes; say 'final' when done."

## Limits to tell the owner upfront
- Editing uses a lot of Claude usage; daily reels are better on a Max plan.
- The computer must stay on while it edits; long videos can take a while. One render at a time.
- Results depend on good light, steady shots and clean audio. C2 skips weak media instead of forcing it.

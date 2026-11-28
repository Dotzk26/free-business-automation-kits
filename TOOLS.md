# The tools, plugins and repos I use with Claude

Everything my setup runs on, and what each one helps with. Claude installs or connects only what your chosen automations need, and asks you first every time. All of these are made by their own authors; I don't own any of them.

## Claude itself

| Tool | What it helps with |
|---|---|
| **Claude desktop app** ([claude.ai/download](https://claude.ai/download)), Code tab | Where the kit runs. Claude works with files on your own computer. I use the Max plan. |
| **Scheduled tasks** (in the Claude app) | Runs each automation at its time: morning brief, nightly money check, daily posts. |
| **Remote Control** (Claude phone app) | Control everything from your phone: approve drafts, read briefs, say "stop everything". See `systems/17_run_from_your_phone.md`. |
| **Claude in Chrome** (browser extension) | Lets Claude use websites in your own logged-in Chrome: Facebook, Meta Business Suite, Ads Manager, your shop or booking platform, analytics. You sign in yourself. |
| **Connectors**: Gmail, Google Drive, Notion, calendar | Read and draft emails, read and save files, put priorities on your calendar, keep docs. |
| **Skills** (built in): Word, Excel, PDF, PowerPoint | Make spreadsheets, reports, payslips and PDFs. |
| **Your own skills** | Knowledge files Claude reads automatically, like the business consultant (`systems/16_business_consultant.md`) and a content playbook in your voice. |

## Plugins I installed in Claude Code

| Plugin | Repo | What it helps with |
|---|---|---|
| **context-mode** | [github.com/mksglu/context-mode](https://github.com/mksglu/context-mode) | Keeps big outputs (logs, web pages, data) out of the chat, so long automation runs use less of your Claude limit. |
| **claude-mem** | [github.com/thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | Long-term memory across chats: Claude remembers past work, decisions and corrections. |
| **frontend-design** | Anthropic plugin directory (in the Claude app) | Better-looking pages and dashboards, like the content review board. |
| **Get Shit Done (GSD)** | [github.com/gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) (`npx get-shit-done-cc`) | Plans and builds bigger projects step by step, like a finance app with staff logins. |

## Video and content

| Tool | Repo | What it helps with |
|---|---|---|
| **free247editor** | [github.com/riecodes/free247editor](https://github.com/riecodes/free247editor) | The free AI video editor: cuts, captions, zooms, text and sound from plain-word notes. Built on Herk Edit Kit (Nate Herk) and HyperFrames. See [video-editor](video-editor/README.md). |
| **VectCutAPI** | [github.com/sun-guannan/VectCutAPI](https://github.com/sun-guannan/VectCutAPI) | Lets Claude build CapCut drafts (clips, text, stickers, audio) so you can finish edits in CapCut. |
| **faster-whisper** or **Groq** | (installed by the editor setup) | Turns speech into captions. faster-whisper runs on your computer; Groq is faster but sends audio to its servers. |
| **FFmpeg, Node.js, Git, Python** | official installers (Claude uses winget on Windows) | The basic tools the editor and the scripts need. |

## For a finance app with staff logins (optional)

| Tool | What it helps with |
|---|---|
| **Supabase** (free plan) | The database and staff logins with roles (owner, staff, partner). |
| **Cloudflare Pages** (free plan) | Hosts the private web app. |
| **Google sign-in** | Staff log in with their Google account; only people you add get in. |

You create these accounts and sign in yourself; Claude never handles your passwords. Start with the Google Sheet version in `systems/02_finance_logbook.md` if you're not sure.

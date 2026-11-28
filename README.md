# Free Business Autopilot Kit for Claude (by Jhosua)

This is my plug and play setup, free. It's how I automate my own business with Claude, packaged so you can do the same for yours, plus how to set up the free AI video editor I use.

No course. No payment. You download it, open it in Claude, and type **set me up**.

> ## Support local instead of paying me
>
> This kit is free. If it helped you, please help back what we are building, our local business:
>
> - **[Create your Restorya account](https://restoryastays.com/signup) and book your next staycation with code `FREEREPO` for ₱100 off.**
> - **Own a condo or a house? [Sign up](https://restoryastays.com/signup) and list it on Restorya.**
> - **Share this repo with a business owner friend.**
>
> Restorya is our local short-term rental platform here in the Philippines. Thank you for supporting local.

## Everything I run with Claude, and how you build it for your business

This kit is my whole setup, not a few picks. Everything my Claude chats do every day that can work for another business is here, as a ready-made guide in `systems/`. Claude interviews you first, then builds the ones that fit your business, one at a time, and you can keep adding more.

It all runs on one Claude Max plan, on my own PC, and I control it from my phone.

**Running the business**

| What I run | Guide |
|---|---|
| Morning brief at 5:30 AM: reads my inbox, messages and Claude chats (read only), ranks the day, puts priorities on my calendar | [01_morning_brief](systems/01_morning_brief.md) |
| Finance log book and customer tracker my staff fill in, no bank connection, nightly money report (Google Sheet, or a private app with staff logins like mine) | [02_finance_logbook](systems/02_finance_logbook.md) |
| Staff time tracking and payslip drafts | [03_staff_time_tracking](systems/03_staff_time_tracking.md) |
| Unanswered guest messages to staff, and our host reviews of guests (Airbnb) | [04_customer_messages_and_reviews](systems/04_customer_messages_and_reviews.md) |
| Knowledge base check and our Meta AI auto-replies | [05_knowledge_base_check](systems/05_knowledge_base_check.md) |
| Web app helper for our developer | [06_developer_helper](systems/06_developer_helper.md) |
| Business consultant: one file with our real numbers, so advice is based on actual figures | [16_business_consultant](systems/16_business_consultant.md) |
| Run everything from my phone with Remote Control, with overnight checks | [17_run_from_your_phone](systems/17_run_from_your_phone.md) |

**Growing the business**

| What I run | Guide |
|---|---|
| Follow-ups to hosts who signed up but didn't finish their account, listing or verification | [07_customer_followups](systems/07_customer_followups.md) |
| Investor research and personal email drafts; I review every one | [08_investor_outreach](systems/08_investor_outreach.md) |
| Creator outreach: find, vet, message, follow up, track replies | [09_creator_outreach](systems/09_creator_outreach.md) |
| Ads helper: ad drafts in Ads Manager and results checks; I publish | [14_ads_helper](systems/14_ads_helper.md) |

**Content**

| What I run | Guide |
|---|---|
| Content 4x: Claude copies the format of our own viral posts; our page went from about 5 to about 20 posts a day | [10_content_4x](systems/10_content_4x.md) |
| Daily posts and posters on my profile and my AI tips page, plus original posts in Facebook groups | [11_daily_posts_and_groups](systems/11_daily_posts_and_groups.md) |
| Content hub review board for the next 7 days, and nightly analytics | [12_content_hub_and_analytics](systems/12_content_hub_and_analytics.md) |
| Video editing: I upload raw video to Google Drive, Claude edits it | [13_video_editing](systems/13_video_editing.md) |

**Side hustle**

| What I run | Guide |
|---|---|
| Etsy: builds new template products as drafts, schedules Pinterest pins, weekly stats | [15_online_shop_builder](systems/15_online_shop_builder.md) |

Your business is different from mine, so Claude doesn't stop at this list. It maps where your own time goes and can build any repeating task from the 8 building blocks in `blocks/`.

## What else is inside

- **The setup flow** (`SETUP.md`): Claude interviews you, maps your work, recommends what to automate first, connects only the apps it needs, builds and tests each automation with you.
- **8 building blocks** (`blocks/`) every automation is made from: daily brief, tracking and reports, draft and approve, create and schedule, watch and alert, process files, outreach, FAQ replies.
- **3 quick ready-made automations** (`bonus/`): nightly money check, inquiry follow-ups, review replies, plus the video editor setup.
- **The tools, plugins and repos I use** ([TOOLS.md](TOOLS.md)): Claude in Chrome, connectors, context-mode, claude-mem, GSD, free247editor, VectCutAPI and more, with what each one helps with.
- **Safety rules and a built-in support desk** (`safety_rules.md`, `SUPPORT.md`, `HELP.md`).

## How to use it

1. **Get Claude.** Download the Claude desktop app at claude.ai/download (Windows or Mac). A paid plan is needed: Pro to start, Max if you want many automations or video editing.
2. **Download this repo.** Click the green **Code** button, then **Download ZIP**, and unzip it in your Documents.
3. **Open the folder in Claude.** In the Claude app, open the **Code** tab, choose **Local**, and pick the unzipped folder.
4. **Type: set me up**

Claude asks your language, interviews you about your business, connects only the apps it needs, and builds and tests each automation with you. Every automation starts in report or draft mode, so nothing is sent or posted without your OK. You can later let a routine task send on its own, but only if you ask, and only after it has run cleanly with your approval many times. Claude never pays, buys or moves money.

## AI video editor (free)

The video editor I use is **free247editor**, free open-source software by rieCodes (MIT license). It isn't mine and isn't copied here. See [video-editor](video-editor/README.md) for how to set it up with Claude.

## Rules

- Free to use and share under [CC BY-NC 4.0](LICENSE): credit Jhosua, and no commercial use (don't sell this kit or put it in a paid course). See also [TERMS.md](TERMS.md).
- No human support. Tell Claude "something's wrong" and it troubleshoots with you.
- Claude is a product of Anthropic. This kit isn't made or endorsed by Anthropic.

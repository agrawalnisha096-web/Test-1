# Reddit Developer Platform (Devvit): interactive posts and games

*Market study: mini games / mini apps inside larger platforms. Researched 2026-12-03.*

**Confidence labels.** **Verified** means read directly on a primary source (Reddit's developer site or blog, or the official Devpost hackathon page). **Reported** means it comes from press, a third party, or a developer write-up, or it was seen only in a search snippet of an official page I couldn't open. **Unverified** means it's my inference or a weak or conflicting source.

**Access caveat.** reddit.com and Reddit's help center (support.reddithelp.com) returned 403 or Cloudflare challenges from this environment. As a result:

- I couldn't read r/Devvit threads or the Developer Funds terms pages directly. Terms figures below come from search snippets of the official pages and are marked Reported.
- I deliberately didn't use third-party Reddit mirrors (redlib/libreddit) or the unofficial `trycloudflare.com` copy of the docs as sources.
- The web-search budget ran out before the last few planned searches (Gold pack pricing, developer complaint threads, per-game player counts).

---

## Summary

- **What it is.** Devvit is Reddit's developer platform for apps and games that run *inside* posts ("interactive posts"), in the feed and full-screen. Since 2025 the default stack is **Devvit Web**: a standard web client (React, Phaser, Three.js) plus a serverless Node backend with Redis, all hosted free by Reddit. In 2026 Reddit added quickstarts for Unity and GameMaker. [Verified]
- **Scale.** Reddit's platform is large: 110.4M daily active uniques in Q2 2025 [Reported, earnings release via search], and 130M+ daily users per a 2026 agency guide [Reported]. Game-level numbers are scarce and mostly self-reported through Reddit's own blog:
  - **Honk:** 300K+ subscribers [Verified]
  - **Pixelary:** 65K+ subscribers [Verified]
  - **Riddonkulous:** 30K+ subscribers, 10M+ views and 8,000+ user riddles in its first 30 days [Verified]
  - **Soul Thieves:** 5,000+ players on its peak day [Reported]
- **Money.** There are three channels:
  - **Reddit Developer Funds**, an engagement-milestone bonus program. It paid out more than **$163K in November 2025** and allowed **up to $167,500 per app** [Verified]. It has been restructured for **H2 2026**, with the entry bar raised to roughly **5,000 daily qualified engagers** [Reported].
  - **In-app purchases priced in Reddit Gold.** Products range from 5 to 2,500 gold, about $0.10 to $50 [Reported].
  - **Hackathons.** There are several a year at $35K–$49K each. The current one is the "Game of the Day" hackathon: $35K, deadline Dec 8 2026, 3,995 participants [Verified].
- **What wins.** The winners are:
  - **UGC flywheels**, where each player creation becomes a new post (Pixelary, Honk's level builder, Riddonkulous, Sword & Supper missions)
  - **daily puzzles** (Hexaword, Syllo, Pocket Grids, Hot and Cold)
  - **asynchronous "build for N players" designs**, which don't need players online at the same time

  Reddit itself flags space shooters, clones, simple platformers, collaborative storytelling and trivia as **oversaturated** [Verified].
- **Biggest risks.** Reddit controls the program and is changing it in ways that work against developers:
  - Fund terms are rewritten every half-year, and H2 2026 raised the bar.
  - Every release goes through manual app review.
  - Linking off-platform and cross-promotion are banned.
  - Logged-out traffic doesn't count toward funds.
  - There's no ads SDK.
  - Discoverability depends on Reddit's feed algorithm and on featuring.

---

## 1. What it is, launch and status, discovery

**Platform**

- Devvit is Reddit's developer platform for "interactive, cross-platform games and apps that run natively on Reddit". Its pitch to developers covers earning through Reddit Gold payments and Developer Funds, reaching Reddit's audience, and free hosting. [Verified: developers.reddit.com/docs/introduction/intro-games]
- **Devvit Web** is the current model [Verified: Devvit Web overview]:
  - The client is a standard web app in a webview.
  - Server endpoints use Express, Hono or Koa on a Reddit-hosted serverless Node.
  - Config lives in `devvit.json`.
  - SDKs are `@devvit/client` and `@devvit/server`.
  - Capabilities include Redis, the Reddit API, realtime, a scheduler, notifications, payments and HTTP fetch (with an allowlist).
- The older **Blocks** UI system still exists. Blocks render inline without a tap but are limited: no sound, no 3D, no full-screen. [Reported: dev.to/room_js, Nov 2025]
- **Timeline:**
  - Pixelary, the first notable game, launched November 2023. [Verified: Pixelary blog]
  - The developer beta grew to "over 2,000 developers… in 31,000+ communities" by May 2025. [Verified: Welcome blog post, 9 May 2025]
  - The docs are at version 0.15 as of December 2026, so the platform is still pre-1.0. [Verified: docs header]
  - An agency guide notes 0.14.1 shipped on Aug 17 2026 and that 0.13 added push notifications. [Reported: Karmium]

**How users discover and play**

- **The feed:** Games appear as posts in the Home and Popular feeds and in subreddit feeds. Reddit says launching "signals to Reddit's algorithmic feeds that it is ready for broader distribution", and that engagement ("clicks, dwell time, and voting") determines organic reach. [Verified: Launch Guide]
- **Games on Reddit hub:**
  - On mobile, the left (three-line) menu has a "Games on Reddit" section where users can browse and search games. On desktop, games are listed in the sidebar.
  - A **Games Launchpad** supports full-screen play.
  - The article listed seven genres (Puzzle, Word, Arcade, Simulation, Action, Card, Board) and named Syllo, One Line, Pixelary and Froggy Flight as popular picks.
  - [Reported: GamingonPhone, 10 Oct 2025]
- **Community hubs:** r/GamesOnReddit is the official games community, linked in the docs footer. Developers cross-post games there with the Feedback flair. r/RedditGames also exists. [Verified: Launch Guide; Reported: GamingonPhone]
- **The game's own subreddit:** Every game needs a dedicated, non-test subreddit (for example r/Pixelary). Players subscribe to that subreddit to follow the game. [Verified: Launch Guide]
- **Featuring:** Polished apps can apply for "Reddit featuring", which means on-platform promotion and distribution support. Hackathon winners are funnelled into the Reddit Featuring Program. [Verified: Launch Guide; Reported: Phaser hackathon post]
- **Logged-out users** arrive through SEO and shared links. Reddit recommends making games playable without logging in, then prompting login at moments like subscribing or saving progress. [Verified: "Building for Logged Out Players"]

## 2. Audience size and engagement

| Metric | Figure | Label / source |
|---|---|---|
| Reddit daily active uniques | 110.4M (Q2 2025, +21% YoY); 108.1M (Q1 2025) | Reported (Reddit earnings releases, seen in search results) |
| Reddit daily users | "over 130 million" (2026) | Reported (Karmium, Aug 2026) |
| Reddit monthly users | "500 million" | Reported (Phaser news, May 2026) |
| Devvit developers / communities | 2,000+ developers, 31,000+ communities (May 2025) | Verified (Devvit blog) |
| r/Devvit size | ~14,000 members | Reported (reddapi.dev aggregator) |
| Honk subscribers | 300,000+ (Oct 2025) | Verified (Devvit blog) |
| Pixelary subscribers | 65,000+ (Jul 2025) | Verified (Devvit blog) |
| Riddonkulous | 33K+ subs (Jun 2025); first 30 days: 30K+ subs, "tens of thousands of active players", 10M+ views, 8,000+ community riddles | Verified (Devvit blog case study) |
| Soul Thieves (hackathon winner) | 1,100+ players, 770 towers built, 5,000+ players on peak day | Reported (Phaser news, May 2026) |
| Critical State | "thousands of players" | Reported (Outlook Respawn, Jul 2026) |
| Developer Funds payouts | More than $163,000 in qualified rewards in Nov 2025, over twice October's | Verified (Devvit blog, 18 Dec 2025) |
| Hackathon entries | Games with a Hook (Jul 2026): 3,071 registrants, 700+ games submitted (a record); Game of the Day (Dec 2026): 3,995 participants | Reported (Phaser) / Verified (Devpost) |

**Not found:**

- total Games-on-Reddit DAU or MAU
- Games-tab traffic
- per-title DAU for Sword & Supper, Syllo, Hot and Cold or Pocket Grids
- total developer earnings to date

Reddit hasn't published aggregate game engagement anywhere I could reach. Subscriber counts are a proxy and overstate active players.

## 3. Developer access, SDK and rules

**Getting in.** Anyone with a Reddit account can start: `npm create devvit` or the templates at developers.reddit.com/new, then playtest in a small subreddit (playtest subreddits must have fewer than 200 subscribers, per Karmium [Reported]). No application is needed to build and playtest. [Verified: Devvit Rules]

**Stack** [Verified unless noted]:

- **Engines and frameworks:** React, Phaser and Three.js templates. Separate quickstarts exist for **Unity** and **GameMaker**, and the 2026 hackathon also names Godot. Studios bring other engines: HG POINT uses **Defold**.
- **Server limits:**
  - Max request time is 30s, max payload 4MB, max response 10MB.
  - The server is serverless, with no long-running processes.
  - **No websockets or streaming.** Use Devvit realtime and Redis instead.
  - No `fs` or native packages.
  - The client can't make external requests; only the server can fetch.
  - localStorage is wiped on every app update, so persist state in Redis.
- **Data:** Redis per app. Apps can't read each other's Redis ("the post is the meeting point"). [Reported: dev.to/seolith]
- **Other capabilities:** analytics, a scheduler, triggers, realtime, notifications, media uploads, blob storage and payments.

**Review and approval** [Verified: Devvit Rules, Launch Guide]:

- **Review is required:**
  - Approval is needed to publish beyond playtest, and to unlock premium features: payments, HTTP fetch and LLMs.
  - **Every version needs a fresh review.** Minor updates get a "streamlined" review.
  - Reddit targets 1–2 business days for updates. The rules page says new apps take "approximately one week".
  - Reviews pause over holidays, and Reddit may use third-party LLMs in review.
- **README required.** A README.md written for non-developers must be included, or the app is rejected.
- **Game launch checklist:**
  - Works on mobile and web.
  - Has a custom first screen.
  - **No inline scrolling inside the webview.**
  - Has a dedicated non-test subreddit.
  - Is understandable immediately.
- **Hard rules:**
  - **No linking out** to external apps or full versions, no off-Reddit sign-up, no "buy me a coffee".
  - No clones or copycat apps, and no third-party IP without permission.
  - No Reddit IP (Snoo, "Reddit" in the name) without written approval.
  - Nothing aimed at under-13s.
  - No gambling, crypto or real-money-exchangeable assets.
  - Nothing may be "limited… behind a paywall" in a deceptive way.
  - **Posting, commenting or subscribing can't be required for progress**, and can't be merged into gameplay actions.
  - Deletion propagation is mandatory: content and user IDs must be purged when a post or account is deleted.
  - Only **Gemini and OpenAI** are approved LLMs. Self-hosted models aren't allowed.
- **Visibility:** Published games are *unlisted* by default, which is fine for games that live in their own subreddit. "Public Limited" mode, which allows up to 100 allowlisted subreddits, is opt-in.

## 4. Monetization

### 4a. Reddit Developer Funds (engagement bonuses paid by Reddit)

| Version | Window | Structure | Label |
|---|---|---|---|
| Original | announced Jun 2024, expanded Oct 2024 | Milestone payouts | Reported (search snippets of r/Devvit titles) |
| 2025 | Apr 1 – Dec 31, 2025 | Tiers based on **Daily Qualified Engagers (DQE)**, measured on a rolling 7-day average. The engager tiers started at 500 DQE for $500, and the top tiers were 50K DQE → $10K, 250K → $25K and 1M → $75K, adding up to **$116,500 per app**, up to $349,500 per developer (3 apps). There were also separate one-time **Qualified Install** tiers (for example 250 installs → $1,000), aimed mainly at mod tools. | Verified ($116,500 and $349,500 caps: Devvit blog May 2025); Reported (tier table from snippets) |
| Late 2025 | – | Raised to "up to **$167,500 per app**". "Monetization can start once your creation hits just 500 qualified daily players maintained for seven days." | Verified (Devvit blog, Dec 2025) |
| H1 2026 | Jan – Jun 2026, extended to Jul 31 2026 | Snippets show 500 DQE → $500, 1,000 → $1,000, 10,000 → $5,000, and a top tier of 100,000 DQE adding up to $67,000. DQE means a unique **logged-in** user engaging with the app in a community with at least 200 members, on content eligible for monetization. Max 3 apps per developer. Each tier pays once. | Reported (official help-center page seen via search snippets only) |
| **H2 2026 (current)** | Jul/Aug – Dec 2026 | "Any app with greater than **5,000 DQE** is eligible to submit for the recurring payouts program." Tier 1 at 5,000 DQE pays **$4,000**. There's a per-engager formula for 5,000–49,999 DQE, and apps with 50K–1M DQE are **paid monthly** based on the previous month's average. Apps that reached tier 3+ in the previous program can't get the one-time DQE payout. Reddit-funded apps are excluded. | Reported (snippets of the official terms; the tier table was garbled, so check the exact math) |

The design shifted in 2026. The old program paid one-time bonuses at a low bar (500 DQE). The current one pays **recurring monthly payouts to apps that are already big**, at a 10× higher entry bar. That helps hits and hurts the long tail. *[Unverified interpretation]*

**Logged-out traffic doesn't count** toward qualified engagement. [Verified: logged-out guide]

The Nov 2025 payout post listed about 70 earning apps. **Most were mod tools** (Bot Bouncer, Modmail Automator, Spam Nuke…). Games among them included Hexaword, Ninigrams, Quiz Planet, Spottit, Word Herd, Pocket Grids, Harvest Match, Duel Take, Find the Sniper, GeoTap, One Chess App and Nuzzle-The-Puzzle. [Verified]

### 4b. In-app purchases (Reddit Gold)

- Developers set prices in **Reddit Gold**, and an equal amount of gold accrues to the developer's account. Purchases can't be deceptive or paywall core function. [Verified: Payments docs]
- **Requirements:**
  - The developer must verify eligibility and accept the Earn Terms. Earners must be 18+ and not sanctioned.
  - Products must be reviewed.
  - The app needs its own terms of service and privacy policy.
- **Built-in plumbing:**
  - A refund endpoint is available.
  - A "Get Payments Help" menu item is added automatically.
  - There's a "Support this App" tip-jar product. r/BirbGame's "Birb Club" grants flair.
- **Price range:** from 5 gold (about $0.10) to 2,500 gold (about $50). [Reported: Karmium]
- **Payout rate:** Developers earn **$0.01 per 1 gold** used on their goods, with a minimum payout of **$10**. [Reported: snippet of the help-center "Developer Program" page]
  - *Not confirmed:* the price users pay per gold. So **Reddit's effective take rate is unknown**.
- The rules page still says Reddit is "piloting Devvit Payments with a small number of developers". [Verified] Meanwhile, case studies show Sword & Supper, Riddonkulous, Honk and HG POINT using it in production.
- **Monetization norm.** Successful games sell *communal or cosmetic* items rather than pay-to-win:
  - Sword & Supper premium maps create missions everyone can play.
  - Riddonkulous credits unlock a hint *for everyone*.
  - Honk sells cosmetics only.
  - [Verified: Devvit blog]
- **No ads.** There's no ad SDK, and off-platform payment is banned. [Verified: rules; Reported: Karmium]

### 4c. Hackathons (recurring cash)

| Hackathon | Dates | Pool | Notes | Label |
|---|---|---|---|---|
| Games & Puzzles | late 2024 – Jan 2025 | – | Word, puzzle and tabletop categories, plus a UGC award | Verified (blog) |
| World's Largest Hackathon (Bolt) "Silly Sh!t Challenge" | mid 2025 | Part of $1M+ Bolt pool | Skyboard won | Verified (blog) |
| Fun & Games with Devvit Web | Aug – Sep 17 2025 | $49K+ | Best UGC: Oneline; Best Daily: Hexaword | Verified (blog) |
| Reddit Daily Games Hackathon 2026 (spring) | ~Apr – May 2026 | $40K | Soul Thieves won the $15K top prize | Reported (Phaser) |
| Games with a Hook (Reddit × Phaser) | Jun 17 – Jul 15 2026 | $40K | Prizes for best hook ($15K), Phaser, retention and user contributions. 700+ submissions, 14 winners. | Reported (Phaser) |
| **Game of the Day** | Nov 11 – **Dec 8 2026** | **$35K** | Best Daily Game $15K, Best *Ported* Daily Game $6K (bring your own IP), 10 × $1K honourable mentions. 3,995 participants. | Verified (Devpost) |

Hackathon winners feed into the Developer Funds and Featuring programs. **Hexaword**, which won Best Daily Game in Oct 2025, was on the Nov 2025 payout list. [Verified]

There was also a separate $1M **App Migration Program** for moving tools from the Data API to Devvit. It covers mod tools, not games. [Reported: Karmium]

## 5. Top and notable games; what wins and what's saturated

**Notable titles:**

- **Pixelary:** Reddit-built draw-and-guess game. It's open source.
- **Honk:** a Flappy-style goose game with a level builder. It went from hackathon winner to 300K subscribers.
- **Riddonkulous:** user-generated riddles, built by Hammertime.
- **Sword & Supper:** an idle RPG from Cabbage Systems in Tokyo. Each mission is a user-created post.
- **Path of Baa: Flocklands:** a co-op sheep survival game from Hammertime, in 2026.
- **Piece of Cake** (merge) and **Auto Forge** (idle RPG): from HG POINT, a studio porting from Poki, CrazyGames and FB Instant.
- **Other titles:**
  - **LETTERSET**, **BubbleShooterPro** (Softgames), **Slingblade** (Fermenter Games) and **LeftForLoot**, which are on Reddit's App Showcase
  - **Syllo**, **Hot and Cold**, **Color Puzzle** and **Pocket Grids** (daily games cited by Reddit)
  - **Skyboard** (a collaborative city builder), **Froggy Flight**, **Critical State**, **Soul Thieves**, **Ducky Dash** and **Karma Crunch**
- **r/Field:** Reddit's April Fools 2025 massively multiplayer experience.

[Verified: Devvit blog, App Showcase, Devpost; Reported: Phaser, GamingonPhone, Outlook]

**Patterns that win** (Reddit's own guidance plus the case studies):

1. **A UGC content flywheel: every play creates a post.** "Apps that lead to more posts are the ones that win" (Marcus Wood, Reddit staff engineer). "Posts on Reddit fade away from the feed after a few days… [the game] needs to continuously produce content" (Knut Synstad, Pixelary). [Verified]
2. **Daily, bite-sized loops** with streaks, a result card, and a comment or subscribe prompt. This is the explicit theme of the Dec 2026 hackathon. [Verified]
3. **Asynchronous "build for N players" design.** No one needs to be online at the same time. [Verified: Pixelary]
4. **A distinctive first screen** that changes with each post, so it doesn't read as a repost. Combine it with one-tap play and a mobile-first layout: 44px tap targets, controls in the thumb zone. [Verified]
5. **Communal monetization**, where purchases benefit everyone. [Verified]
6. **Persistent progression across posts**, like Sword & Supper's character carrying from mission to mission. [Verified]

**Oversaturated, per Reddit** [Verified: Game of the Day Devpost]: "space shooters, clone apps of popular games, simple platformers, collaborative storytelling apps, and trivia apps". Also penalized:

- "AI slop" UIs
- games that are literally *about* Reddit, karma or Snoo

## 6. Real developer posts and write-ups

I couldn't read r/Devvit threads directly (reddit.com was blocked). The examples below are developer statements from Reddit's developer blog interviews, Phaser news interviews, and developers' own posts on DEV and other sites. Interviews on Reddit's blog are curated, so they skew positive.

1. **Johnny (u/thejohnnyr), Honk.** Devvit blog interview, Oct 10 2025: https://developers.reddit.com/docs/blog/honk
   - **Path:** He won a hackathon with *Chook*, then built Honk over a weekend.
   - **Numbers:** 300K+ subscribers.
   - **Growth lesson:** "once I added the level builder, things really took off. People immediately started creating a new level every minute… That fresh content kept pulling in new users through Reddit's feed algorithm."
   - **Business model:** free to play, with paid cosmetics only.
   - **Verdict:** "Compared to past projects that went undiscovered, Reddit is magnitudes better."
2. **Hammertime e.U. (u/hammertimestudio), Riddonkulous.** Devvit blog case study, Jun 17 2025: https://developers.reddit.com/docs/blog/riddonkulous
   - **First 30 days:** 30K+ subscribers, 10M+ views, 8,000+ riddles.
   - **Background:** a solo developer who previously built on Twitch, Discord and Telegram.
   - **Lessons:**
     - "Invest early in AutoMod and mod tools."
     - "Optimize for the home feed. Make it fast, engaging, and playable in one tap."
     - Run community events (Raids) using realtime.
     - Use payments for communal hints.
   - **Pain points:** Blocks styling, and cross-platform responsiveness.
3. **Patrick, Hammertime, Path of Baa: Flocklands.** Phaser interview, Jun 18 2026: https://phaser.io/news/2026/06/path-of-baa-flocklands-cooperative-sheep-game-for-reddit-built-with-phaser
   - **Background:** full-time solo developer for about 3 years. His first Reddit game was a Flappy clone in 2024, and Riddonkulous "went viral" in 2025.
   - **Quotes:** "Phaser allowed me to deliver the game directly inline in the Reddit home feed". "If you have something great to show, show it."
   - **Advice:** build in public, and ask the admins to feature you.
4. **Cabbage Systems (Tokyo), Sword & Supper.** Devvit blog, Aug 11 2025: https://developers.reddit.com/docs/blog/sword-and-supper. Also Phaser spotlight, Oct 8 2025.
   - **Stack:** React, Phaser and Devvit, with GitHub CI and a private QA subreddit.
   - **Launch:** a closed beta of "a few hundred players" seeded an early-access subreddit. "Once post discovery turned on, new users started streaming in and found an already active community."
   - **Monetization:** Payments API, "Generosity is a deep part of the Reddit ethos."
   - **Gap:** no player or revenue numbers were disclosed.
5. **HG POINT (Vlad Kuligin), Piece of Cake and Auto Forge.** Devvit blog, Nov 23 2026: https://developers.reddit.com/docs/blog/2026/11/23/hg-point
   - **Background:** an HTML5 studio already on Facebook Instant Games, MSN, CrazyGames and Poki, building in Defold.
   - **Reach:** "Reddit has helped us reach players beyond our existing audiences."
   - **Retention mechanic:** players earn in-game resources for posting.
   - **Pain point:** their client–server traffic "brought them up against Devvit's limits."
   - **Monetization:** in-app purchases have given them "confidence to keep investing and bring additional games."
   - **Gap:** no numbers were disclosed.
6. **Knut Synstad (Reddit design lead), Pixelary.** Devvit blog, Jul 15 2025: https://developers.reddit.com/docs/blog/pixelary
   - **Numbers:** 65K+ subscribers.
   - **Lessons:** content flywheel, a distinctive first screen, focused calls to action, build for N players, accountability through usernames.
   - **Scaling pain:** a single-object data model, and slow legacy APIs for international users that "led to slow load times and increased unsubscribe rates."
7. **Levasho (u/Mean-Lavishness-1648), Soul Thieves.** Phaser, May 26 2026: https://phaser.io/news/2026/05/reddit-hackathon-winner-phaser-game
   - **Background:** a first-ever game, built in 27 days. It won the $15K top prize.
   - **Numbers:** 1,100+ players, 770 towers, 5,000+ players on the peak day.
   - **Quotes:** "by going with Devvit you skip the hardest part of game dev, distribution." "if you're only making a game to grab a hackathon prize, it's gonna be rough."
8. **Lith (@seolith), six games on r/PlayQuickGames.** DEV, Sep 13 2026: https://dev.to/seolith/building-games-on-reddit-the-complete-guide-for-would-be-developers-1g4l
   - **Output:** 3 arcade games and 3 daily puzzles, live about 3 weeks after the first line of code.
   - **Traction:** "first organic players arrived within 24 hours… purely from posts appearing in one small community's feed".
   - **Gaps:** no player or payout figures disclosed.
   - **Gotchas:**
     - App names are permanent and globally unique.
     - Install triggers re-fire on every upgrade.
     - The scheduler can double-fire during deploys.
     - Apps can't share Redis.
     - Daily loops retain better than arcade games.
9. **JavaScript Room (room_js), Devvit starter.** DEV, Nov 8 2025: https://dev.to/room_js/building-reddit-game-with-devvit-and-typescript-starter-included-3kcp
   - **On Blocks:** "very much limited and not an option for large/complex apps."
   - **On the ecosystem:** "it looks like it's still early to enter the ecosystem", though the author also calls it undervalued.
   - The post also includes a Blocks vs Devvit Web comparison.

**Signals across these posts:**

- Distribution is the main draw.
- UGC and daily loops drive growth.
- Developers rarely publish revenue.
- The successful games come from indie studios that work across several platforms (Hammertime, Cabbage, HG POINT, Softgames, Fermenter), not from hobbyists alone.

## 7. Marketing and distribution tactics that worked

- **Make the game generate posts** (UGC levels, missions, drawings, riddles). Each post is a new feed impression. This is the most frequently cited growth driver: Honk, Pixelary, Sword & Supper, Riddonkulous. [Verified]
- **Run a phased launch:** closed beta subreddit (a few hundred players), then an early-access subreddit, then full discovery once the community is already active. [Verified: Cabbage]
- **Treat the dedicated subreddit as home base:**
  - Pin an explainer.
  - Add flair for bugs, UGC and events.
  - Post devnotes and megathreads.
  - Respond seriously to all feedback.

  [Verified: Riddonkulous, Community Engagement Playbook]
- **Prompt subscribing after the "aha" moment**, such as finishing a level. Don't spam auto-progress comments. Gating progress on posting or subscribing is banned. [Verified: mobile-first blog, rules]
- **Partner with moderators** [Verified: Community Engagement Playbook]:
  - Message mods before a first post in another community.
  - Contact at most 3–5 communities a day, with no copy-paste pitches.
  - Offer optional play sessions or game nights.
- **Use the feedback channels:** cross-post to r/GamesOnReddit (Feedback flair) and Feedback Friday on r/Devvit, and use the Discord. [Verified]
- **Get featured.** Apply for Reddit featuring, or win or place in a hackathon (Honk and Hexaword both did). The Reddit team "helped with promotion" for Honk. [Verified]
- **Use Reddit-native hooks:** flair rewards, snoovatars, comment integration, live leaderboards, and community-wide events like Riddonkulous raids. [Verified]
- **Capture logged-out traffic.** Make the game playable without login, and prompt sign-up at subscribe or save moments. [Verified]
- **Reward posting in-game**, as HG POINT does with resources for posts, while staying within the rule against requiring it. [Verified]

## 8. Gaps and opportunities

1. **Ported casual and midcore games with real live-ops:**
   - Reddit is now actively courting studios: a "Best Ported Daily Game" prize, Unity and GameMaker quickstarts, and the HG POINT and Softgames case studies.
   - Merge, idle, bubble-shooter and solitaire games with IAP fit, and competition from professional studios is still thin.
   - Constraint: no linking out to your other platforms.
2. **Persistent, community-scale and asynchronous multiplayer:**
   - Subreddit-vs-subreddit games, shared villages (Hearthvale), raids, world bosses, and co-op survival (Path of Baa) are newer and less crowded than daily puzzles.
   - Realtime and Redis support this, and Reddit explicitly rewards it ("Be brave and think of massive multiplayer").
3. **Interest-community-native games:**
   - Reddit's playbook stresses relevance to specific communities: sports, finance trivia (watch the gambling rules), TV fandoms, hobby niches.
   - Most games still live in their own subreddit instead of being installed in *existing* large communities. Mod-installed games are underexploited.
   - *[Inference from the playbook and showcase]*
4. **Logged-out and SEO acquisition funnels:**
   - These are newly documented. Few games are optimised to turn search or shared-link visitors into subscribers. Logged-out plays don't earn Developer Funds, so the conversion step is where the money is.
5. **Push notifications** are a new capability (v0.13, 2026), useful for daily-streak retention. Probably underused so far. [Unverified]
6. **AI features done tastefully:** approved Gemini and OpenAI LLMs via fetch, for example dynamic riddles or a game master. Reddit penalises obvious "AI slop" UIs.

**Common complaints and friction** [Verified docs / Reported posts]:

- Every release needs review; new apps take about a week, with holiday pauses.
- No websockets.
- 30s request and 4MB payload limits.
- localStorage is wiped on update.
- Production installs need manual version updates for payments apps.
- Blocks are limited.
- Server traffic limits hit studios with chatty clients (HG POINT).
- Slow legacy APIs for international users (Pixelary).
- Rapid version churn removes APIs (Karmium).
- **Fund rules change every half-year.**

## 9. Risks

- **Platform and policy control:**
  - Reddit can reject, limit reach, re-review, or remove apps at its discretion, and rules "may evolve".
  - Payments are formally still a "pilot".
  - Reddit-funded apps compete in the same feed (Pixelary, r/Field).
- **Payout volatility:**
  - Developer Funds are a *temporary* program: 2025, then H1 2026 (extended a month), then H2 2026.
  - The cap and tiers changed several times ($116.5K → $167.5K → the H2 2026 recurring model).
  - The entry bar rose from 500 to 5,000 DQE.
  - Each tier pays once, with a maximum of 3 apps per developer (H1).
  - There's no published commitment beyond Dec 2026. [Reported/Verified as noted above]
- **Thin direct monetization:**
  - There are no ads.
  - IAP runs through Gold at a $0.01/gold payout, a $10 minimum, and an unknown take rate.
  - Off-platform upsell is banned, so a Reddit game can't funnel players to your Steam or mobile version.
- **Discoverability depends on Reddit's algorithm:**
  - Posts decay after a few days.
  - Reach depends on engagement signals and on featuring decisions that Reddit controls.
  - The Games hub is buried in the left menu on mobile.
  - Logged-out reach doesn't count toward funds.
- **Technical lock-in:**
  - Redis-only data.
  - Reddit-hosted serverless backend.
  - App names are permanent.
  - Pre-1.0 SDK (v0.15) with breaking changes.
- **Compliance load:**
  - Deletion propagation for posts and accounts.
  - A terms of service and privacy policy are required for payments and fetch.
  - No under-13 targeting.
  - LLM restrictions.
  - No training on Reddit data.
- **Community backlash risk.** Redditors punish spammy promotion and disguised brand apps (Karmium), and the playbook warns against mass outreach.

**Data not found:**

- Reddit's official Games DAU or MAU
- the user price of Gold packs, and so the effective revenue share
- the exact H2 2026 payout formula
- total Developer Funds paid to date
- revenue figures from any game
- per-title DAU for top daily games
- Games-tab placement rules

Getting these needs direct access to reddit.com and support.reddithelp.com, or to r/Devvit posts.

---

## Sources

**Primary (Reddit / official)**

- Devvit blog index: https://developers.reddit.com/docs/blog
- Welcome to Reddit's Developer Platform Blog (9 May 2025): https://developers.reddit.com/docs/blog/welcome
- Riddonkulous case study (17 Jun 2025): https://developers.reddit.com/docs/blog/riddonkulous
- Inside Pixelary (15 Jul 2025): https://developers.reddit.com/docs/blog/pixelary
- Skyboard wins Silly Sh!t Challenge (30 Jul 2025): https://developers.reddit.com/docs/blog/skyboard-wins
- Cabbage Systems / Sword & Supper (11 Aug 2025): https://developers.reddit.com/docs/blog/sword-and-supper
- Think Mobile-First (28 Aug 2025): https://developers.reddit.com/docs/blog/mobile-first-development
- $49K hackathon is live (11 Sep 2025): https://developers.reddit.com/docs/blog/hackathon-inspiration
- Devvit Web Hackathon winners (1 Oct 2025): https://developers.reddit.com/docs/blog/fun-and-game-hackathon-winners
- Honk (10 Oct 2025): https://developers.reddit.com/docs/blog/honk
- November payouts (18 Dec 2025): https://developers.reddit.com/docs/blog/2025/12/18/november-payouts
- HG POINT (23 Nov 2026): https://developers.reddit.com/docs/blog/2026/11/23/hg-point
- Games on Reddit intro: https://developers.reddit.com/docs/introduction/intro-games
- App Showcase: https://developers.reddit.com/docs/examples/app-showcase
- Devvit Web overview: https://developers.reddit.com/docs/capabilities/devvit-web/devvit_web_overview
- Launch Guide: https://developers.reddit.com/docs/guides/launch/launch-guide
- Devvit Rules: https://developers.reddit.com/docs/devvit_rules
- Community Engagement Playbook: https://developers.reddit.com/docs/guides/best-practices/community_games
- Building for Logged Out Players: https://developers.reddit.com/docs/guides/logged-out-users
- Payments overview: https://developers.reddit.com/docs/earn-money/payments/payments_overview
- Manage Payments: https://developers.reddit.com/docs/earn-money/payments/payments_manage
- Publish (payments): https://developers.reddit.com/docs/earn-money/payments/payments_publish
- Support This App: https://developers.reddit.com/docs/earn-money/payments/support_this_app
- Reddit Earn Terms: https://redditinc.com/policies/earn-terms
- Reddit Developer Funds H2 2026 Terms (seen via search snippets; page blocked): https://support.reddithelp.com/hc/en-us/articles/50860336905108-Reddit-Developer-Funds-H2-2026-Terms
- Reddit Developer Funds H1 2026 Terms (seen via search snippets): https://support.reddithelp.com/hc/en-us/articles/27958169342996-Reddit-Developer-Funds-H1-2026-Terms
- Developer Program (gold payout rate, seen via search snippet): https://support.reddithelp.com/hc/en-us/articles/30641905617428-Developer-Program
- Game of the Day Hackathon (Devpost): https://redditgameofday2026.devpost.com/
- Reddit Q1 2025 earnings release: https://s203.q4cdn.com/380862485/files/doc_financials/2025/q1/Q1-25-Earnings-Press-Release.pdf
- Reddit Q2 2025 results (Business Wire): https://www.businesswire.com/news/home/20250731005647/en

**Third party / developer posts**

- Phaser: Reddit & Phaser $40K hackathon (Jun 2026): https://phaser.io/news/2026/06/reddit-and-phaser-launch-a-40-000-game-dev-hackathon
- Phaser: Games with a Hook winners (Aug 2026): https://www.phaser.io/news/2026/08/games-with-a-hook-hackathon-phaser-winners
- Phaser: Soul Thieves hackathon winner (May 2026): https://phaser.io/news/2026/05/reddit-hackathon-winner-phaser-game
- Phaser: Path of Baa: Flocklands (Jun 2026): https://phaser.io/news/2026/06/path-of-baa-flocklands-cooperative-sheep-game-for-reddit-built-with-phaser
- Phaser: Cabbage Systems spotlight (Oct 2025): https://phaser.io/news/2025/10/developer-spotlight-cabbage-systems
- Phaser: Devvit Phaser starter template (Aug 2025): https://phaser.io/news/2025/08/devvit-phaser-starter-template
- GamingonPhone: Reddit adds built-in games (10 Oct 2025): https://gamingonphone.com/news/reddit-adds-built-in-games-to-its-mobile-app-and-desktop-with-its-developer-platform
- Outlook Respawn: Critical State and the case for Reddit as a game platform (28 Jul 2026): https://respawn.outlookindia.com/gaming/gaming-originals/critical-state-and-the-case-for-reddit-as-a-game-platform
- Karmium: Devvit Explained (Aug 2026): https://karmium.com/guides/devvit/
- DEV, seolith: Building Games on Reddit (Sep 2026): https://dev.to/seolith/building-games-on-reddit-the-complete-guide-for-would-be-developers-1g4l
- DEV, room_js: Building Reddit game with Devvit and TypeScript (Nov 2025): https://dev.to/room_js/building-reddit-game-with-devvit-and-typescript-starter-included-3kcp
- DEV, Plumbi puzzle game (Dec 2024): https://dev.to/viralne94104639/building-plumbi-a-fun-puzzle-game-with-reddit-devvit-1c41
- reddapi.dev r/devvit insights: https://reddapi.dev/subreddits/devvit/insights
- IndieHackers, Reddit social engine to 6.1K users (403, not read): https://www.indiehackers.com/post/how-i-built-a-reddit-social-engine-to-6-1k-users-with-0-server-costs-fDqkxurWTeXfdyRPVyFD

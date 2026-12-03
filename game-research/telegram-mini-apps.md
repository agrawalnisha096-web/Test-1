# Telegram Mini Apps (TMA) and Telegram Games/Bots: Platform Research

*Research date: 2026-12-03. Labels: **Verified** = primary source (Telegram docs/blog, or the data owner's own report); **Reported** = press or third-party analysis; **Unverified** = vendor marketing, single blog, or figures that conflict across sources. Several vendor sources (ad networks, TON-ecosystem blogs) have a commercial interest; they are flagged.*

## Summary

- **What it is:** HTML5/JS web apps that open inside Telegram from a bot (launch button, `t.me/bot/app` link, inline button). Telegram has 1B+ MAU (Durov, Mar 2025, Reported). The Mini App Store / "Apps" section in Search launched on 31 Jul 2024 (Reported).
- **Boom and bust:** Tap-to-earn (Notcoin, Hamster Kombat, Catizen, X Empire, Major) drove summed TMA MAU to about **1.45B in Sep 2024**. It then fell to **~146–151M by Nov 2025**, a ~90% drop (FindMini, Verified as FindMini's own data). Those MAU are summed across apps, not unique users. Hamster Kombat went from ~300M registrations to ~13M MAU in 2026 (Unverified).
- **Where it is now (late 2025–2026):** Games (~52.7M MAU, -8% MoM) and Crypto (~58.6M) are still the largest categories, but both are shrinking. Tools/Utilities (+12%), Education (+32%) and AI are growing. The top MAU apps in Dec 2026 are AI bots, Stars/gift marketplaces, music and downloaders. Only one pure game sits in the top 20 (topapps.tg).
- **Money:** Digital goods must be sold in **Telegram Stars**. Telegram reconfirmed this to developers in Nov 2026 (Reported). Developers withdraw via Fragment at about **$0.013/Star**, with a 1,000-Star minimum and a 21-day hold, paid in TON (now rebranded **Gram**, Jun 2026). Ads come from in-Telegram networks (Adsgram, RichAds, Monetag, PropellerAds and others). Any on-chain feature must be **TON-only** (since Jan–Feb 2025).
- **New in Dec 2026:** Telegram announced a free "Serverless" cloud for bots and Mini Apps, deployable from @BotFather (Reported, 2 Dec 2026). Bot API is in the 10.x series (10.1 in Jun 2026; 10.4 in Nov 2026 added chat widgets).

---

## 1. What it is, launch, status, geography, discovery

| Item | Detail | Label |
|---|---|---|
| Definition | Web apps (any JS framework) rendered in Telegram's WebView, tied to a bot. A JS SDK (`telegram-web-app.js`) exposes user identity (`initData`), theme, haptics, storage, payments and more. | Verified (core.telegram.org/bots/webapps) |
| History | Bot "Games" platform (HTML5 games via bots) since 2016. "Web Apps" for bots in 2022, renamed Mini Apps. **Mini Apps 2.0** on 17 Nov 2024 added full-screen (portrait/landscape), home-screen shortcuts, geolocation, motion sensors, media sharing, Stars subscriptions, gifts and emoji statuses. | Verified (telegram.org blog) |
| Mini App Store | Launched with the 31 Jul 2024 update, inside the Search tab ("Apps"). It lists popular apps and recently opened ones, and developers can add screenshots and video. Early versions had no categories. Durov said bots that accept Stars get recommended. | Reported (9to5Google, Game World Observer, The Block, kod.ru) |
| Current Bot API | 10.1 (11 Jun 2026) per the docs page. Digital Trends reports 10.4 (9 Nov 2026) added chat widgets, partly on the test server only. | Verified / Reported |
| Launch surfaces | (a) Main Mini App, the "Launch app" button on the bot profile; (b) direct links `t.me/bot/app` or `?startapp`, which work in any chat and can open in compact half-height mode; (c) inline/keyboard buttons; (d) attachment menu, **limited to major advertisers** on the Telegram Ad Platform; (e) home-screen shortcut; (f) Search > Apps / Mini App Store and "Top grossing" rankings. | Verified (docs) |
| Third-party catalogs | FindMini.app (5,100+ apps listed), TON Foundation's Telegram Apps Center, topapps.tg (daily MAU leaderboard), bestapps.tg. | Reported |
| Geography | Tap-to-earn players were concentrated in Iran, Russia, Ukraine and Uzbekistan (Wikipedia on Hamster Kombat). Helika (Q3 2024) says most players are in Europe. Ad volume is highest in Indonesia, Bangladesh, Nigeria and Vietnam. The US and Germany have smaller but more valuable traffic (PropellerAds 2025). | Reported |
| Country blocks | Vietnam blocked Telegram (fraud / "harmful content"), Nepal (Jul 2025), Kenya (25 Jun 2025). | Reported (PropellerAds report) |

## 2. Audience size and engagement

**Platform**
- Telegram: **1B+ MAU** (Durov, March 2025). Reported (The Block). Premium had 15M+ paid subscribers by May 2025 (Reported, secondary).
- Telegram said **500M of its 950M users** interacted with Mini Apps monthly (mid-2024). Reported (Game World Observer, The Block). No updated official Mini App MAU figure was found for 2025 or 2026.
- Telegram's H1 2025 revenue was ~$870M (+65% YoY), with a ~$222M net loss tied to the falling TON price. Reported (FT via Yahoo/KuCoin). Stars revenue is not broken out.

**FindMini.app TMA Sensor, Nov 2025 report** (FindMini's own data. MAU = *sum* across apps, not unique users; ±15% retrospective revisions):
- Summed TMA MAU (millions): **1,447 (peak) → 1,216 → 795/768 → … → 242 → 193 → 193 → 168 → 154 → 146 → 151 → 146 (Nov 2025)**.
- Number of live TMAs: **6,531 (Nov 2025)**, up from 278 in Jun 2024. Growth is now 2–6% per month.
- Categories by MAU, Nov 2025: Crypto & Web3 58.6M (-8%), **Games 52.7M (-8%)**, Telegram Platform 31.1M, Media & Entertainment 28.6M, Tools & Utilities 17.5M (**+12%**), AI Services 16.2M, Business 15.7M, Communication 10.7M (+9%), Education 2.8M (**+32%**).
- Apps per category: Crypto 3,441; **Games 3,214**; Media 944; Telegram Platform 888; Business 683; AI 499.
- Top TMAs by MAU (Nov 2025): TikTok Downloader 4.6M, BotFather 3.5M, GigaChat 3.0M, Random Beast 2.9M, **Hamster Kombat 2.3M (-17%)**, Crypto Bot 2.1M, Tribute 1.6M, xRocket 1.3M, Portals Market 1.2M, **DUCK × MY × DUCK 1.1M**, **Gifts Battle 1.1M (-22%)**, **Trump's Empire 1.0M**, **Rich Dog Game 1.0M (-18%)**.
- Top new TMAs, Nov 2025: Gift Fest (merge game + raffles, 600K), RFL PRO (CS2 tournaments/skins, 691K), BitQuest (413K), Toncast (prediction market, 375K).
- Top grossing (Telegram's official "top grossing" data, 30 Nov 2025): Call of Odin's Chosen, VIRUS BOT, DUCK × MY × DUCK, Gifts Battle, Boinkers, Rolls, Hamster Kombat, Phase, CITY Holder Game, Gift Fest.

**topapps.tg snapshot (build 2 Dec 2026)**, Reported: the top 20 by MAU are led by an AI bot (ChatGPT/Gemini wrapper, 4.7M), a Stars marketplace (4.2M), music, Shazam-style and Tribute apps. The only explicit game is **DUCK × MY × DUCK (~1M)**. Gambling apps (Random Beast 1.2M, WAG 970K) and an 18+ app (Lucid Dreams 1M) also appear.

**Tap-to-earn peak numbers** (all Reported, often from the projects themselves; bot/sybil share is unknown):
- Notcoin: launched Jan 2024; 35M players by May 2024 (Game World Observer).
- Hamster Kombat: 239M users by Jun 2024, ~300M registrations by Aug 2024, 4–5M new users a day at peak. Hamster Kombat itself said **57% of users were excluded from the Season 1 airdrop** (The Defiant). Researchers estimated 30–50% sybil accounts (Unverified).
- X Empire: 52M users in 3 months. Major: 70M users, $10M revenue at listing (Nov 2024), 45M peak MAU. Catizen: 34M installs, 800K paying users, ~$23M revenue (Reported, figures vary).
- Helika Q3 2024: session length rose from 2.8 to 6.7 min; one unnamed game hit a 45% DAU/MAU; BANANA had 10M users / 1.1M DAU (Oct 2024).

**Post-crash (Reported / Unverified)**
- TGStats via BeInCrypto (late 2024): Hamster Kombat lost 3M+ users in one month; Notcoin lost 428K and Catizen 407K.
- TON Adoption blog (2026, affiliate links): Hamster Kombat ~13M MAU (down ~96%), HMSTR ~98% below its ATH, market cap ~$10M. Catizen ~13M MAU (the "only clear mass-scale success", as a multi-mechanic casual game). Blum ~5M, X Empire ~3M, Notcoin 3–5M. Over 90% of the smaller clones (Pixelverse, Yescoin, MemeFi, etc.) are inactive or closed. **Unverified**: no per-figure sources.

## 3. Developer access

- **Getting in:** Create a bot with @BotFather, set the Mini App URL (`/newapp` or the main Mini App setting), and host the web app anywhere over HTTPS. There is **no app-store-style pre-review** for launching. Distribution starts as soon as the link works (Verified docs; Game World Observer, 2025). Store listing and featuring are curated, and the attachment menu is restricted to major advertisers.
- **Stack:** Any web stack. Developer posts show React/Vue/Vite, Phaser/PixiJS, Godot 4 web exports (Godot was "a poor fit for a mobile WebView"), Unity WebGL, Node/Python backends, Cloudflare Workers/D1, and Supabase. Community SDKs include `@telegram-apps/sdk`, TON Connect, and the TG Analytics SDK.
- **Platform APIs:** CloudStorage (1,024 items per user per bot), DeviceStorage (5 MB), SecureStorage (Keychain/Keystore), biometrics, accelerometer/gyroscope, geolocation (opt-in per app), haptics, full-screen, home-screen shortcuts, `shareToStory`/media sharing, file download, Stars invoices and subscriptions (Verified).
- **Rules / limits:**
  - **Blockchain Guidelines:** On-chain features in Mini Apps must use **TON only** through an unmodified TON Connect SDK. No tokens or NFTs on other chains, no promoting other chains' wallets or tokens. Effective 21 Jan 2025 (new projects), 1 Feb 2025 (compliance), 21 Feb 2025 (migrate existing apps). Non-compliance risks losing access for users (Verified, core.telegram.org/bots/blockchain-guidelines). Developers pushed back strongly: "scorched earth", "The Closed Network" (Cointelegraph, Jan 2025).
  - **Payments:** Digital goods and services must be sold in Stars, a rule in place since Jun 2024. In Nov 2026 Telegram re-notified developers that this covers subscriptions, AI-model access and credits/tokens, with VPN bots in "authoritarian countries" exempt (Reported, Meduza 17 Nov 2026).
  - Bot messaging is limited to ~30 msgs/sec (developer post). iOS WebView quirks: sound needs a user gesture, keyboard handling issues. Older Android devices crash on heavy client compute (developer posts).
  - Reports of **iGaming Mini Apps being removed** and apps "disappearing from search" or losing non-TON features (PropellerAds report, Reported).
- **New (Dec 2026):** "Serverless": free hosting, database and storage for bots and Mini Apps, deployed from @BotFather. Reportedly in testing with ~50K people; no GA date (Reported, ForkLog/UNN).

## 4. Monetization

| Channel | Mechanics / numbers | Label |
|---|---|---|
| **Telegram Stars** (IAP, subscriptions, paid media, gifts) | Users buy Stars via Apple/Google IAP (which take ~30%) or @PremiumBot / Fragment. Durov said Telegram's own cut is "under 5%" (kod.ru, Jun 2024). Developers withdraw on **Fragment at ~$0.013/Star**, minimum **1,000 Stars**, **21-day** hold, paid in TON/Gram, then go through an exchange with KYC. Example: 100 Stars may cost a user ~$2.40 but pay the developer ~$1.30. Recurring billing supports 30-day periods only. Stars can also buy Telegram Ads at a discount. | Verified (Telegram blog, Stars ToS) + Reported (Game World Observer, dev.to) |
| **Affiliate programs** (Dec 2024) | Apps set a commission on referred Stars spend. FindMini counted **724 affiliate programs** (Nov 2025). Commissions cluster at 20–29% (148 programs) and 50–59% (152), with 99 programs at 80–89%. Duration is most often 1 month (207) or lifetime (198). | Verified (FindMini data) |
| **TON / Gram payments** | Direct on-chain payments: the developer keeps ~99.5% minus fees, but these can't be used for digital goods on iOS-sensitive flows. Rarely used for small IAP. Toncoin was renamed **Gram (GRAM)** from 1 Jun 2026. | Reported |
| **Telegram Ads rewards** | "Developers are eligible to earn rewards from Telegram Ads in bots and mini apps" (Nov 2024). **No public revenue-share percentage found** for Mini Apps. Channel owners get 50% of channel-ad revenue. | Verified (blog) / Reported |
| **Third-party ad networks** | **Adsgram** (TON-native: rewarded video, interstitial, task ads; launch-era claim of "up to $16 CPM", $100 minimum payout in USDT-TON). **RichAds** (push-style banners ~$0.012–0.025 CPC, rewarded ~$10–12 CPM, interstitial from $1.5 CPM). **Monetag** ("$2–5 CPM" for good games). **PropellerAds** (rewarded interstitial is 60–70% of budget; CTR 20–40%; CPC ~$0.01 in Vietnam, Bangladesh, Indonesia, Nigeria). FindMini scans ad SDKs in 225–297 apps per top network and lists mediation layers **AdSonar** and **GigaPub**. Advertisers in 2025 were mainly iGaming 22%, finance 20%, e-commerce 13%. | Unverified (vendor) |
| **Tokens / airdrops** | The 2024 model: points, then a TGE on CEXs. Most tokens fell 74–98% (NOT, HMSTR, X, MEMEFI). Now considered high-risk and largely discredited as a business model. | Reported |
| **Telegram Gifts / NFT gifts** | Stars-priced collectible gifts are a fast-growing economy. Gift marketplaces (Portals, Stars shops, Mell Gifts) and gift-based games (Gifts Battle, Gift Fest) appear in the top MAU and top-grossing lists. | Verified (FindMini lists) |
| **Funds / grants** | Historical: TON Foundation promotional support for apps that migrated to TON (Jan 2025), the Telegram Gaming Accelerator (Helika), and the Notcoin "Notgames" foundation. **Current 2025–2026 grant amounts not found** (search budget exhausted). | Reported / Unknown |

**Telegram company context:** H1 2025 revenue ~$870M. Premium ~$223M and ads ~$125M in H1 2025 (secondary sources). Roughly a third of revenue came from TON-related exclusivity deals (Reported, FT via secondary sources).

## 5. Top and notable titles; genres that win / are saturated

- **2024 wave:** Notcoin, Hamster Kombat, Catizen, X Empire, Major, Blum, TapSwap, DOGS, MemeFi, Yescoin, Rocky Rabbit, BANANA, Pixelverse.
- **Survivors / current earners (2025–26):** Catizen (casual merge game with Catizen Studio sub-apps), Hamster Kombat (long tail; a 30+ title Game Center by end-2025, Reported), Boinkers, DUCK × MY × DUCK, Call of Odin's Chosen (top grossing #1, Nov 2025), VIRUS BOT, Rolls, Trump's Empire, Rich Dog Game, CITY Holder, Gift Fest, Gifts Battle. Notable: BOMBIE was called the "top-earning game on TON" (The Block, Mar 2025).
- **Genres that win now:** (1) **Gift/collectible economies** tied to Telegram Gifts and Stars (merge + gifts, case openings, gift battles). (2) **Light casual with social hooks**: merge, idle, match-3, block puzzle, daily word games with leaderboards. (3) **Prediction and gambling-adjacent** apps (Toncast, Random Beast, WAG). These are lucrative but carry policy risk. (4) **Esports/skin communities** (RFL PRO).
- **Oversaturated:** Pure tap-to-earn clickers (FindMini lists **1,872** "Tap-to-Earn & Clickers" apps sharing ~11.1M users, ▼2%), farming games (5.0M, ▼9%), "airdrop-points" games, and clone apps. Strategy is shrinking (1.8M, ▼17%).
- **Shift in what users open:** Utilities, AI wrappers, downloaders and music now out-MAU almost every game.

## 6. Real developer and user posts

| # | Who / where | What they built or did | Numbers shared | Lesson (quote) |
|---|---|---|---|---|
| 1 | Dev.to, "I built a paid Telegram bot. Here's what Telegram Stars actually pay" (May 2026) | Subscription bot priced in Stars | 150 Stars/mo nets ~$1.95; 750 Stars nets ~$9.75 (~$0.013/Star); 1,000-Star minimum (~$13); 21-day first withdrawal; no user count | "The question is volume, not unit economics." Set up the Fragment → TON → fiat pipeline early. 30-day billing only. |
| 2 | ComingUp listing, StarLoot maker (29 May 2026) | RNG space-loot exploration game (Node, Postgres, Railway) with Telegram Gifts/NFT rewards | **~200 registered players, ~2,000 Stars total** (≈$26 at withdrawal rate) | "I didn't have enough time and budget to properly promote and scale the game." Distribution, not gameplay, was the bottleneck. Project offered for transfer. |
| 3 | HackerNoon, Pavel AL, "How I built a Web3 game with Godot, React, Node.js and TON" (27 Nov 2026) | Crazy Cash slot game (Godot 4 + React shell + Fastify + TON Connect) | 4 months part-time; ~10 MB web build; RTP tuned to 98–99% | "You can't trust the client with that: its code can be modified." Use server-authoritative logic, `ton_proof` for wallet ownership, and separate deposit/payout wallets. Godot is a poor WebView fit; next time Phaser/PixiJS. |
| 4 | Dev.to, "Building a Telegram poker bot" (poker-tom, May) | Crypto poker Mini App | ~20 testers over 3 days; WebSocket drop debugging took 2 weeks; a $5/mo rake-free subscription beat per-hand rake | "The tech is the table. The chat is the game." A table-announcement bot in the group chat mattered more than features. (Promotes their own SDK.) |
| 5 | Dev.to, kraiwen23, "A daily word game as a Telegram Mini App on Cloudflare's free tier" (Dec 2026) | Ukrainian Wordle-style game, Mini App + reminder bot | $0 hosting; ~900 reminders per cron run; 30 msg/s limit; no player count | "The game logic was the easy part." The hard parts were sharing via inline queries, a fixed time zone for the daily word, unsubscribing users who blocked the bot, and silent reminders. Monetizes by selling a $14 starter kit. |
| 6 | Product Hunt, MrFun, Block Fast Mania (~early 2026) | Block puzzle Mini App with 4 modes and a 20-level battle pass | Built solo in 10 days, mostly AI-written code; 1 upvote, 0 comments | The leaderboard, added on the last day, became the main retention driver through daily friend competition. Shows how little attention a launch gets without distribution. |
| 7 | Habr, dev_hizol (Feb 2026) | Ported Chrome Dino to a Mini App (Node/Telegraf, free BotHost) | 57 min build; 0 RUB cost; 7.8K article views; voted 3 up / 30 down | Sound needs user permission in Telegram; without Web App API calls it isn't full-screen. The community dislikes low-effort ports. |
| 8 | charliemorrison.dev, "Telegram Games in 2026: 18 Bots Retested, 0 Have Mini Apps" (30 Aug 2026), user/tester perspective | Retested 18 game bots from "best Telegram games" lists | 11 of 18 replied; 6 were dead for 5+ weeks; **0 of 18 had a Mini App button**; only 4 allowed 2-player play in an existing chat | "Nothing back means the backend is off, no matter how healthy the profile page looks." Listicles are stale, and in-chat multiplayer is rare. |
| 9 | Vendor case studies (developer clients, Unverified) | RichAds: a tap game earned **$11,589 in 28 days**, ~1M monthly users, reinvesting in UA at 4–6× ROAS. RichAds: a match-3 port got **75K users in a week for $4,823** (CPL $0.06), **$4,733 profit in 2 weeks** (CIS). Monetag: a collection reached 63K users and $25.7K over 8 months (Unverified). | — | Ad-funded UA loops work only if retention keeps impressions high. Vendor-biased. |

*Not found:* Reddit (r/TelegramBots, r/gamedev) and X threads could not be fetched (reddit.com blocked for the fetch tool; search budget exhausted). Hacker News "Show HN" posts were not surfaced.

## 7. Marketing and distribution tactics that worked

1. **Referral loops with two-sided rewards** (Notcoin, Hamster, Gatto). The `startapp` deep-link parameter carries the referrer. Squads/clans made it a team competition (Notcoin squads, Pixelplex). This was the main driver of 2024's 100M+ registrations, but it attracted bot farms.
2. **Channel network effects:** Every big game ran a Telegram channel with millions of subscribers, plus "subscribe to partner channel" tasks. Cross-promo task walls (Hamster Kombat cross-promoted Blum, Catizen, etc.) and task ads (Adsgram) are the internal UA marketplace.
3. **Airdrop expectations:** Very effective for acquisition, destructive for retention after the token launch. Most 2024 titles lost 80–96% of users after their TGE.
4. **Stars affiliate programs:** 724 live programs with commissions up to 80–90%, used to pay channels and other apps per paying user.
5. **Paid UA inside Telegram:** Push-style and rewarded placements in other Mini Apps (RichAds/PropellerAds/Adsgram) at ~$0.01–0.06 per user in Tier-3 and CIS geos. Telegram Ads in channels (Stars-funded at a discount). Ad revenue reinvested into UA ("4–6×" in one vendor case).
6. **Social/viral mechanics:** Leaderboards, daily challenges and share-to-story/inline sharing of results. Group-play hooks (a table-announcement bot in group chats) help, and so do Telegram Gifts as rewards.
7. **Catalog and featuring:** Mini App Store/Search, Telegram's "top grossing" list, FindMini/Apps Center listings, and Stars-accepting apps being preferentially recommended (Durov, 2024).

## 8. Gaps and opportunities

1. **Real in-chat multiplayer / group games.** Only 4 of 18 popular game bots allow 2-player play in an existing chat, and none had a Mini App (charliemorrison.dev). Telegram's social graph (groups, `chat_instance`, inline sharing) is under-used by games. Turn-based party games, quiz/trivia, and asynchronous duels for friend groups are open space.
2. **Non-crypto, Stars-monetized casual games with real retention.** Pure clickers are saturated (1,872 apps). Winners now combine light casual loops (merge, puzzle, idle) with Stars IAP, battle passes, Gifts and rewarded ads. Developer posts show daily-challenge and leaderboard features drive retention cheaply.
3. **Under-exploited Mini Apps 2.0 features:** full-screen landscape games, home-screen shortcuts (re-engagement outside the chat list), motion sensors, Stars subscriptions, achievement Gifts, emoji statuses as rewards. The new Serverless cloud and chat widgets (Bot API 10.4) lower the barrier further.
4. **Growing non-game categories to borrow from:** Education (+32%), Tools/Utilities (+12%), AI. Edutainment and learning games (language, quiz) fit these growing segments.
5. **Localized games for large non-English Telegram markets** (CIS, Iran, Indonesia, Nigeria, Vietnam, Brazil). Cheap UA there ($0.01 CPC) but low ARPU, so ad-supported designs fit.
6. **Developer tooling gaps:** payout friction (Stars → Fragment → TON → exchange), no annual subscriptions, no public Telegram Ads revenue share, and analytics (only 29 apps use GameAnalytics). Opportunities exist for SDKs, mediation and analytics.
7. **Common complaints:** Bot-farmed users, airdrop disappointment, dead games listed in catalogs, iOS WebView quirks, the TON-only lock-in, apps vanishing from search, slow and lossy cash-out.

## 9. Risks

- **Policy concentration:** Telegram unilaterally imposed TON-only (2025) and Stars-only for digital goods (re-confirmed Nov 2026). It removed iGaming apps without a published global rule. The attachment menu and featuring are discretionary. Single-platform dependence is high.
- **Crypto/regulatory:** Token-based games are exposed to securities and gambling rules. Most tap-to-earn tokens lost 74–98%. The Gram rebrand and TON price swings hit Telegram's own finances (H1 2025 loss). Prediction-market and gambling Mini Apps rank high but are the most removal-prone.
- **Country blocks:** Vietnam, Nepal and Kenya (2025) show geography risk in exactly the low-CPM, high-volume markets.
- **Bots/fraud:** Hamster excluded 57% of users from its airdrop. Researchers estimate 30–80% of users in big tap games were bots or sybils (estimates vary; Unverified). Scams that steal Telegram accounts using fake "convert coins to cash" promises (Kaspersky, Reported). Ad fraud is reportedly lower inside Mini Apps than in channel ads (PropellerAds, vendor claim).
- **Monetization dependence:** Apple/Google can reprice Stars on the user side. Telegram's own cut is undisclosed beyond "under 5%". The effective developer take is roughly 50–55% of what a user pays via iOS/Android IAP. Payouts are only in crypto.
- **Data reliability:** Most audience numbers are summed, vendor-sourced or self-reported. Telegram publishes no official Mini App MAU after 2024.

## Data not found / open questions

- An official Telegram Mini App MAU or DAU figure for 2025–2026; official retention benchmarks.
- The Telegram Ads revenue-share percentage for Mini App publishers.
- Current (2025–26) Catizen revenue/payers and any audited title revenue. Telegram has no public revenue leaderboard.
- Current TON Foundation / Telegram grant or fund amounts for 2025–2026.
- Reddit and X first-hand posts (fetch blocked, search budget exhausted). The developer posts above come from dev.to, HackerNoon, Habr, Product Hunt, ComingUp and personal blogs.

## Sources

- https://core.telegram.org/bots/webapps
- https://core.telegram.org/bots/blockchain-guidelines
- https://core.telegram.org/api/stars
- https://telegram.org/blog/fullscreen-miniapps-and-more
- https://telegram.org/blog/telegram-stars
- https://telegram.org/tos/stars
- https://www.telegram.org/blog/mini-app-bar-paid-media-and-more/kk?setln=en
- https://www.findmini.app/files/TMA_Report_FindMiniapp_Nov25.pdf
- https://www.findmini.app/files/TMA_Report_FindMiniapp_Jan25.pdf
- https://www.findmini.app/category/
- https://topapps.tg/
- https://propellerads.com/blog/adv-telegram-mini-app-advertising-report/
- https://www.prnewswire.com/news-releases/propellerads-releases-2025-report-on-telegram-mini-app-advertising-from-hype-to-stable-performance-302678584.html
- https://www.theblock.co/post/348630/telegram-surpasses-1-billion-monthly-active-users
- https://www.theblock.co/post/306428/telegram-introduces-store-for-mini-apps-as-games-like-hamster-kombat-take-off
- https://9to5google.com/2024/07/31/telegram-refines-in-app-browser-adds-mini-app-store/
- https://gameworldobserver.com/2024/08/01/telegram-mini-app-store-500-million-mau-browser
- https://gameworldobserver.com/2025/04/04/telegram-mini-apps-monetization-top-games-features
- https://kod.ru/telegram-mini-apps-store-anonced
- https://meduza.io/en/news/2026/11/18/telegram-to-bar-in-app-card-payments-for-digital-services-exempting-vpn-bots-in-authoritarian-countries
- https://developer.apple.com/forums/thread/755947
- https://cointelegraph.com/news/telegram-ton-only-strategy-mini-apps-backfire
- https://decrypt.co/302023/telegram-exclusive-ton-barring-other-networks
- https://www.theblock.co/post/403231/ton-revives-gram-token-brand-telegram-ceo-durov-network-returning-roots
- https://coinmarketcap.com/academy/article/toncoin-rebrands-to-gram
- https://forklog.com/en/telegram-unveils-major-updates-for-messenger/
- https://unn.ua/en/news/durov-introduced-new-features-in-telegram
- https://www.digitaltrends.com/phones/telegram-is-turning-chat-messages-into-mini-apps-because-apparently-switching-apps-is-so-last-year/
- https://finance.yahoo.com/news/telegram-revenue-surges-65-870m-160000131.html
- https://www.kucoin.com/news/flash/telegram-2025-q1-q2-financials-revenue-up-65-but-net-loss-of-222m-due-to-ton-price-drop
- https://voxbooster.com/blog/telegram-statistics-2026/
- https://en.wikipedia.org/wiki/Hamster_Kombat
- https://thedefiant.io/news/tokens/hamster-kombat-faces-backlash-for-excluding-57-of-users-from-airdrop
- https://beincrypto.com/tap-to-earn-gamers-number-fall/
- https://invezz.com/news/2024/10/02/hamster-kombat-catizen-dogs-notcoin-face-a-rude-awakening/
- https://dev.to/ton-adoption/tap-to-earn-after-hamster-kombat-what-survived-in-2026-531c
- https://dev.to/ton-adoption/hamster-kombat-what-remains-after-the-hype-in-2026-4c1n
- https://ton-adoption.xyz/en/blog/top-tap-to-earn-games-in-telegram-2026/
- https://helika.substack.com/p/q3-24-telegram-games-report-key-data
- https://pixelplex.io/blog/viral-mechanics-on-telegram-apps/
- https://adsgram.ai/
- https://cointelegraph.com/news/telegram-adsgram-launch-devs-earn-ton-ads
- https://adsgram.ai/blog/adsgram/adsgram-and-hilltopads-for-publishers-formats-requirements-and-payouts
- https://richads.com/blog/how-telegram-games-earn-money-case-study-with-11000-monthly-profit/
- https://richads.com/blog/create-telegram-mini-app-mobile-game-earn-5000/
- https://monetag.com/blog/gamified-telegram-mini-apps/
- https://dev.to/__747bb5a1521/i-built-a-paid-telegram-bot-heres-what-telegram-stars-actually-pay-3fo
- https://www.comingup.io/p/starloot-telegram-mini-app
- https://hackernoon.com/how-i-built-a-web3-game-with-godot-react-nodejs-and-ton
- https://dev.to/tonio_tsukada_77fa4577bf9/building-a-telegram-poker-bot-what-i-learned-from-hacking-together-a-crypto-poker-mini-app-1h69
- https://dev.to/kraiwen23/a-daily-word-game-as-a-telegram-mini-app-on-cloudflares-free-tier-4-parts-that-took-the-longest-427h
- https://dev.to/king_triton/creating-a-brain-mining-mini-game-bot-on-telegram-38fp
- https://www.producthunt.com/p/block-fast-mania/block-fast-mania
- https://habr.com/ru/articles/1002564/
- https://habr.com/ru/articles/994030
- https://charliemorrison.dev/blog/telegram-games-2026-retested/
- https://starsearn.com/guides/how-to-earn-money-telegram-mini-apps
- https://www.cryptotimes.io/2026/12/03/telegram-rolls-out-newsfeed-as-durov-unveils-ai-tools-and-gram-staking/

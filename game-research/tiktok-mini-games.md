# TikTok Mini Games / TikTok Minis (global) vs Douyin Mini Games (China)

*Research date: 2026-12-03. Labels: **Verified** = primary source (TikTok/Douyin docs or official statements); **Reported** = press or third-party; **Unverified** = single anecdotal or marketing source, or contradicted elsewhere.*

> **Research limits.** The shared web-search budget ran out partway through. Reddit and X could not be searched or fetched (reddit.com is blocked to the fetcher). Developer posts therefore come mainly from itch.io, Bilibili, cnblogs, CSDN and GitHub. Several Chinese pages (Zhihu, CSDN, Sina) returned errors, so a few figures rely on search-result summaries and are labelled that way.

## Summary

- **Two different products.**
  - **TikTok Mini Games** are instant-play games inside the TikTok app (Cocos/Unity/Laya, native runtime). They are live in **10 markets**: US, Japan, Indonesia, Turkey, Saudi Arabia, Thailand, Brazil, Malaysia, the Philippines and Vietnam [Verified].
  - **TikTok Minis** (non-game web mini apps) is currently limited to approved partners and short drama, in Japan and the US only [Verified].
- **Timeline.**
  - 2021: Zynga test.
  - July 2022: HTML5 pilot with Voodoo, FRVR, Nitro, Lotum and Aim Lab [Reported].
  - May 2025: iOS/Android testing restarted [Reported].
  - November 2025: moved to a native runtime with a 30 MB package [Reported].
  - January 2026: public beta [Reported].
  - May 2026: Growth Max ad product launched [Verified via TikTok blog, reported by PPC Land].
- **Scale (global).** TikTok publishes no MAU or DAU for Mini Games. The only creator-side figures come from TikTok's Creator Incentive Program: 320k+ creators, 2M+ approved videos and 5B+ views [Verified]. Third-party market sizing ($2.75B in 2025) is low-quality [Unverified]. Baidu Baike says the US is more than 90% of revenue [Unverified].
- **Douyin is far bigger and growing fast.**
  - China mini-game market: about RMB 53.5B ($7.65B) in 2025, up 34% YoY [Reported].
  - Douyin mini games: 171M MAU [Reported]; revenue up 100% and DAU up 120% YoY in 2025 [Verified via Douyin conference, reported by DataEye/36Kr]; H1 2026 DAU up 130% [Reported].
  - The revenue split is not reported for Douyin alone. The 68% IAP / 32% ads split is for the whole China mini-game market.
- **Monetization (TikTok).**
  - Rewarded and interstitial ads, plus IAP through TikTok Beans and subscriptions [Verified].
  - **The revenue-share percentage is not published** anywhere I could find.
  - Statements are monthly, around the 15th [Verified].
- **The distinctive lever is content distribution.** Video anchors, creator incentive tasks paid on CPM (minimum budget $5k per game), and the Minis Center. On Douyin, "content-scene" revenue grew 160% and LIVE-streamer-driven games such as *猎梦保卫战* earned more than RMB 20M in live revenue.

---

## 1. What it is, status by region, and discovery

### TikTok Mini Games (global)

- **What it is.** In TikTok's words, "lightweight, cross-border entertainment apps integrated with the short-video ecosystem." They launch instantly with no download, on Android and iOS. Supported engines are Cocos and Unity ("no code reconstruction required"), plus LayaAir. [Verified: TikTok mini-games overview]
- **Markets.** Ten: US, Japan, Indonesia, Turkey, Saudi Arabia, Thailand, Brazil, Malaysia, Philippines and Vietnam. "New markets coming soon." The docs were last updated 5 October 2026. [Verified]
  - The **US** needs separate "Approval from TikTok to launch in the US." [Verified: basic-information-specifications]
  - **Vietnam** needs a G1 Online Game License from the Ministry of Information and Communications. [Verified]
  - The EU, UK, India and China are **not** in the list. China uses Douyin instead.
- **History.**
  - Nov 2021: Zynga test (*Disco Loco 3D*).
  - July 2022: HTML5 pilot with Voodoo, Nitro Games, FRVR, Aim Lab and Lotum. Games could be added as an anchor through "Add Link → MiniGame". There was no monetization then. [Reported: TechCrunch 2022-07-28]
  - May 2025: testing restarted. Nov 2025: switch from a ~200 MB HTML5 package to a 30 MB native package. Jan 2026: full public beta. The number of launched titles grew "from dozens to more than a hundred." [Unverified: Baidu Baike]
  - June 2026: Mini Games and Mini Dramas formally pushed in Southeast Asia at TikTok Apps Summit Singapore. Registration to launch takes "about one month." [Reported: Tech Edition 2026-06-18]
- **TikTok Minis (non-game).** A WebView mini-app framework (`window.TTMinis` JSAPI). It is "currently only available to approved partners" and "currently only available in Japan and the United States," with the category fixed to "Short drama." [Verified: minis-preparation-stage] Third-party sources often use "TikTok Minis" as an umbrella name for games as well.
- **Discovery entry points** [Verified: overview]
  - Search, by exact game name or the term "Mini Game."
  - "Recently played" on the user's profile page, core function areas, and the **Minis Center**, which has promotional slots.
  - **Short-video embeds (anchors)** from ad campaigns and creator posts.
  - Algorithmic recommendation.
  - Social sharing through links and DMs.
- **TikTok LIVE games.** TikTok said in 2022 that LIVE interactive games were a separate effort [Reported: TechCrunch]. In practice, LIVE games today are mostly **third-party PC games** connected to gifts through TikTok LIVE Studio and tools such as TikFinity or Tiktory. Examples are TikBoom, MaGeXa and PlayLiveTiktok. They are not a TikTok-hosted SDK product. [Reported: vendor sites]

### Douyin (China)

- Douyin mini games run inside Douyin. They are reached through the sidebar (more than 10M daily launches), video anchors, LIVE rooms, and "direct play," which has 5M DAU. [Verified via Douyin product leads at the 2025 Douyin Mini Game Ecosystem Conference, reported by DataEye/36Kr]
- **Douyin LIVE "小玩法" (interactive live gameplay)** is an official programme. Developers ship games that streamers run, and viewers' gifts drive the gameplay. Individual developers can list once they hold a software copyright (软著). [Unverified: cnblogs developer post]

## 2. Audience size and engagement

### TikTok (global)

| Metric | Value | Label / source |
|---|---|---|
| Mini Games MAU / DAU | **Not disclosed** | n/a |
| Creator Incentive Program creators | 320,000+ | Verified (TikTok GIP docs) |
| GIP approved submissions / total views | 2M+ / 5B+ | Verified |
| Average exposures per GIP campaign | 10M+; about 35,000 submissions per game; about 1 new project per day | Verified |
| Share of revenue from the US | "Over 90%" | Unverified (Baidu Baike) |
| TikTok Mini Program game market | $2.75B (2025), forecast $15B (2035) | Unverified (WiseGuy Reports, via Mobvista XMP blog) |
| Users who say TikTok is the most important touchpoint for game purchase/download | 75% | Reported (TikTok 2023 research, via PPC Land) |
| Douyin mini-game retention (cited as a benchmark) | D2 14%, D7 7% | Unverified (Ecomdy blog, no source) |
| TapNation *Golf Orbit*: 3% CTR; 75% of active users watched at least one ad | Unverified (search snippet only; Ecomdy page did not contain it) |

### Douyin mini games and China market

| Metric | Value | Label / source |
|---|---|---|
| China mini-game market 2025 | RMB 53.5B (~$7.65B), up 34.39% YoY; 2026 forecast ~$9.72B | Reported (China Game Industry Report, via PocketGamer.biz 2026-07-07) |
| China revenue mix 2025 | IAP 68.1% / ads 31.9% | Reported (same) |
| Douyin mini-game MAU | 171M (about 18.4% penetration) vs WeChat 571M | Reported (PocketGamer.biz) |
| Douyin mini-game revenue (2025, YoY) | +100% | Verified (Douyin's Lin Ke at the ecosystem conference; DataEye/36Kr, 2025-12-22) |
| Douyin mini-game DAU (2025, YoY) | +120%; usage time +20%; paying-user retention +30% | Verified (same) |
| Content-scene revenue / content viewers | +160% / ~8× | Verified (same) |
| Creators promoting mini games | +350–360% | Verified (same) |
| Developers' revenue from content | +220% | Verified (same) |
| Q1 2026 | Users +130%, revenue +140%, IAP revenue +170% | Reported (Douyin event 2026-05-28, via remio.ai) |
| H1 2026 | DAU +130% YoY, publishers +60%, games launched +96% | Reported (Ocean Engine via 36Kr, via remio.ai) |
| Paid UA share | Tencent Ads plus Ocean Engine account for 98.3% of paid mini-game UA | Reported (InsideRackr, via remio.ai) |
| Douyin MAU trend | Slight decline reported in May 2026 | Reported (QuestMobile-based report, search summary) |

## 3. Developer access (TikTok)

- **Account.** You need a TikTok for Developers **organization**, business verification, and an **Industry Qualification Review** as a mini-games publisher. Then you create an app of type "Mini Game." The process has 8 phases and about 22 steps. [Verified: integration workflow]
- **SDK and tooling.**
  - Mini Games SDK with Unity, Cocos and Laya adapters.
  - DevTool CLI, installed with `npm @ttmg/cli`.
  - Test accounts for on-device preview.
  - Plain HTML games are not allowed ("Do not use HTML to build mini games").
  - Network calls are restricted to an allowlist of registered domains. [Verified: TikTok docs via search]
- **Unity specifics** (from a developer's reference repo, AnranS/tiktok-minigame-unity-demo, TTSDK 1.1.7-Beta) [Unverified, community]:
  - Unity 2022.3, WebGL build with IL2CPP only (no Mono).
  - The Tuanjie engine fork conflicts with the SDK.
  - Use the SDK Build Tool to produce the `tt-minigame/` layout.
  - Some APIs need a minimum TikTok host version (45.2 to 46.1).
- **Limits.**
  - Package size is 30 MB. [Unverified: Baidu Baike; not found in the docs I read]
  - App name up to 50 characters, with no gambling, lottery or adult terms; icon 600×600.
  - "Apps that do not meet our safety baseline will not pass moderation." [Verified]
- **Regional restrictions.**
  - The US requires separate approval. Vietnam requires a G1 licence. [Verified]
  - Regions outside the 10 markets are unavailable.
  - Whether developers from China or other countries can register is not stated publicly.
- **Review times.** Not published. Expect about one month from registration to launch. [Reported: Tech Edition]

### Douyin (for comparison)

- Paid (IAP) games need a **版号 (game licence from the NPPA)**. Ad-only casual games can launch with a software copyright (软著) and filing, which takes about 40 days.
- Many individual developers register a company or work through a 代理发行 (agency publisher). [Unverified: Bilibili developer video, CSDN/blog snippets]

## 4. Monetization

### TikTok Mini Games

- **In-app ads.** Rewarded video and interstitial ads. High-ROI titles reportedly place **5+ rewarded ads in the first-day loop**. [Verified for the ad formats (docs); Unverified for placement advice (Mobvista XMP)]
- **IAP.** Sold through TikTok's payment system, using **TikTok Beans** for one-time purchases, plus subscriptions (mainly for mini dramas). [Verified]
- **Prerequisites.** Business verification, signed IAA/IAP contracts, and tax and payout details. [Verified]
- **Revenue share.** **Not published.** The settlement docs mention an "advanced payment" reconciled against the "final revenue share" but give no percentage. [Verified that it is undisclosed]
- **Payouts.**
  - IAP statements arrive on the 15th of each month. Developers settle in the portal, then upload an invoice to be paid.
  - The docs refer offline settlement questions to the developer's TikTok operations contact. [Verified]
- **Growth Max for Mini Games** (13 May 2026).
  - A Smart+-based ad product that optimises for **D0 tROAS**, with in-game event postbacks, across the 10 markets. [Verified via TikTok for Business blog, reported by PPC Land]
  - Baidu says it was "fully available worldwide" by June–July 2026 [Unverified].
- **Case figures.** *Brain Puzzle Queen*: CPA as low as $0.20 and D1 ROAS above 120%. [Unverified: Mobvista XMP blog, no primary source]

### TikTok LIVE interactive games

- Streamers earn from gifts. Gifts convert to Diamonds at roughly 50% of the Coin value, and the guide puts cash-out at about $0.005 per Diamond. [Reported, creator guides]
- Third-party game developers earn **from selling the game or a licence** to streamers. Examples: a 6-game bundle at $32.85–45 on itch.io, or a pay-as-you-go key at $0.75 (Shibalabs). TikTok pays them no revenue share. [Reported: vendor pages]

### Douyin

- **Reported Android IAP share.** Douyin announced that IAP mini-game developers could get **up to 95%** of Android consumption (previously 60%). This was 2024 coverage. [Reported: Sina Finance, via search summary; current status not confirmed]
- **WeChat benchmark.** Ads split 50/50. IAP is 60/40 in the developer's favour. 2026 bonus: 5% ($100k) for every $2M gross within 30 days. [Reported: PocketGamer.biz]
- **Douyin LIVE 小玩法.** The developer gets a share of the gifts streamers receive while running the game. A developer post implies about 8%. Hits such as *兵临城下* reportedly grossed more than RMB 60M a month across platforms, and the top 30 on the leaderboard earn more than RMB 100k a month. [Unverified: cnblogs]
- **Typical indie ad revenue.** RMB 200–1,000 a day per game, and as little as tens of RMB for non-hits. [Unverified: Zhihu/blog snippets]

## 5. Top games, studios and genres

- **TikTok global.**
  - *My Dream Pizza* (management sim) "frequently appears at the top of the charts." [Unverified: Baidu Baike]
  - 2022 pilot titles: Basketball FRVR, Tap the Difference (Lotum), Peek a Who / Space Destroyer (Nitro), Pride Run / Influencer Run (Voodoo), Mr. Aim Lab's Nightmare. [Reported: TechCrunch]
  - TapNation *Golf Orbit*. [Unverified]
  - **TikTok publishes no public top-games chart.**
- **Winning genres on TikTok** [Unverified: Mobvista XMP, Baidu]
  - Puzzle (hints and retries as rewarded ads)
  - Match-3
  - Hidden object / spot the difference
  - Simulation and management (pizza, home-building)
  - Tower defense (2+ minute matches, RNG rerolls)
  - Idle RPG and arcade
  - Visual hooks that work: bold cartoon art, zombies, apocalypse, light horror.
- **Douyin.**
  - Top mini games by MAU, Q1–Q3 2025 (MoonFox, across platforms): *Whiteout Survival* (41.8M in Q3), *BigBang Survivor* (30.3M), *Do Not Fall Flat* (23.8M), *Fun Party* (21.1M), *Snake Off* (20.3M). [Reported: PocketGamer.biz]
  - *狙击外星人* (*Sniper vs Aliens*, 萤火): about 2.5M actives and 1B+ topic views. [Verified via conference, DataEye/36Kr]
  - *猎梦保卫战* (*Hunt Dream Defense*): peak live ACU above 6,000, 23,000+ streamers, RMB 20M+ live revenue. [Verified via conference, DataEye/36Kr]
  - IAP growth genres are RPG, casual sim, tower defense and SLG. IAA is dominated by casual. [Verified via conference]
- **Saturation.**
  - **Douyin is crowded and concentrated.** 51k ad-running mini games in China in 2025 (up 54%), and ad spend is concentrated in the top 10 games. [Reported]
  - **TikTok global is early.** Roughly 100+ titles after beta [Unverified], so competition is lower, but so is the evidence on audience.

## 6. Real developer and user posts

1. **WencSuper (Bilibili, 2026-11-18). Douyin mini game, solo plus AI.** <https://www.bilibili.com/video/BV1tPsm6GEt1/>
   - Title: "我用AI工具开发抖音小游戏月入2万" ("I used AI tools to build a Douyin mini game earning 20k/month").
   - Built with Cocos plus the Qoder AI IDE, and picked a casual puzzle genre to avoid needing a 版号.
   - Filed the software copyright in parallel with development (about a 40-day review), registered a company, and **avoided paid cold-start traffic**. Growth came from streamers, guilds and an agency publisher's revenue-share model.
   - Number: about RMB 20k a month. [Unverified, self-reported]
2. **zerofc (cnblogs). Can individual developers still enter Douyin LIVE interactive games?** <https://www.cnblogs.com/zerofc/p/18624118>
   - "一经开发，多端部署，多人开播，无需直接面向观众" ("Develop once, deploy across platforms, many streamers broadcast it, and you never face the audience directly").
   - Numbers: *兵临城下* above RMB 60M a month; top 30 earns more than RMB 100k a month; gift share of about 8%.
   - Lesson: steep power law. Untested games get one day of use while you keep paying for servers. [Unverified]
3. **PlayLiveTiktok (itch.io devlog, 2026). Selling TikTok LIVE gift-controlled games.** <https://tiktok-live-games.itch.io/tiktok-live-interactive-games/devlog/1604586/how-to-make-money-on-tiktok-live-with-interactive-games>
   - A six-game Windows bundle (World Cup Country Battle, Red Green Light, DriveRush and others) at $32.85–45.
   - "Earnings are never guaranteed"; "Test every interaction before going live."
   - Lesson: tie each gift to a visible in-game action, and use clear team-vs-team titles. No sales numbers given.
4. **RedAether (user) and LiveGameYouPlay (developer), itch.io thread (~2024).** <https://itch.io/post/11025333>
   - User: "Tiktok will always ban the use of gifts on your stream" while running the game.
   - Developer: "no one can guarantee 100% that it won't happen." Mitigations: random or scrolling gift instructions and hiding player names.
   - Lesson: **gift-restriction enforcement is a platform risk** for LIVE games.
5. **AnranS (GitHub). Open-source Unity reference demo for the TikTok Mini Game SDK.** <https://github.com/AnranS/tiktok-minigame-unity-demo>
   - Documents real porting traps: IL2CPP only, Tuanjie conflicts, `link.xml` stripping, editor mocks that do not reflect production, and host-version gating.
   - 8 stars, which suggests a small developer community so far.
6. **CSDN case (via search summary; the page returned errors). "只花3万买量、2个月收入23万的小游戏."** <https://blog.csdn.net/weixin_44053279/article/details/129569619>
   - Under RMB 30k of UA spend produced about RMB 230k revenue in 2 months.
   - The author frames it as a rare case. [Unverified]
7. **Douyin conference case, *猎梦保卫战* (Yuanzi Liliang).** <https://www.36kr.com/p/3606644578255875>
   - A developer case presented on stage: 23k+ streamers and RMB 20M+ live revenue.
   - Shows the "game + LIVE streamer" loop working at scale. [Verified via conference]
8. **Sohu story, *跳一跳方块*.** <https://www.sohu.com/a/894392389_122278150>
   - An "independent developer 小李" reportedly made more than RMB 500k in one month.
   - This is marketing-style content with no verifiable source. [Unverified, low quality]

**Not found:** first-person Reddit or X posts from developers with TikTok (global) Mini Games revenue numbers. Searches returned only docs and agency blogs, and the search budget ran out before more targeted queries could run. Public first-person TikTok Mini Games postmortems appear to be rare as of December 2026, which is itself a signal of how early the global platform is.

## 7. Marketing and distribution tactics that worked

- **Creator Incentive Program (GIP)** [Verified]
  - Developers post CPM-paid tasks. Creators' videos automatically carry a **game anchor** and hashtags.
  - Minimum budget is $5k per game (total pool at least $10k). Task cycles of 14–30 days are recommended.
  - Developers commonly set a minimum of 1k followers and a cap of 3–5 submissions per creator.
  - Leaderboard events require a minimum of $30k (US), $20k (EU/Japan) or $10k (other regions).
  - Average result: 10M+ exposures and about 35k videos per game.
- **Growth Max / Smart+ ads** with D0 tROAS optimisation and in-game event postbacks [Verified]. Instant play cuts out the install step, which matters against a 30% YoY rise in gaming CPI (Adjust, via PPC Land) [Reported].
- **Creatives** [Unverified, Mobvista]
  - Easily clipped gameplay, reaction and highlight footage.
  - Dramatic-conflict puzzle hooks, which work especially well in Southeast Asia.
  - Tags by theme, style and BGM to find winning patterns.
- **Search "Mini Game" and the Minis Center slots.** Quality-based featuring. [Verified]
- **Douyin playbook** [Verified via conference unless noted]
  - Content-scene revenue grew 160% and creators grew 350%.
  - Social features: one game gains about 8M share-driven new users a month.
  - Low-price "icebreaker" first purchases make up about a third of payers.
  - Streamers and guilds before paid UA [Unverified, WencSuper].
- **LIVE.** Streamer-run games with team-vs-team gift mechanics (猎梦保卫战; TikTok LIVE vendors).

## 8. Gaps and opportunities

1. **Early-mover window on global TikTok Mini Games.**
   - Roughly 100+ titles in 10 markets [Unverified], compared with 51k ad-running mini games in China.
   - Douyin's playbook (content anchors, creator CPM tasks, LIVE) is being ported, with Growth Max, GIP and Minis Center slots, but competition is still thin.
   - **Opportunity:** port proven Douyin/WeChat casual hits (puzzle, sim, tower defense) that fit within 30 MB, ad-first, US-first. The US is reportedly more than 90% of revenue.
2. **Official LIVE interactive game layer for TikTok global.**
   - Douyin has an official 小玩法 programme with a developer gift share.
   - TikTok LIVE relies on third-party PC overlays with no developer revenue share and a risk of gift restrictions.
   - **Opportunity:** streamer-ready, policy-safe LIVE games, or tools that bridge into Mini Games if TikTok opens a LIVE SDK.
3. **Transparency and tooling gap.** No public revenue share, MAU, top charts or review SLAs; a tiny developer community (8-star reference repo; no Reddit postmortems). **Opportunity:** analytics, porting services (Unity → TT native runtime), creative and UA agencies, and publishing-partner deals for Western studios.
4. **Markets not yet covered.** EU, UK, India and LatAm beyond Brazil are not covered, so localised titles can be ready for the next waves ("new markets coming soon").
5. **Cross-format funnels.** Minis also covers short drama, so there is room for mini-drama-to-game IP crossovers (a Douyin trend).

## 9. Risks

- **US regulatory status.** TikTok USDS Joint Venture LLC was established on **22 January 2026**.
  - Ownership: Oracle, Silver Lake and MGX hold 15% each; ByteDance 19.9%; others about 35%.
  - Oracle handles data and source-code review, and the algorithm is being retrained on US data. [Reported: TechCrunch, ABC News, Fortune]
  - Residual risks: experts doubt full compliance with the 2024 law; ByteDance still runs advertising and e-commerce outside the JV. Developer terms, payouts and data flows for US Mini Games may be affected by the JV split. **I found no reporting on how Mini Games operations or payouts map onto the JV.**
- **Concentration.** If the US is more than 90% of revenue [Unverified], any US policy shock hits most of the revenue.
- **Opaque economics.** The revenue share is undisclosed, payouts depend on a reconciliation against an "advanced payment," and settlement questions are handled offline through a TikTok contact.
- **Gatekeeping.** Industry Qualification Review, separate US approval, the Vietnam G1 licence, approved partners only for non-game Minis, and moderation against a "safety baseline."
- **Policy risk for LIVE games.** Gift use is restricted on streams running third-party games (developer and user reports). TikTok Shop gambling rules ban chance-based paid mechanics; the edge cases for LIVE are unclear.
- **Douyin.** 版号 requirement for IAP, a crowded market with ad spend concentrated in the top 10, rising UA dependence (about 67% of new users came from paid acquisition in 2025 [Reported]), and a reported slight MAU decline in 2026.
- **Platform-mandated tech changes.** The November 2025 HTML5 to native migration cut packages from about 200 MB to 30 MB and forced rework [Unverified]. The SDK is still "Beta" (1.1.7-Beta).

## Data not found

- TikTok Mini Games MAU, DAU and total revenue (official).
- TikTok IAP and ad revenue-share percentages, and minimum developer payout thresholds.
- Official review time and package-size limit (30 MB appears only in Baidu Baike).
- An official TikTok Mini Games top-chart or ranking.
- Douyin's current official revenue-share policy (the 95% Android IAP figure is from 2024 press) and absolute Douyin mini-game revenue.
- First-person Reddit/X developer posts with TikTok global Mini Games numbers.

## Sources

- TikTok for Developers, Mini Games overview: https://developers.tiktok.com/docs/en/mini-games-overview
- TikTok for Developers, Integration workflow: https://developers.tiktok.com/docs/en/mini-games-integration-workflow
- TikTok for Developers, Basic information specifications (regions, US approval, Vietnam G1): https://developers.tiktok.com/docs/en/basic-information-specifications
- TikTok for Developers, Minis preparation stage: https://developers.tiktok.com/docs/en/minis-preparation-stage
- TikTok for Developers, Creator Incentive Program: https://developers.tiktok.com/docs/en/game-incentive-creator-videos
- TikTok for Developers, Monetization overview: https://developers.tiktok.com/docs/en/monetization-overview
- TikTok for Developers, IAP / settlement: https://developers.tiktok.com/docs/en/tiktok-minis-in-app-purchases ; https://developers.tiktok.com/docs/en/manage-revenue-settlement
- TikTok for Developers, Technical overview / Minis technical overview: https://developers.tiktok.com/docs/en/mini-games-technical-overview ; https://developers.tiktok.com/docs/en/tiktok-minis-technical-overview
- TikTok Ads help, How to develop TikTok Mini Games: https://ads.tiktok.com/help/article/how-to-develop-tiktok-mini-games?lang=en
- PPC Land, Growth Max for Mini Games (2026-05-14): https://ppc.land/tiktok-growth-max-brings-instant-play-ad-monetization-to-mini-games/
- Tech Edition, TikTok Apps Summit SEA (2026-06-18): https://www.techedt.com/tiktok-adds-mini-dramas-mini-games-and-ai-ad-tools-for-southeast-asia-app-publishers
- Mobvista XMP, TikTok Mini Games growth guide: https://xmp.mobvista.com/en-blog/docs/tiktok-minigames
- Baidu Baike, TikTok Mini Games: https://baike.baidu.com/en/item/TikTok%20Mini%20Games/6626589
- Ecomdy Media blog: https://ecomdymedia.com/blog/tiktok-mini-game
- TechCrunch, TikTok HTML5 mini-games pilot (2022-07-28): https://techcrunch.com/2022/07/28/tiktok-begins-pilot-testing-html5-mini-games-with-a-handful-of-partners
- TechCrunch, TikTok gearing up for LIVE minigames (2022-05-19): https://techcrunch.com/2022/05/19/tiktok-is-gearing-up-for-games-including-interactive-minigames-for-tiktok-live/embed
- PocketGamer.biz, Key numbers on China's mini games market (2026-07-07): https://www.pocketgamer.biz/the-key-numbers-on-chinas-booming-mini-games-market/
- 36Kr / DataEye, Douyin mini-game ecosystem data (2025-12-22): https://www.36kr.com/p/3606644578255875
- remio.ai, Douyin mini games DAU +130% (2026-07-30): https://www.remio.ai/post/douyin-mini-games-dau-grew-130-but-wechat-still-sets-the-scale
- Sina Finance, 小游戏赛道 (2024-08-02): https://finance.sina.com.cn/jjxw/2024-08-02/doc-inchfmif7193319.shtml
- Statista, Douyin mini games MAU (paywalled): https://www.statista.com/statistics/1464089/china-popular-douyin-mini-games-monthly-active-users
- TechCrunch, US TikTok deal explainer (2026-01-23): https://techcrunch.com/2026/01/23/heres-whats-you-should-know-about-the-us-tiktok-deal
- ABC News, TikTok finalizes deal: https://abcnews.com/Business/tiktok-finalizes-deal-operating-us/story?id=129475609
- Fortune, TikTok JV with Oracle, Silver Lake, MGX (2025-12-19): https://fortune.com/2025/12/19/tiktok-agrees-u-s-joint-venture-deal-with-oracle-silver-lake-and-mgx/
- Bilibili, WencSuper developer video (2026-11-18): https://www.bilibili.com/video/BV1tPsm6GEt1/
- cnblogs, zerofc on Douyin LIVE 小玩法: https://www.cnblogs.com/zerofc/p/18624118
- CSDN, 3万买量 2个月收入23万: https://blog.csdn.net/weixin_44053279/article/details/129569619
- Sohu, 抖音小游戏 indie story: https://www.sohu.com/a/894392389_122278150
- Zhihu, 抖音小游戏收益: https://zhuanlan.zhihu.com/p/1976931228868425234
- itch.io, PlayLiveTiktok devlog: https://tiktok-live-games.itch.io/tiktok-live-interactive-games/devlog/1604586/how-to-make-money-on-tiktok-live-with-interactive-games
- itch.io, gift-restriction thread: https://itch.io/post/11025333
- GitHub, AnranS Unity demo: https://github.com/AnranS/tiktok-minigame-unity-demo
- TikTok LIVE game vendors: https://www.tikboom.io/ ; https://magexa.com/ ; https://tiktok.shibalabs.live/
- Eklipse, TikTok Live Gaming guide: https://blog.eklipse.gg/beginner-guide-2/tiktok-live-gaming-streamers.html
- TikTok Support, LIVE content policies: https://support.tiktok.com/en/live-gifts-wallet/tiktok-live/live-content-policies
- Focus GN, TikTok Shop gambling policy: https://focusgn.com/tiktok-shop-gambling-policy-sellers-creators

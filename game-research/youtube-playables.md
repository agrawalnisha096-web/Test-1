# YouTube Playables: platform research (mini games inside large platforms)

Research date: 2026-12-03. Labels: **Verified** = primary source (Google/YouTube docs or blog, or the company's own post); **Reported** = press or third-party (including vendors with a commercial interest); **Unverified** = single unconfirmed or weak source.

## Summary

- YouTube Playables is a catalogue of free, instant-play HTML5/web games that run inside the YouTube app (Android/iOS) and on youtube.com. YouTube tested it from 2023, broadly launched it on 28 May 2024 with 75+ games in 7 markets, and quietly expanded it to **50+ markets (EU and Nordics added) in late September 2026**.
- **No official MAU/DAU exists.** Only play counts are public: the top titles are around 90–106M plays. One vendor's analytics count about 1,477 games live and +1B plays in 65 days (Jul–Sep 2026).
- **Developer access is gated.** It's "early access" via an interest form plus review, and publishers like Playgama and Mediacube act as faster on-ramps. The tech is web-standard (WebGL/Canvas) with a ≤30 MiB initial bundle, a 512 MB JS heap, no external network calls, and mandatory SDK integration and certification.
- **Monetization is ads only, as a limited pilot.** It has pre-roll (automatic), interstitial and rewarded ads, plus revenue share for "a select number" of creators. Google publishes no rev-share %, there is no IAP (Google aims to test it in 2027), and there is no developer fund.
- **Winners are hypercasual and casual mobile ports** from SayGames, Supersonic, Voodoo, CrazyLabs, Playgama and others. Brain puzzles, car/crash physics, store/tycoon sims and makeover games lead. RPG, strategy and multiplayer underperform.
- **Experience is polarised.** Scale publishers report tens of millions of plays and roughly $1–2 gCPM. A small indie who self-published reported a few thousand plays and single-digit dollars.

---

## 1. What it is, status, geography, discovery

| Item | Detail | Label |
|---|---|---|
| Definition | "Games that you can play directly on YouTube on all devices", free to play, history stored in YouTube History | Verified (YouTube Help) |
| Origins | Internal playtesting from June 2023. Premium-only experiment late 2023. First trial partners: Rovio, Voodoo, ZeptoLab, Homa, Azur, FRVR | Reported (TechCrunch 2023, MobileGamer.biz) |
| Broad launch | 28 May 2024, 75+ games (Angry Birds Showdown, Cut the Rope, Tomb of the Mask, Trivia Crack, Words of Wonders, Stack Bounce) | Verified (YouTube blog) / Reported (TechCrunch) |
| Launch markets | US, UK, Canada, Australia, India, Malaysia, Türkiye | Reported (MobileGamer.biz, 36Kr) |
| Expansion | 50+ markets incl. EU and Nordics, confirmed on LinkedIn by YouTube's Joel Jansson (games partnerships), reported 24–28 Sep 2026. No press release and no full country list | Reported (PocketGamer.biz, MobileGamer.biz) |
| Conflicting reach claims | "Hundreds of Playables in over 80 countries" (Android Authority, Oct 2026); "100+ countries" via a Google dev page (one secondary source) | Unverified |
| Sep 2025 | Playables in Live: creators can play Playables on livestreams with chat (Made on YouTube, 16 Sep 2025) | Reported (TechCrunch) |
| Dec 2025 | **Playables Builder** beta: a Gemini 3 tool that lets approved creators (US/CA/UK/AU) make games from text, image or video prompts. Launch creators: Sambucha, AyChristene, Gohar Khan, Mogswamp | Verified (youtube.com/playablesbuilder) / Reported (9to5Google, Engadget, Tubefilter) |
| Oct 2026 | Six educational Playables with Khan Academy, TED-Ed, Veritasium, Black Girls Code, The Jed Foundation | Reported (Android Authority, Shattered.io) |
| Nov 2026 | 24 accessibility tags added to help players find suitable games | Reported (Digital Citizen, Shattered.io) |
| Multiplayer | Historically single-player only. Multiplayer being tested in H2 2026 | Reported (Mediacube) |
| Discovery surfaces | Home-feed Playables shelf, the Playables destination (Explore menu, also called "Game Room"), Search results, a channel "Playables" tab, shareable per-game links. Users can demote the shelf via "Not interested" | Verified (YouTube Help, Playables FAQ) |
| Platforms | YouTube app on Android/iOS plus web. Ads serve only in the Android/iOS apps. Desktop playability was disputed in 2024 press | Verified (FAQ) / Reported |

**Related Google surfaces.** GameSnacks (Google's HTML5 games platform from Area 120, 2020) ran Stack Bounce before it came to Playables. **Google Playground** (an experimental AI game creator, early Oct 2026, with Google Play Games account login) and **Unity Spark** are adjacent AI-creation efforts [Reported, 36Kr]. I found no 2025–26 source describing a current "Google Play Games on web" HTML5 programme linked to Playables. Treat any link as Unverified.

## 2. Audience size and engagement

- **Playables-specific MAU/DAU: not published by Google** [Verified absence; confirmed by Shattered.io and the Playgama interview]. The underlying YouTube audience is about 2.5–2.7B monthly users [Reported, various], but that is not a Playables figure.
- Developer analytics show only total plays (7-day, 28-day, all-time) and, since mid-July 2026, age, gender and country splits. There is no session length, retention, DAU or MAU [Reported: Mediacube; Playgama via Defold].
- Title-level numbers (plays, not unique users):
  - Tall Man Run (Supersonic): ~106M plays by Sep 2026 [Reported, MobileGamer.biz]
  - Build A Queen, Snake Clash, Stealth Master: 90M+ plays combined, per YouTube [Reported, MobileGamer.biz quoting YouTube]
  - Playgama: 57M gameplays in June 2026 across ~50 titles [Reported, Defold interview]
  - Yes2Games (Halfbrick's Fruit Ninja, Jetpack Joyride, Dan the Man): 25.1M plays and 2.2M hours of playtime [Reported, PocketGamer.biz, 25 Nov 2026]
- Catalogue size: **1,477 games live** (up from 788) and **+1B new plays in 65 days** (1 Jul–4 Sep 2026), with +29.3% average growth for existing titles [Reported, Mediacube's "MC Play" vendor analytics]. PlayZap separately cites "about 450 games live" (Aug 2026) [Unverified; conflicts].
- Top new games by average plays/day (Mediacube, as of 4 Sep 2026) [Reported]: Tricky Twist: Brain Puzzle 394K, Crazy Flying Car 365K, Ragdoll Gun Shooter! 306K, Hypermarket 3D 286K, Racing Limits 282K, Dog Escape 274K, Hair Salon 266K.
- Long tail: new releases in Nov 2026 got ~1.6K plays in 3 days, ~9.3K in 10 days and ~2.7K in 6 days [Reported, Shattered.io].
- Demographics: 2.8% of one publisher's 28-day sessions came from players aged 65+ [Reported, Mediacube].

## 3. Developer access, tech and certification

- **Access: early access, gated.** You submit an interest form with a playable public build. If approved, you get the SDK, Test Suite, certification docs and the Developer Portal. Publishing needs Channel Manager permission on a channel onboarded to Playables, and releases go through a Partner Manager [Verified, Google dev docs]. A registered legal entity is required [Reported, Playgama].
- **Time to approval:** direct approval reportedly takes "3–6 months, not guaranteed" [Reported, Mediacube], or "weeks or months" [Reported, Playgama]. Going through a publisher takes 2–4 weeks [Playgama], with a best case of 3 business days [Mediacube]. One indie reported 18 business days including one rejection [Unverified, dredyson.com].
- **Tech stack:** any engine that exports web builds using standard rendering (WebGL/Canvas). Google lists BabylonJS, Cocos, Construct, Defold, melonJS, Phaser, PixiJS, PlayCanvas, React, three.js, Godot and Unity [Verified/Reported]. Phaser has an official template and tutorial. Unity web builds are heavy against the load limit [Reported, note.com dev].
- **Hard limits** [Verified, Google FAQ/SDK, plus Reported]:
  - Initial bundle ≤30 MiB before the `gameReady` signal (15 MiB recommended)
  - 512 MB JS heap, beyond which iOS Safari crashes
  - No external network calls: no CDNs, web fonts or third-party analytics. All data must be in the bundle and saves go through the SDK, not localStorage
  - Mouse input must work for all interactions
  - Pause and mute must be handled immediately
  - `gameReady` must be called only when the game is interactable
  - 200 games per channel cap
  - No off-platform monetization
  - Template games must be "significantly modified", and clones of third-party titles can be rejected
- **Review:** staged validation and certification across about 8 categories. Every update, including metadata and thumbnails, is re-reviewed, and only one release can be in review at a time [Verified, FAQ/Developer Portal]. Common rejection reasons are resize bugs on tablets, slow loads on mid-range Android and gameReady timing [Reported].
- No submission fee [Reported].

## 4. Monetization

- **Ads:** pre-roll is served automatically by YouTube. Interstitial (`requestInterstitialAd()`, at natural breaks only) and rewarded (`requestRewardedAd(id)`, opt-in, must not block progress) are added via the SDK and toggled in the Developer Portal. Ads show only to a subset of users in eligible regions, only in the mobile apps, and never to Premium members. A release that fails monetization checks has its ads turned off [Verified, Google monetization page and FAQ].
- **Revenue share:** "initial phase… piloting revenue sharing with a select number of Playable creators", with plans to align with broader YouTube monetization over time. **No % published, no payout schedule, no threshold** [Verified].
- Ad monetization testing began around March 2026 with selected developers in limited geographies [Reported, Playgama].
- Reporting: daily portfolio revenue with a 48h delay. A per-game preliminary report arrives on the 15th of the month for the previous full month, and a game must be live for the whole month to appear [Reported, Mediacube].
- Reported economics (vendor claims; all have a commercial interest):
  - gCPM about $1–2, or roughly $10K gross per 1M plays. Playgama games average about $3.1K/month and its best title made $15K net in month 1. The system is believed to run at "15–20% of eventual capacity" [Reported, Playgama via Defold]
  - Mediacube portfolio revenue grew about 10x from May to June 2026, with fill rate below 100% (AdSense infrastructure) and CPMs above comparable web portals because markets are tier-1 [Reported]
  - Publisher splits to developers: Playgama passes on 70–75% of *its* net [Reported]. This is the publisher's share, not Google's
  - One indie made $4.73 over 6 months on 3,247 plays [Unverified]
- **IAP:** none. Jansson said Google aims to "test IAP solutions during 2027" [Reported, MobileGamer.biz].
- **Developer fund:** none found for Playables. For comparison, Astrocade runs a $10M creator fund [Reported, 36Kr].

## 5. Top and notable games, studios and genres

- **Studios and publishers:**
  - Highlighted publishers: SayGames, Supercent, Supersonic, Voodoo, Playgama, TapNation, CrazyLabs [Reported, MobileGamer.biz]
  - Premium IP: Rovio (Angry Birds Showdown), ZeptoLab (Cut the Rope), Halfbrick via Yes2Games (Fruit Ninja, Jetpack Joyride), Trivia Crack, Words of Wonders
  - Aggregator/publishers: Mediacube, Playgama, Yes2Games
  - Also on the platform: PlayZap, a Web3 studio that published its first title Aug 2026
  - Educational partners: Khan Academy, TED-Ed, Veritasium
- **Genres that win** [Reported, Mediacube]:
  - Draw/escape brain puzzles (highest day-one play rates)
  - Car physics and crash sandboxes
  - Store/tycoon sims
  - Beauty/makeover games
  - Ragdoll shooters
  - Arcade racing and obstacle courses
  - Ported hypercasual "ad-famous" games (Tall Man Run, Snake Clash, Stealth Master)
- **Genres that lose:** RPG, strategy and multiplayer, because they need longer onboarding [Reported, Mediacube].
- **Oversaturation signals** [Inferred]: the catalogue nearly doubled (788 to 1,477) in a few months, dominated by hypercasual ports from the same few publishers. 2D arrow puzzles are "popular but almost all 2D" [Reported, Playgama]. The shelf is crowded with near-identical racing and sim clones, and new releases often get only thousands of plays.

## 6. Real developer and user posts

Note that genuine Reddit/HN threads did not surface in search, and the web-search budget ran out before more targeted queries could run. Some items below are vendor or self-published. Credibility caveats are flagged.

| # | Who / where | Quote | Numbers and lessons |
|---|---|---|---|
| 1 | Playgama + Green Train (Defold interview, 7 Sep 2026). https://defold.com/2026/09/07/Interview-Green-Train-Playgama/ | "Win your players in the first 30 seconds." / "There is no session length, no retention, and no DAU or MAU." | 57M gameplays in June 2026 across ~50 titles. ~$3.1K/month per game average, best title $15K net in month 1, gCPM $1–2. Keep initial load under 30 MB, plan monetization from day one, and bring a game proven on other portals because Playables analytics are thin. Moderation "catches even fairly obscure mistakes." |
| 2 | Mediacube (publisher blog, Jul–Nov 2026). https://mediacube.io/en/blog/youtube-playables-updates | Portfolio "fully monetized since April 2026" | Revenue about 10x from May to June 2026. Direct approval takes 3–6 months, while Mediacube's fastest was 3 business days. Four of its games are claimed to be in a top-10 grossing list. Self-promotional. |
| 3 | Yes2Games (LinkedIn post reported by PocketGamer.biz, 25 Nov 2026). https://www.pocketgamer.biz/yes2games-surpasses-25-million-plays-across-its-youtube-playables-portfolio/ | "We built Yes2SDK so that independent and third-party studios can reach these audiences too" | 25.1M plays and 2.2M hours of playtime (≈5.3 min per play, derived) for Halfbrick titles. Uses multi-portal distribution (Poki, CrazyGames, Yandex, GameDistribution). |
| 4 | PlayZap (X posts, Jul–Aug 2026, via cryptogames.gg). https://cryptogames.gg/playzap-says-its-first-youtube-playables-title-is-live/ | "Game #1 of many." / "our on-ramp to the biggest audience in gaming" | Submitted 16 Jul and live by mid-Aug, so about 4–5 weeks. No play numbers shared. |
| 5 | Solo Unity dev, 6-month case study (27 May 2026). https://dredyson.com/my-youtube-playables-and-unity-journey-what-i-learned-after-6-months-a-real-world-case-study-on-country-limitations-publishing-workflow-and-whether-its-actually-worth-it-for-indie-devel/ | "Playables is not a monetization platform. It's a distribution channel with severe limitations." | 3,247 plays, $4.73 ad revenue, 2m14s average session, ~35% bounce within 30s. 94% of plays from the US despite 12K subscribers. Only 6 of 50 surveyed subscribers had noticed the Playables tab. 18-business-day review with one rejection for slow load on mid-range Android. **Unverified**: hosted on an aggregator site, authorship unclear. |
| 6 | Japanese indie "akihiga" (note.com, 30 Aug 2026). https://note.com/akihiga0316/n/n1ea0d8683cb3?hl=en | Game "has not passed the review" (pending) | Ten Puzzle (Phaser, ~1.2 MB, all assets in code) was built and submitted in under 4 hours. It was hosted on itch.io first because the interest form requires a public playable URL. No reply yet when posted. |
| 7 | Japanese indie "SH-GAME" (note.com). https://note.com/shgame/n/n4078311af5c9?hl=en | Platform is "a place to experiment rather than a place to earn money" | Planned to apply. Ad toggles in the portal at the time only "measure developer interest in ad formats". The fetched page shows 2026 dates, but the content (Premium-only update) suggests an earlier 2023–24 write-up, so the date is Unverified. |
| 8 | Unity Discussions thread "YouTube Playables and Unity — did you try it?" (May 2026). https://discussions.unity.com/t/youtube-playables-and-unity-did-you-try-it/1720882 | OP: "only 7 countries are eligible". DragonCoder: the feature "doesn't seem to have become a big thing" | No numbers. Developers noted the country list had not grown in over a year (before the Sep 2026 expansion) and recommended hosting web builds directly. Other posters flagged the OP as possibly AI-written. |
| 9 | User reaction (GSMArena comments; PC Gamer opinion) | Games "incredibly gimmicky… available elsewhere for free" / "Just like nobody asked for" | Sentiment is lukewarm among enthusiasts. Shelf demotion via "Not interested" is the only control. |

**Pattern** [Inferred]: scale publishers with ready-made hypercasual libraries get tens of millions of plays and meaningful ad revenue. Solo indies face gated access, country limits and near-zero discoverability.

## 7. Marketing and distribution tactics that worked

- **Go through an approved publisher or aggregator** (Playgama, Mediacube, Yes2Games). Access drops from months to weeks, and you get the monetization pilot, the Test Suite QA, and a ranking boost from portfolio scale [Reported].
- **Port games already proven on web portals** (Poki, CrazyGames) or ad-famous mobile hypercasual titles. The concepts are pre-validated, and Playables gives no retention data to iterate with [Reported, Playgama; Inferred from top-title list].
- **Optimise the first 30 seconds and the load time** (≤15 MiB recommended). Day-one play rate seems to drive shelf placement [Reported, Mediacube; Inferred].
- **Use your own channel:** the channel Playables tab plus devlogs. One indie saw 8–12% video-to-player conversion, but geo-restriction capped it [Unverified].
- **Creator tie-ins:** Playables in livestreams (Sep 2025), creator-built games via Playables Builder, and educational creator partnerships (Veritasium, TED-Ed) [Reported].
- **Accessibility tags** (Nov 2026) are a new metadata lever for discovery [Reported].
- **Paid UA:** no evidence of paid UA into Playables; no ad product targets it [Not found].

## 8. Gaps and opportunities

1. **Video-native game formats** [Inferred]: there's room for games that use YouTube's strengths, such as video-reactive trivia, creator-branded games, games playable during livestreams, and companion games for channels or shows. Playables in Live and Playables Builder show YouTube wants this, but the catalogue is still dominated by generic mobile ports.
2. **Mid-core and meta-progression games** [Inferred]: RPG, strategy and multiplayer underperform today because of onboarding friction. With multiplayer testing (H2 2026) and IAP tests (2027), short-session mid-core games with fast onboarding could get ahead before saturation. Being early to IAP is an opportunity.
3. **New markets and older audiences** [Inferred from Reported]: the EU/Nordics rollout (Sep 2026) opened tier-1 markets with high CPMs and little localised content. There's also a measurable 65+ cohort, so brain/word/solitaire games and localised word games are underserved relative to racing and makeover clones.
4. **Educational and family content** [Reported/Inferred]: YouTube is commissioning educational Playables (Oct 2026), which signals editorial interest.
5. **Tooling and services** [Inferred]: devs lack analytics (no retention/DAU) and have strict bundle/no-network rules. There's a market for Playables-ready SDK wrappers, size optimisers and certification QA (e.g. the Yes2SDK MCP issue tracker).
6. **Common complaints** [Reported]: gated access with slow or no reply, country restrictions (until Sep 2026), opaque rev share, thin analytics, delayed per-game revenue (30–75 days), re-review of every metadata change, and users not noticing the tab.

## 9. Risks

- **Policy and opacity:** revenue share is an unpublished pilot and could change. Ads reach only a subset of users and exclude Premium members. Any monetization-check failure switches ads off [Verified].
- **Platform dependence and Google's track record:** Google has a history of sunsetting gaming bets (Stadia, the "S word" in PC Gamer coverage). The expansion came via LinkedIn rather than an official announcement, and the feature is still labelled "experimental" in the Help Center [Verified/Reported].
- **Discoverability:** the catalogue roughly doubled in 2026. Discovery is algorithmic shelf and search, the long tail gets thousands of plays, users can demote the shelf, and awareness is low [Reported/Unverified].
- **Payout timing and cash flow:** a game must be live a full calendar month before it appears in reports, so first revenue can take about 45–75 days [Reported].
- **Technical lock-in:** the SDK save system and no external calls mean no own analytics, no cross-platform accounts and no off-platform monetization [Verified].
- **IP and clones:** template and clone rejection rules exist, but the shelf is full of look-alike hypercasual games. Enforcement risk is asymmetric for small devs [Verified/Inferred].
- **AI-generated competition:** Playables Builder (Gemini 3) and Google Playground lower the bar for creator-made games and could flood the catalogue [Reported/Inferred].

## Data not found

- Official Playables MAU/DAU, sessions, retention or total plays from Google.
- Official revenue-share %, payout schedule or thresholds.
- A full list of the 50+ markets, and resolution of the 50+ vs 80+ vs 100+ country claims.
- Genuine Reddit r/gamedev or r/IndieDev and Hacker News threads with numbers (none surfaced; search budget exhausted).
- Lifetime play totals for launch titles such as Stack Bounce and Angry Birds Showdown.
- Any current Google Play Games on web HTML5 programme linked to Playables.

## Sources

- https://developers.google.com/youtube/gaming/playables
- https://developers.google.com/youtube/gaming/playables/support/faq
- https://developers.google.com/youtube/gaming/playables/reference/monetization
- https://developers.google.com/youtube/gaming/playables/reference/getting_started
- https://developers.google.com/youtube/gaming/playables/reference/sdk
- https://developers.google.com/youtube/gaming/playables/developer_portal
- https://developers.google.com/youtube/gaming/playables/certification/requirements
- https://developers.google.com/youtube/gaming/playables/support/contact
- https://support.google.com/youtube/answer/14328604
- https://blog.youtube/news-and-events/youtube-playables/
- https://www.youtube.com/playablesbuilder/
- https://developers.google.com/gamesnacks
- https://techcrunch.com/2023/09/06/youtube-confirms-its-testing-a-games-offering-called-playables/
- https://techcrunch.com/2024/05/28/youtubes-free-games-catalog-playables-rolls-out-to-all-users
- https://techcrunch.com/2025/09/16/youtube-live-gets-a-major-update-introduces-dual-format-streaming-minigames-and-more/
- https://www.pocketgamer.biz/youtube-playables-are-out-now-with-over-75-games-available
- https://www.pocketgamer.biz/youtube-playables-expands-to-more-than-50-markets-including-the-eu-and-nordics/
- https://www.pocketgamer.biz/youtube-launches-ai-powered-playables-builder-to-let-creators-make-games
- https://www.pocketgamer.biz/yes2games-surpasses-25-million-plays-across-its-youtube-playables-portfolio/
- https://mobilegamer.biz/youtube-has-quietly-rolled-out-playables-across-europe/
- https://eu.36kr.com/en/p/4027861725614465
- https://shattered.io/youtube-playables-50-markets-zero-iap-2026/
- https://tech-insider.org/youtube-playables-50-markets-eu-nordics-2026/
- https://androidauthority.com/youtube-playables-educational-games-3729351
- https://www.digitalcitizen.life/youtube-playables-adds-24-accessibility-tags-to-help-players-find-suitable-games/
- https://9to5google.com/2025/12/23/youtube-playables-builder/
- https://www.engadget.com/ai/youtube-is-letting-creators-make-playable-games-with-a-gemini-3-tool-195500318.html
- https://www.tubefilter.com/2025/12/17/youtube-playables-video-games-gemini-ai-sambucha/
- https://mediacube.io/en/blog/youtube-playables-updates
- https://mediacube.io/en/blog/youtube-playables-game-mechanics
- https://mediacube.io/en/blog/youtube-playables-monetization
- https://defold.com/2026/09/07/Interview-Green-Train-Playgama/
- https://www.impulsemediahub.com/blog/youtube-playables-game-distribution-guide/
- https://playgama.com/publish-your-game-on-youtube-playables/
- https://cryptogames.gg/playzap-says-its-first-youtube-playables-title-is-live/
- https://dredyson.com/my-youtube-playables-and-unity-journey-what-i-learned-after-6-months-a-real-world-case-study-on-country-limitations-publishing-workflow-and-whether-its-actually-worth-it-for-indie-devel/
- https://discussions.unity.com/t/youtube-playables-and-unity-did-you-try-it/1720882
- https://note.com/akihiga0316/n/n1ea0d8683cb3?hl=en
- https://note.com/shgame/n/n4078311af5c9?hl=en
- https://phaser.io/tutorials/creating-youtube-playables-with-phaser
- https://github.com/yes2games/yes2sdk-mcp/issues/78
- https://www.pcgamer.com/just-like-nobody-asked-for-youtube-is-reportedly-testing-in-app-and-in-site-gaming
- https://www.gsmarena.com/newscomm-60709.php
- https://www.youtube.com/watch?v=0ZaimnthfvE (video "I Published 3 Indie Games on YouTube Playables…"; content could not be retrieved)

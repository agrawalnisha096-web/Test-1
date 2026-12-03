# Meta / Facebook Instant Games: platform research

*Research date: 2026-12-03. Part of a market study on mini games / mini apps inside larger platforms.*

**Labels:** **Verified** = Meta's own docs or blog. **Reported** = press, a third party or a vendor. **Unverified** = a single low-authority source, or a figure I could not trace to a primary source.

**Research limits:** Reddit could not be fetched, and Medium returned 403. The web-search budget ran out partway through, so the developer-post section leans on trade press, Hacker News and Meta-published case studies. It is thin for 2025–2026 first-person indie accounts. Several Meta doc pages came back only as summaries from a fetch tool (noted where relevant).

---

## Summary

- **Status (Dec 2026):** Instant Games (HTML5 games on Facebook, launched 2016) is still Meta's only actively supported game platform on Facebook. In 2025–26 Meta consolidated hard:
  - **Web/Canvas Games (from 2007)** were sunset on **Sept 30, 2026**.
  - All games had to move to **"Zero Permissions" (NEZP)**, a no-login, privacy-limited connection mode on SDK v8.0. This was mandatory for new games from Aug 1, 2025 and for existing ones by Aug 31 or Sept 30, 2026.
  - **Rewarded Interstitial ads** were deprecated (Nov 2025) and removed (Apr 2026).
  - The **PQC metric gate** for the Play Tab was deprecated, and new quality guidelines took effect **May 1, 2026**.
- **Audience:** Meta publishes no current Instant Games MAU. Third-party figures range from **250M to 350M monthly players**; both are unverified. The last firm Meta-era figures are old: 800M monthly "gaming" users in 2018 and 700M+ in 2020, both counting video and groups as well as play.
- **Money:**
  - On IAP, Meta takes **30%** on facebook.com web (Verified, FAQ). Its cut on Android native was waived from 2018 (Reported).
  - **IAP on the native Facebook iOS app arrived in Sept 2024** (Reported).
  - Ads run through Audience Network: rewarded, interstitial and banner.
  - The proven businesses are ad-led casual portfolios (FRVR, Softgames) plus paid UA via **Click-to-Play ads**.
- **Distribution reality:** Organic discovery goes **Play Lab** (no organic surfacing) → **Play Tab** (Gaming tab, Feed, editorial). Developers since 2018 report "an initial burst for a day, then very little after." Durable growth comes from social loops (challenges, tournaments, Groups) and paid Click-to-Play.
- **Big picture:** It is a mature, shrinking-attention platform where Meta keeps cutting surface area. It is still viable for portfolio studios running UA arbitrage, but risky as a primary bet for indies.

---

## 1. What it is, current status, discovery

**What it is.** Instant Games are HTML5 games built on the `FBInstant` JS SDK. They run with no install in:
- the Facebook app on iOS and Android
- facebook.com on desktop (facebook.com/gaming)
- Messenger

(Verified: [FAQ](https://developers.facebook.com/documentation/games/build/faq); [What are Instant Games](https://developers.facebook.com/documentation/games/overview/what-are-instant-games).) The FAQ also lists the Facebook Gaming app on Android, but that standalone app was shut down in Aug 2022 ([Wikipedia](https://en.wikipedia.org/wiki/Facebook_Gaming)), so this part of the FAQ looks stale.

**Timeline:**

| Date | Event | Label |
|---|---|---|
| Nov 2016 | Launch in Messenger and News Feed with ~17 titles, no monetization | Reported ([PocketGamer.biz](https://www.pocketgamer.biz/facebook-instant-games-one-year-on/), [Game Developer 2017](https://gamedeveloper.com/business/developers-share-insights-on-designing-for-facebook-instant-games)) |
| May 2017 | Worldwide Messenger rollout, 50 titles | Reported ([TechCrunch](https://techcrunch.com/2017/05/02/messenger-games/)) |
| Mar 2018 | Open to all developers | Reported ([TechCrunch](https://techcrunch.com/2018/03/15/facebook-opens-instant-games-to-all-developers)) |
| May 2018 | IAP on Android and web, 30% Facebook cut | Reported ([TechCrunch](https://techcrunch.com/2018/05/01/in-app-purchases-are-coming-to-facebooks-instant-games-on-android-and-the-web)) |
| Aug 2018 | Facebook drops its 30% on Android; Google's cut only | Reported ([Game Developer](https://www.gamedeveloper.com/business/facebook-removes-its-revenue-share-from-instant-games-on-android), [VentureBeat](https://venturebeat.com/games/facebook-will-forego-30-share-of-instant-games-revenue-on-android/)) |
| Jul 2019 | Gameplay leaves the new Messenger iOS app and moves to the Facebook Gaming tab; Messenger kept for bots and thread updates | Reported ([Pocket Gamer](https://www.pocketgamer.com/news/instant-games-will-no-longer-be-playable-on-facebook-messenger)) |
| Aug 2022 | Standalone Facebook Gaming app shut down; games stay in the main app's Gaming tab | Reported ([Wikipedia](https://en.wikipedia.org/wiki/Facebook_Gaming)) |
| Nov 3, 2023 | New distribution model: **Play Tab** vs **Play Lab** | Verified ([Meta blog](https://developers.facebook.com/blog/post/2023/11/03/new-distribution-model-for-instant-games/)) |
| Sept 16, 2024 | IAP in the native Facebook **iOS** app | Reported ([PocketGamer.biz](https://www.pocketgamer.biz/remember-facebook-instant-games-its-back/)) |
| Jul 31, 2025 | Zero Permissions GA plus SDK v8.0. New games must use it from Aug 1, 2025. Web Games sunset and legacy connection end on **Sept 30, 2026**. Messenger Calls NEZP in beta | Verified ([Meta blog](https://developers.facebook.com/blog/post/2025/07/31/web-and-instant-games-changes/)); Reported ([PPC Land](https://ppc.land/meta-announces-web-games-sunset-by-september-2026/)) |
| Nov 15, 2025 | Rewarded Interstitial Ads API deprecated (returns NO_FILL) | Verified per search excerpt of [changelog](https://developers.facebook.com/documentation/games/whats-new/changelog/); page did not render for me |
| Apr 14, 2026 | RIA API removed from the SDK | Same as above |
| May 1, 2026 | Updated game quality guidelines take effect. Changelog says PQC deprecated: passing quality review makes a game Play Tab-eligible | Verified per search excerpt ([quality guidelines](https://developers.facebook.com/documentation/games/launch/reviews/quality-guidelines), changelog) |
| Jun 2026 | Legacy `/docs/games` documentation deprecated in favour of a new docs site | Verified per search excerpt ([Facebook Games docs](https://developers.facebook.com/docs/games)) |
| Aug 31 / Sept 30, 2026 | NEZP migration deadline. The changelog says Aug 31 and the blog says Sept 30 | Verified (conflict between two Meta sources) |

**Zero Permissions (NEZP):**
- Players start without a blocking permissions screen.
- Games cannot request identifying data. Names and photos appear only through Meta-rendered overlays.
- Developers had to delete stored names and profile pictures but could keep player IDs and progress.
- The built-in Global Leaderboards API is deprecated for NEZP games, so developers host their own.
- Meta claims "approximately twice as many players" pass the loading step, and some integrations saw "up to 70%" higher daily engagement. (Verified as Meta's claim; not independently checked. Sources: [Meta blog](https://developers.facebook.com/blog/post/2025/07/31/web-and-instant-games-changes/), [NEZP overview](https://developers.facebook.com/documentation/games/build/zero-permissions/overview), [PPC Land](https://ppc.land/meta-announces-web-games-sunset-by-september-2026/).)

**Discovery surfaces** (Verified, [Discovery doc](https://developers.facebook.com/documentation/games/acquire/discovery)):
- **Gaming tab:** Recently Played, Popular, New, Recommended, Trending; category filters; search
- **News Feed:** friend activity, Share API posts
- **Messenger:** game messages and friend challenges
- **Notifications:** tournament invites, friend activity
- **Facebook search**
- **Game Pages:** with a "Play Game" button
- **Groups**
- **Paid Click-to-Play ads**

Play Lab games get no organic or editorial distribution. They grow through paid UA, social sharing and search only ([Meta blog 2023](https://developers.facebook.com/blog/post/2023/11/03/new-distribution-model-for-instant-games/)).

**Instagram / WhatsApp / Horizon:**
- Meta's Instant Games docs do not list Instagram or WhatsApp as surfaces (Verified, absence in the overview page).
- I found no evidence of a live Instagram or WhatsApp game platform in 2025–26 (Unverified; not deeply searched after the search budget ran out).
- Meta Horizon web/mobile worlds were not researched for lack of search budget. Treat them as an open item.

## 2. Audience size and engagement

| Figure | Date | Label / source |
|---|---|---|
| "Billions of monthly active users" on Facebook (no games figure given) | current docs | Verified, but not a games metric ([overview](https://developers.facebook.com/documentation/games/overview/what-are-instant-games)) |
| **350M+** people play Instant Games monthly; 900M+ engage with gaming content; 230M users in 630K gaming Groups | 2025 vendor wiki | Unverified ([Playgama wiki](https://wiki.playgama.com/playgama/guides/platform-launch)) |
| **250M+** monthly Instant Games players | 2026 agency guides | Unverified (iLogos guide via search excerpt; page returned 429) |
| Instant Games market US$3.1B (2025) → $7.6B (2032) | analyst estimate quoted by a vendor | Unverified ([Playgama wiki](https://wiki.playgama.com/playgama/guides/platform-launch)) |
| 700M+ people play games, watch gaming video or join gaming groups | Jan 2020 | Reported, Facebook-sponsored ([PocketGamer.biz](https://www.pocketgamer.biz/developer-spotlight-tips-for-success-with-instant-games/)) |
| 800M monthly "gaming" users (broad definition) | Apr 2018 | Reported ([Wikipedia](https://en.wikipedia.org/wiki/Facebook_Gaming), [VentureBeat](https://venturebeat.com/games/facebook-hits-800-million-monthly-gamers-up-from-650-million-a-year-ago)) |
| Top-10 Instant Games had ~3M–10M players each; Snake Mania +2.2M players in 7 days | Feb–Mar 2018 | Reported ([Deconstructor of Fun](https://www.deconstructoroffun.com/blog/2018/3/6/facebook-instant-games-designing-games-for-chat)) |
| Endless Lake: 12M players in 3 weeks, 500K+ DAU | 2017 | Reported ([Game Developer](https://gamedeveloper.com/business/developers-share-insights-on-designing-for-facebook-instant-games)) |
| Basketball FRVR played 4.2B+ times | ~2018 | Verified as Meta's success story ([FRVR story](https://developers.facebook.com/success-stories/frvr/)) |

**Engagement notes:**
- Meta says players arriving from social entry points (such as Messenger) retain better ([Gaming Insights](https://developers.facebook.com/documentation/games/tools/gaming-insights.md), Verified via search excerpt).
- Meta's own best-practice doc calls first-session-to-return "the biggest challenge" ([best practices](https://developers.facebook.com/documentation/games/overview/best-practices.md)).
- **Missing:** no current official Instant Games MAU or DAU, no session-length data, no 2025–26 top-game player counts.

## 3. Developer access: SDK, review, limits

- **SDK:** `FBInstant` JS SDK, **v8.0** with Zero Permissions. Engines include Phaser, Cocos Creator, Construct, PlayCanvas, Defold and Unity WebGL; Meta works with Unity on integration ([PPC Land](https://ppc.land/meta-announces-web-games-sunset-by-september-2026/)). Third-party bridge SDKs such as Playgama Bridge also exist.
- **Steps** (Verified, FAQ): create an app, add the Instant Games product, upload a ZIP under Web Hosting, then submit for review. Meta says most reviews take **5–7 business days**.
  - In 2018, developers reported **4–6 week** delays ([Game Developer, O'Nolan](https://www.gamedeveloper.com/programming/working-with-facebook-instant-games)).
- **Gates:**
  - Business Verification
  - App Review, including the `Instant Games Zero Permission Access` permission ([feature reference](https://developers.facebook.com/documentation/development/features-reference/instant-games-zero-permission-access))
  - Quality Review against seven criteria
  - then Game Launch into Play Lab or Play Tab ([quality guidelines](https://developers.facebook.com/documentation/games/launch/reviews/quality-guidelines.md))
  - A vendor describes a further "Approved Partner Program" review. It says a rejection locks a studio out for 180 days, and a game graduates to Play Tab at **5,000+ DAU and either 15% D1 retention or US$10K+ monthly revenue**. This is **Unverified**, and Meta's changelog now says PQC metric thresholds are deprecated ([Playgama wiki](https://wiki.playgama.com/playgama/guides/platform-launch)).
- **Limits** (Verified, FAQ and best practices):
  - Max bundle **400 MB**; initial bundle recommended under **5 MB**; load target under **3 s**
  - Interstitials no more than once per **30 s**, never during active gameplay or at game start
  - Tutorial under 30 s
- **Common rejection reasons:**
  - missing pause, mute or back controls
  - ads placed badly
  - performance problems
  - clones or names that mislead players into thinking it is another game
  - cross-promotion on title or game-over screens

## 4. Monetization

| Item | Detail | Label |
|---|---|---|
| IAP revenue share | Facebook takes **30%** of IAP (facebook.com web) | Verified ([FAQ](https://developers.facebook.com/documentation/games/build/faq)) |
| Android native IAP | Facebook waived its 30% in Aug 2018; Google Play's cut applies (before that devs netted ~49%) | Reported ([Game Developer](https://www.gamedeveloper.com/business/facebook-removes-its-revenue-share-from-instant-games-on-android)) |
| iOS native IAP | Live since Sept 16, 2024. The 2025 Meta post cites "IAP parity" across mobile apps. iOS fee split not published in sources I found | Reported ([PocketGamer.biz](https://www.pocketgamer.biz/remember-facebook-instant-games-its-back/)); Verified for parity ([Meta blog](https://developers.facebook.com/blog/post/2025/07/31/web-and-instant-games-changes/)) |
| Ads | Audience Network: rewarded video (highest eCPM per Meta), interstitial, banner. **Rewarded Interstitial removed Apr 2026** | Verified (FAQ; changelog excerpt) |
| eCPM / ARPDAU | Not published. FRVR said its eCPM and ARPDAU were "comparable" to mobile | Verified as Meta's claim only ([FRVR story](https://developers.facebook.com/success-stories/frvr/)) |
| Payouts | Through App Dashboard → Monetization → Payouts on Meta's standard schedule; needs a valid payment account. Thresholds and methods not on public pages | Verified ([FAQ](https://developers.facebook.com/documentation/games/build/faq)) |
| Model mix | Over half of devs use hybrid IAA+IAP (Facebook-commissioned survey of 173, Apr 2019); Meta still recommends a hybrid | Reported ([PocketGamer.biz 2020](https://www.pocketgamer.biz/developer-spotlight-tips-for-success-with-instant-games/)); Verified ([best practices](https://developers.facebook.com/documentation/games/overview/best-practices.md)) |

**Quotes on what iOS IAP changed:**
- Softgames CEO Alexander Krug (2024): iOS IAP is a "game-changer", and instant games "can finally match some of the revenue potential of native games" ([PocketGamer.biz](https://www.pocketgamer.biz/remember-facebook-instant-games-its-back/)).
- The 2026 vendor wiki says well-tuned titles reach "five- or six-figure annual revenue" (Unverified).

## 5. Top and notable games, studios, genres, saturation

**Studios** (Reported unless noted):
- FRVR (Basketball FRVR, "seven digits" a year in ad revenue; Verified as Meta's claim)
- Softgames (named by Meta as "one of the largest Instant Games developers")
- Game Closure / Blackstorm (EverWing, Tsum Tsum)
- Zynga (Words With Friends)
- Miniclip (8 Ball Pool)
- Lotum (4 Pics 1 Word; turn-based word games)
- Ubisoft
- Moonfrog, SundayToz and Knock Knock (GDC 2019 panel)
- Nordeus (Golden Boot)
- Spil (Endless Lake)
- MAG Interactive (Wordalot)
- Supergene, Qublix and Fox Cub Games (2025-era Meta case studies)

Sources: [case studies](https://developers.facebook.com/documentation/games/overview/case-studies), [GDC Vault 2019](https://gdcvault.com/play/1026120/Instant-Games-Finding-Instant-Success), [Deconstructor of Fun](https://www.deconstructoroffun.com/blog/2018/3/6/facebook-instant-games-designing-games-for-chat), [Apptopia](https://apptopia.com/en/insights/facebook-messenger-instant-games-are-gaining-traction-are-you-ready/).

**Winning genres:**
- casual arcade and sports (one-tap)
- puzzle and match-3
- word and trivia
- turn-based friend games (pool, word games)
- io-style stranger-matchmaking games (Snake Mania)
- light social casino
- co-op "group raid" games

Meta's docs say turn-based and challenge mechanics "thrive" because each turn is a new touchpoint (Verified via search excerpt, [Building Social Games](https://developers.facebook.com/documentation/games/retain/building-social-games.md)). Licensed retro ports (Pac-Man, Galaga, Space Invaders) spiked and then faded within a year (Reported).

**Saturation:**
- The platform had fewer than 200 games in May 2018 (Reported, Apptopia). Thousands of casual HTML5 titles are now syndicated across portals (Unverified estimate; no current count found).
- The top of the catalogue is dominated by portfolio publishers running UA.
- **No 2025–26 top-games chart was found.** Meta publishes none, and I found no third-party tracker.

## 6. Real developer and user posts

| # | Who / where | Date | Quote | Numbers and lessons |
|---|---|---|---|---|
| 1 | Conor O'Nolan, indie (*Classic TV Comedy Quiz*), [Game Developer blog](https://www.gamedeveloper.com/programming/working-with-facebook-instant-games) | Aug 2018 | Devs "get an initial burst for a day, then very little after"; sharing is "the only way to promote without spending money" | 4–6 week review queues; IAP net ~49% on Android at the time; "spending 2c to earn 4c a player is a fine business model." Lesson: organic discovery is weak, so plan paid UA or a viral loop from day one. |
| 2 | Adam Telfer, Chatterbox Games, [Deconstructor of Fun](https://www.deconstructoroffun.com/blog/2018/3/6/facebook-instant-games-designing-games-for-chat) and [Medium](https://medium.com/chatterboxgames/the-challenge-opportunity-with-messenger-games-b132af92dee7) | Mar 2018 | "Many of the best practices of mobile don't apply to messenger games." Retention is "lower than mobile" with no home icon or push | Top-10 games had 3–10M players. Lessons: design for chat rather than porting; group raids beat turn-based waits; bots that spam drop off. |
| 3 | Chris Benjaminsen, founder of FRVR, [Meta success story](https://developers.facebook.com/success-stories/frvr/) | ~2018 | "Reach players where they have already decided they want to spend time" | Basketball FRVR 4.2B plays, "over seven digits" a year in ad revenue. Lesson: short sessions plus Audience Network ads plus a leaderboard bot. (Meta-published, so promotional.) |
| 4 | Alexander Krug, CEO of Softgames, [PocketGamer.biz](https://www.pocketgamer.biz/remember-facebook-instant-games-its-back/) | Nov 2024 | iOS IAP "could reshape the gaming landscape" | Lesson: iOS IAP made deeper, IAP-led instant games viable. Softgames' Meta case study credits Click-to-Play plus Audience Network for positive ROAS. |
| 5 | Matt Bromberg, then Zynga COO, quoted in [PocketGamer.biz](https://www.pocketgamer.biz/remember-facebook-instant-games-its-back/) | 2018 | Facebook "has had some starts and stops on this platform"; Zynga "pulled back from supporting it in a major way" | Lesson: platform-commitment risk made a large studio pull back despite hits. |
| 6 | Tung Nguyen-Khac (Spil), Kaj Nygren (MAG), Ernestine Fu (Blackstorm), [Game Developer](https://gamedeveloper.com/business/developers-share-insights-on-designing-for-facebook-instant-games) | Jul 2017 | MAG moved from C# to HTML5 to hit size limits | Endless Lake: 12M players in 3 weeks, 500K+ DAU, but no monetization hooks at launch. Lesson: launch-window featuring is huge but temporary. |
| 7 | Aaron Fothergill, Strange Flavour, via [Apptopia](https://apptopia.com/en/insights/facebook-messenger-instant-games-are-gaining-traction-are-you-ready/) | May 2018 | Warned of "lock-in": more followers means higher ad costs to reach them | Lesson: dependence on Meta's paid reach compresses margins. |
| 8 | Ubisoft, Lotum and Game Closure devs, [PocketGamer.biz](https://www.pocketgamer.biz/developer-spotlight-tips-for-success-with-instant-games/) (Facebook-sponsored) | Jan 2020 | Lotum's best games are turn-based with notifications | Lessons: tournaments keep committed players; constant A/B testing; Groups as a feedback forum; rewarded video as a "gateway" to IAP. |
| 9 | HN user schnevets, [Hacker News](https://news.ycombinator.com/item?id=23179865) | May 2020 | "Their documentation has been difficult so far" | Lesson: DX friction for hobbyists. |
| 10 | GDC 2019 panel (Zynga, Knock Knock, Moonfrog, SundayToz), [GDC Vault](https://gdcvault.com/play/1026120/Instant-Games-Finding-Instant-Success) | 2019 | n/a (talk) | Studio lessons on social features and lifecycle; the paired [lifecycle guide](https://developers.secure.facebook.com/docs/games/instant-games/guides/lifecycle/) covers the technical side. |

**Gap:** I found no 2025–26 first-person indie postmortem with revenue numbers. Reddit was unreachable, Medium returned 403, and the search budget ran out. An X post by VuVuu Inc. ([link](https://x.com/IncVuvuu/status/1992318601131593938)) shows indie-games revenue of $4.5K (2024) → $64.6K (2025), but it does not say the revenue came from Instant Games, so it is excluded as evidence.

## 7. Marketing and distribution tactics that worked

1. **Paid Click-to-Play (C2P) ads with App Event Optimization**, funded by Audience Network ad revenue: an LTV > CPI arbitrage. Softgames reached positive ROAS across titles, and Qublix targeted likely purchasers. (Verified as Meta case studies, no numbers: [case studies](https://developers.facebook.com/documentation/games/overview/case-studies).) Also used to push Play Lab titles toward Play Tab.
2. **Social contexts:**
   - friend challenges and turn-based play in Messenger threads
   - `getConnectedPlayersAsync` friend leaderboards
   - showing the friend's score first when a notification opens the game (Verified, [best practices](https://developers.facebook.com/documentation/games/overview/best-practices.md))
3. **Tournaments:** time-limited competitive events surfaced through notifications and Feed. Game Closure used them to keep its "committed" players.
4. **Share API "best moment" posts** to Feed with a play call-to-action.
5. **Community:** a dedicated Facebook Group and community overlays (Fox Cub Games); Ubisoft used Groups for feedback.
6. **Re-engagement:**
   - Messenger bot or notification sequences. A vendor suggests 24/72/168 h (Unverified).
   - Knock Knock's personalized notifications to lapsed players (Meta case study)
   - Asking players to add a shortcut and enable notifications
7. **Zero Permissions migration itself.** Removing the login wall reportedly doubles load-step completion (Meta claim).
8. **Store-page basics:** a 2–3 word name, a 15–30 s preview video with a hook in the first 2–3 s, and an icon readable at 50×50 px ([discovery doc](https://developers.facebook.com/documentation/games/acquire/discovery)).

## 8. Gaps and opportunities

1. **Social-native multiplayer built for NEZP and Messenger Calls.** Most catalogue titles are single-player HTML5 ports. Meta is pushing NEZP social overlays, friend challenges and in-call play (Messenger Calls NEZP). Async friend and group co-op games ("group raids") have historically retained best and are under-supplied (Inferred from sources 2, 8 and Meta docs).
2. **IAP-led midcore and casual on iOS.** iOS IAP (Sept 2024) plus "IAP parity" (2025) means deeper economies are newly possible. Meanwhile, removing Rewarded Interstitial (2026) cuts some ad yield. A hybrid IAP-first instant game has a window before portfolio studios catch up (Inferred).
3. **Migration casualties and re-hosting.** The Sept 2026 Web/Canvas sunset and the forced NEZP migration likely dropped legacy titles and audiences (classic Canvas social games). There is room for re-launches, remasters or acquisitions of orphaned IP, and for migration tooling or services (Inferred; I found no count of games removed).
4. **Tooling and services:** cross-portal SDK bridges (one build for Facebook, CrazyGames, Poki, Telegram and others), own-backend leaderboards now that the Global Leaderboards API is gone, and UA/LTV analytics for C2P (Inferred).
5. **Data gaps that are themselves an opening:** no public charts, MAU or eCPM benchmarks. A tracker or benchmark report would be novel (Inferred).

## 9. Risks

- **History of deprioritisation:**
  - Messenger gameplay removed in 2019
  - Gaming app shut in 2022
  - Gameroom retired
  - Web/Canvas Games sunset in 2026
  - Global Leaderboards API, Rewarded Interstitials and PQC all deprecated in 2025–26
  - the creator/streaming programme reportedly wound down (Unverified)

  Zynga publicly "pulled back" in 2018. Expect API churn and forced migrations on 12–14-month notice.
- **Discovery dependence:** Play Lab gets zero organic distribution. Organic bursts fade within days, so growth leans on paying Meta for C2P. That is margin compression and "lock-in" (Fothergill).
- **Data and privacy:** NEZP removes access to player names and pictures and forces deletion of stored PII, which limits CRM and off-platform re-marketing.
- **Policy and review:** clone and misleading-name rules, ad-placement rules and quality review can block, suspend or remove titles. Historical review queues ran up to 4–6 weeks. The vendor-reported 180-day lockout is Unverified.
- **Payouts and fees:** 30% on web IAP. iOS fee terms and payout thresholds are not public on the pages checked. Ad yield is opaque, with no eCPM benchmarks published.
- **Documentation churn:** the docs moved in 2026, and Meta pages contradict each other (FAQ still lists the defunct Gaming app; NEZP deadline Aug 31 vs Sept 30, 2026).

## Data not found

- An official current Instant Games MAU/DAU (third-party 250–350M is unverified)
- The 2025–26 top-games or top-studios ranking
- eCPM, ARPDAU and payout thresholds
- iOS IAP fee split
- Number of games removed at the Sept 2026 sunset
- Instagram, WhatsApp or Horizon game status
- 2025–26 indie postmortems with revenue figures

---

## Sources

- https://developers.facebook.com/blog/post/2025/07/31/web-and-instant-games-changes/
- https://developers.facebook.com/documentation/games/whats-new/changelog/
- https://developers.facebook.com/documentation/games/build/faq
- https://developers.facebook.com/documentation/games/build/faq.md
- https://developers.facebook.com/documentation/games/overview/what-are-instant-games
- https://developers.facebook.com/documentation/games/overview/best-practices.md
- https://developers.facebook.com/documentation/games/overview/case-studies
- https://developers.facebook.com/documentation/games/acquire/discovery
- https://developers.facebook.com/documentation/games/tools/gaming-insights.md
- https://developers.facebook.com/documentation/games/retain/building-social-games.md
- https://developers.facebook.com/documentation/games/launch/reviews/quality-guidelines
- https://developers.facebook.com/documentation/games/launch/reviews/quality-guidelines.md
- https://developers.facebook.com/documentation/games/build/zero-permissions/overview
- https://developers.facebook.com/documentation/games/build/zero-permissions/onboarding-and-migration/canvas-game-migration
- https://developers.facebook.com/documentation/development/features-reference/instant-games-zero-permission-access
- https://developers.facebook.com/docs/games
- https://developers.facebook.com/blog/post/2023/11/03/new-distribution-model-for-instant-games/
- https://developers.secure.facebook.com/docs/games/instant-games/quality-guidelines
- https://developers.secure.facebook.com/docs/games/instant-games/guides/lifecycle/
- https://developers.facebook.com/success-stories/frvr/
- https://ppc.land/meta-announces-web-games-sunset-by-september-2026/
- https://www.pocketgamer.biz/remember-facebook-instant-games-its-back/
- https://www.pocketgamer.biz/developer-spotlight-tips-for-success-with-instant-games/
- https://www.pocketgamer.biz/facebook-instant-games-one-year-on/
- https://www.pocketgamer.com/news/instant-games-will-no-longer-be-playable-on-facebook-messenger
- https://www.gamedeveloper.com/programming/working-with-facebook-instant-games
- https://gamedeveloper.com/business/developers-share-insights-on-designing-for-facebook-instant-games
- https://www.gamedeveloper.com/business/facebook-removes-its-revenue-share-from-instant-games-on-android
- https://venturebeat.com/games/facebook-will-forego-30-share-of-instant-games-revenue-on-android/
- https://venturebeat.com/games/facebook-hits-800-million-monthly-gamers-up-from-650-million-a-year-ago
- https://techcrunch.com/2017/05/02/messenger-games/
- https://techcrunch.com/2018/03/15/facebook-opens-instant-games-to-all-developers
- https://techcrunch.com/2018/05/01/in-app-purchases-are-coming-to-facebooks-instant-games-on-android-and-the-web
- https://www.deconstructoroffun.com/blog/2018/3/6/facebook-instant-games-designing-games-for-chat
- https://medium.com/chatterboxgames/the-challenge-opportunity-with-messenger-games-b132af92dee7
- https://apptopia.com/en/insights/facebook-messenger-instant-games-are-gaining-traction-are-you-ready/
- https://gdcvault.com/play/1026120/Instant-Games-Finding-Instant-Success
- https://news.ycombinator.com/item?id=23179865
- https://en.wikipedia.org/wiki/Facebook_Gaming
- https://wiki.playgama.com/playgama/guides/platform-launch
- https://ilogos.biz/facebook-instant-games-development-guide/
- https://x.com/IncVuvuu/status/1992318601131593938

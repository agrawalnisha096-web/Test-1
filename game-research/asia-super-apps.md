# Asian Super-App Mini Programs and Mini Games: Market Study

Research date: 2026-12-03. Scope: WeChat Mini Games/Mini Programs (deepest), LINE MINI App (deep), Alipay, Kakao (and Toss, as the most relevant Korean comparator), Grab, Gojek, Zalo, Paytm and PhonePe. Douyin is included for context only, because it is WeChat's main competitor in China.

**Confidence labels.** **Verified** means the figure appears in a primary or official source I read: platform docs, platform newsroom, or official conference data quoted directly. **Reported** means it comes from a credible secondary source (trade press, analyst report) that I read but could not trace to a primary document. **Unverified** means a single self-reported or promotional claim, or one where sources conflict.

---

## Summary

- **WeChat Mini Games is the proof that "games inside a messenger" can be a $7–10bn business.** China's mini-game market (all platforms) reached about RMB 53.5bn (~US$7.65bn) in 2025, up 34.4% year on year. IAP was 68% and ads 32% (Reported, China Game Industry Report via Meridian Play/PocketGamer.biz). WeChat has 500M+ mini-game MAU and roughly 500k developers, 80% of them in teams under 30 people. The platform now says user growth has hit a ceiling and is pivoting to retention, PC play and IAP-heavy "mid-core" games (Reported, 2026 developer conference).
- **The winning formula is a hybrid**: ad-monetised hyper/hybrid-casual titles (IAA) for reach, and IAP-heavy SLG/idle/MMO/card games for revenue. There is no app-store-style editorial; growth comes from social sharing, friend leaderboards, and heavy paid UA inside Tencent's ad network. Platform incentives are paid as ad credits.
- **LINE MINI App is the most mature non-Chinese analogue, but games are early.** 33,000 released services and 28.97M monthly users in Japan as of March 2026 (Verified, LY Corp business site). A Mini App tab replaced the Wallet tab from Feb 2026, Japan only. IAP (consumables, JPY, Japan-only) went fully live in 2026, and LY Corp is now actively marketing games, citing an average CPA of ¥19 from LINE ads into mini games. LINE's separate Web3 "Mini Dapp" portal reached 130M cumulative users across 90+ dapps by Aug 2025 (Reported, LINE NEXT).
- **Korea is the 2025–26 surprise.** Toss's "Apps in Toss" went from ~100 mini apps (Jul 2025) to 10,000+ (Aug 2026), led by games, with 4M MAU. Solo makers are 67% of partners. KakaoTalk launched "Game Chip" (25 H5 games, no install) in June 2026.
- **South/Southeast Asia is mostly commerce and services, not games.** Grab only began third-party "Partner Apps" in Oct 2025, with 5 partners. Zalo Mini Apps focus on public services and SMBs. Paytm and PhonePe run app/mini-app stores, but India's real-money-gaming ban (Aug 2025, Reported) removes the biggest game category.
- **Lesson for Western platforms:** the moat is the **social graph + payments + a re-engagement surface (push/messages/"recently played")**, not the game runtime. Platforms that subsidise early launches (zero-fee windows, ad credits) and give tiny teams a data dashboard attract thousands of titles fast.

---

## 1. WeChat Mini Games (Weixin Mini Games)

### 1.1 What it is, status, discovery
- HTML5-like games running in WeChat's own runtime: canvas/WebGL plus `wx.*` APIs, no DOM. Launched Dec 2017 ("Jump Jump"). Main bundle capped at 4MB, 20MB total with subpackages. Dynamic code execution (eval, remote JS) is banned, and every build is a reviewed artifact (Reported, Cinevva developer guide).
- **Discovery:** there is no app-store editorial. Players arrive through chat shares and group links, the "recently used" pull-down, search, Moments/Channels (short video), Official Accounts and paid ads. "Over half of MAU enter through WeChat-specific features" (Reported, 2026 conference via 36Kr). Meridian Play notes that "WeChat has no standard app-store featuring or editorial push", so publishers rely on social sharing and paid UA (Reported).
- **2026 status:** Tencent says MAU "is high but further large growth has limited room". The strategic focus has shifted to retention, playtime, PC mode (keyboard/mouse) and AI-assisted creation (Reported, 36Kr / Outlook Respawn, May–June 2026).

### 1.2 Audience and market size
| Metric | Value | Label / source |
|---|---|---|
| China mini-game market (all platforms) 2025 | RMB 53.535bn (~US$7.65bn), +34.39% YoY | Reported (China Game Industry Report via Meridian Play, PocketGamer.biz, QQ News) |
| of which IAP / ads | RMB 36.46bn (68.11%) / RMB 17.07bn (31.89%) | Reported (same) |
| 2026 forecast | > RMB 70bn (~US$9.72bn) | Reported, forecast only |
| 2023 baseline | ~RMB 20bn, +300% YoY | Reported (KrASIA/36Kr 2024) |
| Niko Partners: mini games share of China mobile spend 2025 | ~20%; China total games market US$51.8bn | Reported (PocketGamer.biz) |
| WeChat Mini Games industry MAU | 571M (Aug 2025); Douyin 171M | Reported (QuestMobile via Meridian Play) |
| WeChat Mini Programs MAU | 973M (Mar 2026); WeChat 1.43bn MAU | Reported (QuestMobile) |
| IAP mini-game MAU / IAA mini-game MAU (2025) | ~300M / ~400M | Reported (WeChat conference, via 36Kr and youxichaguan) |
| Titles with >1M DAU | ~70 in 2025; 36Kr reports "60 → 80" | Reported |
| Titles earning >RMB 10M in a quarter | 300+ | Reported |
| Developers | 400k+ (2025) → ~500k (2026), 80% in teams of <30 | Reported |
| IAA developers earning >RMB 1M/month | 1,400+ | Reported (36Kr) |
| Audience | 53% male / 47% female; >55% tier-3 cities and below; ~50% aged 24–40; daily playtime >60 min | Reported (conference data via 36Kr/Meridian) |
| IAA audience | 60% female, 70% aged 18–45, ~7.5 games played per month | Reported (36Kr) |
| PC mini games | MAU +10% YoY, >40% PC-only users, PC playtime ~2× mobile | Reported (36Kr) |
| WeChat mini games + mini apps revenue to Tencent | RMB 32.3bn (~US$4.5bn) in quarter to 30 Sep 2025 | Reported (Bloomberg via The Register). Likely gross transaction value, not net revenue. |

### 1.3 Developer access, SDK, review, limits
- **Engines:** Cocos Creator, Laya, Egret and Unity (WebGL/"mini game" export, e.g. via Tuanjie). Asset budgets are tight (4MB main package).
- **Filing:** every mini program/game needs an ICP filing done through WeChat (1–3 weeks) and a software copyright or electronic certification per game (~10–15 days) (Reported, Cinevva). A solo developer reported 10–20 days for filing, including facial recognition, a ¥30/year individual certification, and a limit of 5 mini programs per individual (Unverified, self-reported, see §1.6).
- **License (banhao/ISBN):** a free game with **no payments of any kind** does not need a banhao and can monetise through WeChat ads. Any IAP requires a publication licence that only a qualified Chinese company can hold (Reported, Cinevva; AppInChina). Imported titles go through a separate approval track, "historically six to eight months when it moves at all" (Reported). WeChat's mini-game director has said foreign developers must hold an NPPA licence or set up a local entity (Reported, NZ MFAT guide).
- **Practical route for foreign developers:** publish through a licensed Chinese publisher (the Cocos FAQ says the same). Ad-only games via a Chinese entity are "paperwork measured in weeks"; monetised games are "a business development project measured in months" (Reported, Cinevva 2026).
- **Review:** one developer quoted in 2024 said review went from 1–2 hours to 4–5 months for some categories (Unverified, KrASIA).

### 1.4 Monetisation, revenue share, payouts
- **Base split (Android):** IAA 50/50; IAP 60% to the developer, 40% to WeChat (Reported, Meridian Play / PocketGamer.biz). Earlier coverage gave a 40% developer ad share (KrASIA 2024), so terms have moved over time.
- **2026 incentives (announced May 2026):**
  - IAP: a new game can keep **up to RMB 50M of gross revenue with no platform share** under a two-stage incentive, within a RMB 20M incentive pool (Reported, 36Kr). A separate account (youxichaguan) describes a "70% share + 40% bonus on first RMB 10M, up to 120% return". **These versions conflict (Unverified); check WeChat's official policy page.**
  - IAA: 50% cash plus 40% ad credit (30 days) or 35% (90 days), up to 90% total (Reported).
  - Growth bonus: +5% (~US$100k) per US$2M gross within any 30-day window, **paid as non-withdrawable ad credits usable only for Tencent UA** (Reported, Meridian Play).
  - Returning-user incentive: users inactive >45 days count like new registrations (Reported).
- **iOS:** historically IAP was effectively blocked on iOS and games routed around it. In **Nov 2025 Apple and Tencent agreed a 15% Apple commission** on qualifying WeChat mini-game/mini-app purchases on iOS, under Apple's new **Mini Apps Partner Program**. It requires HTML5/JS mini apps, support for Apple's age-range declaration API and commerce APIs (Reported, Bloomberg / MacRumors / The Register). One account gives the developer a "fixed 15% revenue share" on iOS with payments "very soon" (Unverified, youxichaguan).
- **Industry mix:** IAP ~68%, ads ~32% of market revenue in 2025 (Reported).

### 1.5 Top titles, winning genres, saturation
- **Top by MAU, Q3 2025 (MoonFox):** Whiteout Survival 41.79M (#1 three quarters running), BigBang/Bangbang Survivor 30.25M, Do Not Fall Flat 23.82M, Fun Party 21.11M, Snake Off 20.31M (Reported).
- **Breakout case:** *Nobody's Adventure: Chop-Chop* (寻道大千) peaked at ~RMB 700M/month and 35M+ MAU on WeChat, then earned >$10M daily revenue globally after going overseas (Reported, SocialPeta via PocketGamer.biz). *Legend of Mushroom* validated idle RPG on WeChat, then topped Korea's iOS chart, with ~$270M cumulative IAP (Reported).
- **Long-tail casual IAA/hybrid:** *吃碰消消消* (Eat-Bump-Match), cumulative gross >RMB 100M after ~2 years of live ops (Reported, QQ News Jan 2026). *Sheep a Sheep* reportedly earned >RMB 100M in ~6 months on a RMB 500k budget (Unverified, KrASIA).
- **Genres:** MMORPG, idle and card games are 70.6% of the top-500 paid-UA games (DataEye 2025, Reported). Idle/simulation grew >200% YoY and merge >70% (Reported, 36Kr). Match-3/puzzle/brain-teaser core users exceed 100M. Hybrids such as MMORPG+idle and tower defence+merge are rising.
- **Saturation:** about 51,000 mini games ran ads in 2025 (+54% YoY), versus ~22,000 traditional mobile games. WeChat had ~30,000 games buying UA (Reported, DataEye). A 2024 developer estimate put "99% of games" as reskins built from purchased source code in ~3 days for a few thousand RMB, and said traffic costs doubled YoY (Unverified, KrASIA). The market is highly competitive and UA-driven, and organic traffic for indies is weak.

### 1.6 Developer posts (WeChat / China mini games)
1. **@benshandebiao (本山德彪), solo developer, X, 21 Nov 2026.** Built the WeChat mini game *Ants Moving Paintings* with Claude Code. It earned **RMB 16,090 (~$2,250) in ad revenue in 7 days** (peak RMB 3,016/day), with ~6,000 DAU, ~RMB 0.3 per player per day, ~46% retention, and **~90% of revenue from rewarded video**. No paid UA. Lessons: "Implement tracking on Day 1; missing data from early days cannot be recovered"; friend leaderboards via `wx.setUserCloudStorage` need no server; "revenue ≈ active players × revenue per user." Original: https://x.com/benshandebiao/status/2124087461316005899 (English translation via YouMind). **Unverified (self-reported).**
2. **Zhiqiu (side-project developer), quoted by KrASIA/36Kr, Aug 2024:** "it's too competitive, we can't keep up." **Dong Mi** (ex-Joyo, starting his own team): "Develop three to five minigames, and as long as I can earn a few hundred RMB a day, that's fine." Lesson: the indie ceiling for IAA is modest. https://www.kr-asia.com/chinas-minigame-boom-a-fading-opportunity-for-most
3. **Zhao Dong, CEO of Hortor Games (same article):** "using source code to reskin is the best monetization and profit model". Hortor sold ~300 reskinned merge packages in a year. Lesson: industrialised volume testing beats single bets. (Reported)
4. **Hou Tianle, CEO of Youpin Technology (Douyin mini games), youxichaguan, May 2026:** moved from IAA to IAP with *Who Can Beat It?*. Monthly revenue of *Cell Survivor* + *Come and Beat It* passed **RMB 50M** globally. An earlier hit, *Tidying Tales*, got ~100M views on its first video and >2M DAU on day one, and paid influencers a 30% revenue share. Quote: "Content capabilities are no longer merely a 'bonus' but rather a 'foundation'." https://youxichaguan.com/en/archives/195562 (Reported)
5. **WeChat developer conference case:** a solo developer shipped *Ruins Survivor*, and *一箭又一箭* shipped its first version in about one week with AI tools (Reported, youxichaguan/36Kr). No revenue figures were disclosed.

### 1.7 Marketing and distribution that worked
- **Social graph mechanics:** share-to-group for extra lives/rewards, friend leaderboards (Open Data Domain), and group rank. WeChat has since tightened rules against *forced* sharing, so organic virality is harder (Reported, QQ News). There are >100M daily in-game friend interactions.
- **Paid UA inside Tencent (Guangdiantong/WeChat ads):** this is the dominant channel. Incentives are paid in ad credits, which recycles revenue into UA. CAC for casual mini games is often 1/3–1/2 of comparable apps (Reported, SocialPeta).
- **Short video and live-stream/creator distribution** (Douyin especially; WeChat Channels is growing). Creator revenue-share deals (e.g. 30%) drove Douyin hits.
- **Mini game as test bed → app/overseas:** more than 60% of top-grossing China mini games also have app versions. Chop-Chop, Legend of Mushroom and Screw Master 3D were validated as mini games, then scaled globally (Reported, SocialPeta).
- **Hybrid monetisation** is up to 3× as efficient as pure IAP in top cases (Reported, SocialPeta).

---

## 2. LINE MINI App (Japan, Taiwan, Thailand) and LINE Mini Dapps

### 2.1 What it is, status, discovery
- Web apps (LIFF, HTML5) running inside LINE, no install. Each has an Unverified status (anyone can create one, with limited features) or a **Verified** status (after review: badge, home-screen shortcut, search listing, "recently used" slot) (Verified, LINE Developers docs).
- **Primary use is retail/services:** membership cards, mobile ordering, reservations, coupons and stamp cards. Games and manga are listed as a category (Verified, LY business site). LY Corp has made LINE MINI App a "company-wide priority product" since 2025 and targets ~300,000 mini apps within three years. Priority categories are dining, beauty, infrastructure, government and retail, with **games/entertainment named as a later expansion** (Reported, Nikkei BP special, Jan 2026).
- **Discovery surfaces:** QR codes, LINE Tap (NFC tap to open, launched Nov 2025), the home-screen shortcut, the **MINI Apps tab** (replaced the Wallet tab from Feb 2026, **Japan only**, with history, favourites and personalised recommendations), Home "recently used" (3 slots), LINE search, Official Account rich menus/messages, and the share target picker (send a game or score to friends) (Verified, LINE docs; LY press release; lycbiz games column).

### 2.2 Audience and size
| Metric | Value | Label / source |
|---|---|---|
| Released LINE MINI Apps | ~20,000 (2025 article) → 27,800 (Nov 2025) → **33,000 (Mar 2026)** | Verified (lycbiz product page), Reported (Nikkei BP) |
| LINE MINI App monthly users (Japan) | 12M (2025 article) → **28.97M (end Mar 2026)** | Verified (lycbiz) |
| LINE Japan MAU | ~100M (Dec 2025 / Mar 2026) | Verified (LY Corp) |
| LINE global MAU | 193M (31 Mar 2026), Thailand 54M | Reported (LY Corp global page via search) |
| Thailand / Taiwan publishing | Publishing access widened in Thailand and Taiwan on 11 Mar 2026 | Reported (search summary; not confirmed on primary page) |
| Games-specific MAU / revenue | **Not found** | — |

### 2.3 Developer access, SDK, review
- LIFF SDK, standard web stack, and any HTML5 engine. "Anyone who is a permitted customer in the LINE MINI App Policy" can develop. Verification review is required for full features (Verified, LINE docs). Historically publishing has been for corporate entities in Japan, Taiwan and Thailand. The exact foreign-entity rules sit in the MINI App Policy, which I did not read in full (**Unverified**).
- **IAP:** both the "service region" and the "company/owner country" must be **Japan**. Users need a Japanese phone number and LINE ≥15.6.0. Purchases are consumables only, priced in JPY, and run through App Store / Google Play billing. A separate IAP review takes ~2 weeks (Verified, LINE Developers IAP docs). The digital-content billing feature reached full launch in 2026 (Reported, lycbiz notice dated Apr 2026, updated Nov 2026).
- **IAA:** LINE Yahoo Ads display ads (rewarded, banner, interstitial) inside mini app games. Application and review are required (Verified, lycbiz games column, Sep 2026).
- **Fees:** the IAP service fee is shown only in the console and is **not public**. LINE participates in Apple's **Mini Apps Partner Program**, which reduces App Store fees on qualifying iOS purchases if users pass Apple's Declared Age Range check (Verified, LINE docs; the percentage is not stated on the LINE page). Apple's programme rate is 15% (Reported).

### 2.4 Games on LINE MINI App: evidence so far (LY Corp case studies, promotional)
- Average CPA of **¥19** and CVR of **97%** for LINE Yahoo display ads that lead straight into mini app games (CPA for March 2026, CVR for May 19–Aug 18 2026). Taken at face value, no-install ad→play is very cheap (Unverified, LY promo).
- **POCKET RD, *Mofumofu Daidassou* (puzzle):** users ~1,500× and sales ~167× after moving to a mini app. IAP ~80% / IAA ~20% of revenue (Unverified, LY promo, "sample" figures).
- **VS Games (25+ hyper-casual titles, e.g. *Gupyon*):** cross-promotion between titles doubled 14-day retention and LTV, and ad revenue rose ~4× in 6 months. ~20% of users move between titles (Unverified).
- **LINE Official Account messaging:** titles that send OA messages show ~15× better 30-day+ retention than those that do not (cohorts not comparable: ~20k vs ~3k DAU) (Unverified).

### 2.5 LINE Mini Dapps (Web3, LINE NEXT / Kaia), a separate channel
- Launched 22 Jan 2025 with 32 dapps in Japan, Taiwan, Thailand, Korea and others. First month: **35M+ cumulative users, ~$2M IAP GMV, ARPPU $39, 13% paying ratio** (Reported, Kaia blog, Mar 2025). By Aug 2025: **130M cumulative users across 90+ Mini Dapps** (Reported, LINE NEXT).
- **Slime Miner** (Kaia Foundation, idle mining): 13M+ players and >$2M monthly revenue (Reported, games.gg, Jun 2025; a later Nov 2025 report repeats it). Cumulative-user metrics in Web3 are inflated by airdrop/points farming, so treat them with caution.
- This is LINE's Telegram-style play. It shows the appetite for idle/casual games in LINE's markets but is not a model for mainstream Western platforms.

---

## 3. Other Asian platforms

### 3.1 Douyin (China, context only)
Mini-game revenue ~doubled in 2025 and active users rose ~120%. Nearly 20,000 games bought UA (+~70%). Douyin's share of the mini-game market is approaching ~30% (Reported, QQ News / remio). Douyin raised the developer share of Android IAP up to 95% in 2024 (Reported, KrASIA). Its distinctive channel is creator/live-stream content (see Youpin case).

### 3.2 Alipay mini programs
- ~661M mini-program users (May 2024, QuestMobile via Statista, Reported). Alipay hosts mini games (listed among China platforms by Meridian Play), but **I found no Alipay-specific mini-game revenue, MAU or 2025 developer data.** The same banhao rules apply in China. Alipay+ "Mini Program" (A+MP / Alipay Connect) lets mini programs run inside partner wallets in Asia, but games are not a stated focus.

### 3.3 Korea: KakaoTalk and Toss
- **KakaoTalk "Game Chip"** (Kakao Games, 19 Jun 2026): 25 HTML5 casual games (6 with Kakao Friends IP) in KakaoTalk's "More" tab, no install, aiming for 50+ by year end. It has a friend-ranking badge feature and a heart-energy system where a 15–30s ad refills energy instantly (Reported, Asiae / Digital Today). Neptune launched 10 H5 games, including *Infinite Stairs* (Reported, Aug 2026). **KakaoPay** mini games pay out Pay points (launched Feb 2026, Reported).
- **Toss "Apps in Toss"** (launched Jul 2025): ~100 → 1,000 (Feb 2026) → 5,000 (Jun 2026) → **10,000+ mini apps (Aug 2026)**, **4M MAU**, 30M+ Toss users, 67% of partners are solo makers, and 63% of partner accounts generated revenue (Verified, Toss newsroom). It reports **800+ mini games**, ~20% of apps (Reported, Asiae). Early growth was "led by the gaming sector". There was a zero-fee promotion on IAP/IAA through 28 Feb 2026; the later fee policy was "to be announced" (Reported). Toss supports Unity and Cocos and provides a design system, data dashboard, push ("Smart Messages") and promotion tools.

### 3.4 Southeast Asia
- **Grab Partner Apps** (22 Oct 2025): 5 third-party partners in Singapore/Malaysia (Firsty eSIM, HelloRide, **Jolibox** (an H5 games/entertainment platform), redBus, Drive lah), shown in a home-page Partners section with GrabRewards (Reported, TechNode Global / Skift). This is not an open developer platform yet.
- **Gojek:** I found **no current information** on a third-party mini-app or game programme (the search budget was exhausted before a dedicated query).
- **Zalo Mini App (Vietnam, VNG):** Zalo has 79M MAU (Sep 2025). Mini apps are counted variously as 220 (Sep 2025, provinces/public sector), 460+ launched (end 2024) and 3,465 "actively in use" with 13M monthly users (end 2024). The definitions differ (Reported/Unverified). The focus is public services and SMB commerce. **No mini-game data found.**

### 3.5 India: Paytm and PhonePe
- **Paytm Mini App Store** (launched Oct 2020 after Paytm's dispute with Google Play): free listing and distribution, 300+ providers at launch (Reported, Inc42/TechRadar; article body not readable in this session). No 2025–26 game data was found.
- **PhonePe:** Indus Appstore (Feb 2024) was rebranded **PhonePe Appstore in Oct 2026**, is on 200M+ devices, adds gift cards and digital top-ups, and reported zero commission on IAP at launch (Reported, Business Today / PhonePe press). This is a full app store rather than in-app mini games.
- **Regulation:** India's Promotion and Regulation of Online Gaming Act (Aug 2025) banned real-money online games, which had been the largest paid-game category in Indian payment apps (Reported from general knowledge; **not re-verified in this session**).

---

## 4. Gaps and opportunities: formats proven in Asia, thin in the West

1. **Social-graph casual and hybrid-casual inside messengers.** WeChat's friend leaderboards, share-for-reward and group ranks generate >100M daily friend interactions. Western messengers (WhatsApp, Messenger, iMessage, Discord Activities, Telegram) have little or no equivalent at scale outside Telegram's Web3-heavy ecosystem. **Opportunity:** a game layer native to group chats, with hybrid IAA+IAP.
2. **Ad-to-instant-play funnels.** LINE reports a ¥19 CPA from ad to playing, and SocialPeta reports casual mini-game CAC at 1/3–1/2 of apps. Western platforms (YouTube Playables, Facebook Instant Games remnants, Snap, Netflix, Reddit) rarely tie their ad network to a no-install game with a shared payment wallet. **Opportunity:** closed-loop UA where platform incentives are paid as ad credits.
3. **Mini game as a cheap test bed for a later app or PC game.** Chop-Chop, Legend of Mushroom and Screw Master 3D were all proven as mini games first. Western studios prototype on web portals (CrazyGames, Poki) but lack a monetised, payment-enabled social audience to test on.
4. **IAP-heavy mid-core (SLG/idle RPG/card) in a lightweight runtime.** Whiteout Survival runs as a WeChat mini game. In the West, "instant games" are assumed to be ad-only hyper-casual. Apple's **Mini Apps Partner Program (15%)** now gives Western super-apps and messengers a legitimate iOS IAP path. This is a real opening for 2026–27.
5. **Wallet and fintech apps as game hosts.** Toss (800+ games, 4M MAU in about a year) and KakaoPay show that finance apps use mini games for daily engagement and reward points. Western equivalents (Revolut, Cash App, PayPal, Klarna) have barely tried this.
6. **Re-engagement surfaces + creator/solo-dev tooling.** Toss's push/promotion tools showed 5–17× MAU uplift on its own data. LINE OA messaging showed ~15× retention. Platforms that offer a dashboard, push and a zero-fee launch window attract thousands of solo makers. Many are now AI-assisted (the Claude Code WeChat example; WeChat's "first version in one week").
7. **PC continuity.** WeChat's PC mini-game mode shows 2× playtime and 1–2× higher willingness to pay. Western web portals have PC reach but lack the identity, payments and social layer.

## 5. Risks

- **China licensing:** any IAP requires a banhao, which only Chinese companies can hold. Import approvals take 6–8+ months. ICP filing and software copyright are required even for ad-only games. Foreign developers effectively need a Chinese publisher or entity. Policy and incentive terms change yearly, and 2026 terms conflict across sources.
- **Platform dependence and fee changes:** incentives are paid in non-withdrawable ad credits, which locks spend into Tencent. Apple's 15% iOS deal (Nov 2025) adds a fee layer and age-verification requirements. LINE's IAP fee is not public, and Toss's fee after its free window was "to be announced".
- **Saturation and UA inflation:** ~51,000 ad-buying mini games in China, with reported doubling of traffic costs, reskin culture and weak organic reach for indies. WeChat says user growth has plateaued.
- **Geographic lock-in for LINE:** the Mini Apps tab and IAP are **Japan-only**, IAP requires a Japanese company and Japanese-number users, and the platform is games-secondary (retail/services first).
- **Regulation elsewhere:** India's real-money gaming ban (Reported); minors' playtime and anti-addiction rules in China; Korea's probability-item disclosure rules apply to IAP games (general knowledge, not re-verified here). Web3 Mini Dapps carry token and regulatory risk, and their metrics are inflated by farming.
- **Data quality:** many figures in this space come from platform PR or vendor reports (Meridian Play, DataEye, LY and Toss case studies). Audited per-platform game revenue is rarely available.

## 6. Data I could not find

- Official WeChat 2026 incentive policy text (to resolve the 50M vs 10M discrepancy) and the official current IAA/IAP split document.
- LINE MINI App: game-specific MAU/revenue, the IAP fee rate, foreign-entity eligibility rules, and Taiwan/Thailand mini-app counts.
- Alipay mini-game metrics, Gojek's mini-app programme, Zalo mini games, and Paytm/PhonePe mini-game data for 2025–26.
- Independent (non-platform) developer postmortems for LINE MINI App games. I found none in Japanese developer communities (Zenn/Qiita/note) before the search budget ran out.
- Reddit threads from Western developers shipping to WeChat. None surfaced.

---

## Sources

- PocketGamer.biz, "The key numbers on China's booming Mini-Games market" (Jul 2026): https://www.pocketgamer.biz/the-key-numbers-on-chinas-booming-mini-games-market/
- Meridian Play, "China WeChat Mini Games Industry Report 2026": https://meridianplay.substack.com/p/china-wechat-mini-games-industry
- Game Dev Reports, Meridian Play and Jinke summary: https://gamedevreports.substack.com/p/meridian-play-and-jinke-chinas-wechat
- wnhub, "Revenue from Chinese mini-games has grown twentyfold over four years": https://wnhub.io/news/analytics/item-51348
- PocketGamer.biz, Niko Partners China market $50bn: https://www.pocketgamer.biz/china-games-market-surpasses-50bn-for-the-first-time-as-player-base-is-forecast-to-hit-769m-by-2030/
- The Paper (DataEye analysis): https://www.thepaper.cn/newsDetail_forward_32682540
- youxichaguan, "300 Products Generate Over 10 Million in Quarterly Revenue: WeChat Mini-Games…": https://youxichaguan.com/en/archives/195287
- youxichaguan, "WeChat IAP mini-games can earn up to 120%": https://youxichaguan.com/en/archives/195239
- 36Kr, 微信小游戏5000万流水不分成 (May 2026): https://www.36kr.com/p/3827371744678535
- Outlook Respawn, "Tencent pivots WeChat Mini Games to retain 500M users" (Jun 2026): https://respawn.outlookindia.com/gaming/gaming-news/tencent-pivots-wechat-mini-games-to-retain-500m-users
- Outlook Respawn, "WeChat Mini Games reports 70 titles above 1 million DAU in 2025": https://respawn.outlookindia.com/gaming/gaming-news/wechat-mini-games-reports-70-titles-above-1-million-dau-in-2025
- QQ News, Douyin mini games 2025: https://news.qq.com/rain/a/20251219A08L0J00
- QQ News, 《吃碰消消消》累计流水过亿 (Jan 2026): https://news.qq.com/rain/a/20260120A062OI00
- KrASIA, "China's minigame boom: A fading opportunity for most" (Aug 2024): https://www.kr-asia.com/chinas-minigame-boom-a-fading-opportunity-for-most
- PocketGamer.biz, SocialPeta on China's mini-game boom (Jun 2026): https://www.pocketgamer.biz/socialpeta-on-chinas-mini-game-boom-testing-monetisation-and-global-expansion/
- Cinevva, "WeChat mini games: the biggest instant-game market you can't just deploy to" (Jul 2026): https://app.cinevva.com/blog/2026-07-19-wechat-mini-games-guide-for-developers-outside-china
- Cinevva, publishing guide: https://app.cinevva.com/guides/publish-wechat-douyin-mini-games
- AppInChina, Complete Guide to WeChat Mini Games: https://appinchina.co/blog/the-complete-guide-to-wechat-mini-games/
- NZ MFAT, Entering China's Mobile Gaming Market: https://www.mfat.govt.nz/cn/trade/mfat-market-reports/entering-chinas-mobile-gaming-market-a-guide-to-licensing-and-regulatory-approval
- Cocos, Q&A on WeChat Mini Games: https://www.cocos.com/en/post/a72805672a5c12f86c22eb67eb8bf7b8
- Weixin Mini Game developer docs: https://developers.weixin.qq.com/minigame/en/introduction/
- MacRumors, Apple–WeChat 15% deal (Nov 2025): https://www.macrumors.com/2025/11/13/apple-deal-to-take-billions-of-dollars-in-wechat/
- Bloomberg, Apple and Tencent agree to 15% fee: https://www.bloomberg.com/news/articles/2025-11-13/apple-and-tencent-agree-to-15-fee-on-wechat-mini-game-purchases
- The Register, Apple's 15% mini-app move: https://www.theregister.com/2025/11/15/apple_tencent_app_deal/
- Caixin, Tencent–Apple talks: https://www.caixinglobal.com/2025-11-14/tencent-says-talks-with-apple-on-wechat-game-fees-are-advancing-102382566.html
- KrASIA, WeChat stays on iPhones: https://kr-asia.com/wechat-stays-on-iphones-as-tencent-and-apple-spar-over-minigame-revenues
- YouMind translation of @benshandebiao post: https://youmind.com/landing/x-viral-articles/claude-code-wechat-minigame-revenue
- Original X post: https://x.com/benshandebiao/status/2124087461316005899
- youxichaguan, Youpin Technology / Douyin case (May 2026): https://youxichaguan.com/en/archives/195562
- 17173, 《三国:冰河时代》 case review: https://news.17173.com/content/06262025/192701666.shtml
- LINE Developers, LINE MINI App introduction: https://developers.line.biz/en/docs/line-mini-app/discover/introduction/
- LINE Developers, In-app purchase overview: https://developers.line.biz/en/docs/line-mini-app/in-app-purchase/overview/
- LINE Developers, Mini Apps Partner Program: https://developers.line.biz/en/docs/line-mini-app/in-app-purchase/apple-mini-apps-partner-program/
- LINE Developers, IAP guidelines: https://developers.line.biz/en/docs/line-mini-app/in-app-purchase/iap-guidelines/
- LY Corp for Business, LINE MINI App product page: https://www.lycbiz.com/jp/service/line-mini-app/
- LY Corp for Business, games on LINE MINI App (Sep 2026): https://www.lycbiz.com/jp/column/line-mini-app/service-information/game/
- LY Corp for Business, 20,000 releases / 12M users article: https://www.lycbiz.com/jp/column/line-mini-app/service-information/20250424/
- LY Corp press release, Wallet tab → Mini App tab: https://www.lycorp.co.jp/ja/news/release/019865/
- Web Tan, Mini App tab: https://webtan.impress.co.jp/n/2025/11/18/50447
- Nikkei BP special, LY Corp 2026 plans: https://special.nikkeibp.co.jp/atclh/ONB/26/lycorp0130/
- LY Corp global business page: https://www.lycorp.co.jp/en/company/global/
- LINE Corp, Mini Dapps launch (Jan 2025): https://linecorp.com/pr/news/global/20250122
- LINE Corp, Mini Dapp growth (Mar 2025): https://www.linecorp.com/pr/news/global/20250306/
- LINE Corp, Mini Dapps update (Aug 2025): https://www.linecorp.com/pr/news/global/20250818
- Kaia blog, 35M users in first month: https://blog.kaia.io/kaia-mini-dapp-on-line-messenger-attracts-35-million-users-in-its-first-month-of-launch/
- games.gg, Slime Miner 13M players / $2M monthly: https://games.gg/news/13m-players-and-2m-monthly-revenue/
- Relevant Audience, LINE Thailand 2026: https://www.relevantaudience.com/digital-marketing-en/line-thailand-business-solutions-2026/
- Statista, Alipay mini program users: https://statista.com/statistics/1359311/china-number-of-alibaba-alipay-mini-program-monthly-users
- Asiae, games on KakaoTalk and Toss (Jul 2026): https://view.asiae.co.kr/en/article/2026070909515242129
- Asiae, Kakao Games launches 25 casual games (Jun 2026): https://view.asiae.co.kr/en/article/2026061915122682848
- Digital Today, Kakao Games Game Chip: https://www.digitaltoday.co.kr/en/view/69146/kakaogames-launches-25-no-install-casual-games-via-kakaotalk-gamechip
- Inven Global, Neptune H5 games on KakaoTalk: https://www.invenglobal.com/articles/25137/neptune-launches-10-h5-games-on-kakaotalk-including-infinite-stairs
- Digital Today, KakaoPay mini games: https://www.digitaltoday.co.kr/en/view/4531/kakaopay-launches-minigame-service-no-install-needed
- Toss newsroom, 10,000 mini apps (Aug 2026): https://toss.im/en-us/newsroom/10000-toss-miniapps
- Toss feed, 1,000 mini apps: https://toss.im/tossfeed/article/1000-mini-apps-on-AppsinToss
- Toss Apps-in-Toss blog, solo developer revenue report (Apr 2026): https://toss.im/apps-in-toss/blog/solo-developer-revenue-apps-in-toss
- Toss Apps-in-Toss blog, Superjoy 용사단키우기 (Oct 2025): https://toss.im/apps-in-toss/blog/superjoy
- Toss Apps-in-Toss blog, 6 ad-revenue experiments (Nov 2026): https://toss.im/apps-in-toss/blog/mini-app-ad-revenue-6-experiments
- Toss Apps in Toss business page: https://toss.im/en-us/business/appsintoss
- Grab press release, Partner Apps: https://www.grab.com/sg/press/others/grab-launches-third-party-partner-apps-within-grab-app-offering-more-everyday-services-for-everyday-needs/
- TechNode Global, Grab Partner Apps: https://technode.global/2025/10/22/grab-launches-third-party-partner-apps-within-grab-app/
- Skift, Grab partner apps: https://skift.com/2025/10/21/grab-expands-beyond-rides-and-food-with-new-partner-apps-for-travel-exclusive/
- Zalo, digital transformation: https://zalo.me/en/post/digital-transformation
- VietnamNet, Zalo users: https://vietnamnet.vn/en/zalo-s-number-of-users-hits-78-3-million-putting-telcos-at-pipeline-trap-2436470.html
- TechRadar, Paytm mini app store: https://www.techradar.com/news/paytm-launches-its-own-mini-app-store-we-tell-you-why
- Inc42, Paytm Android Mini App Store: https://inc42.com/?p=227781
- Business Today, Indus Appstore becomes PhonePe Appstore (Oct 2026): https://businesstoday.in/technology/news/story/indus-appstore-is-now-phonepe-appstore-platform-crosses-200-million-devices-564237-2026-10-28
- PhonePe press release: https://www.phonepe.com/press/indus-appstore-transforms-to-phonepe-appstore-introducing-a-unified-marketplace-for-indias-digital-goods
- YourStory, Indus Appstore on 10 crore devices (Sep 2025): https://yourstory.com/2025/09/phonepes-indus-appstore-is-now-on-10-crore-devices

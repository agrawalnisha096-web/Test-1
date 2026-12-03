# Web3 Social Mini Apps: Farcaster, Base App, World App and peers (state as of Dec 2026)

> Research date: 2026-12-03. Scope: mini apps that run inside crypto-social or crypto-wallet "super apps".
> Confidence labels: **[Verified]** = read in a primary or official source (company blog, docs, the builder's own post). **[Reported]** = in credible secondary coverage that cites the company or an exec, not checked against primary data. **[Unverified]** = single, low-quality, promotional or internally inconsistent source. Treat Unverified figures as directional only.
> Research limits: Farcaster cast pages (farcaster.xyz) render client-side and could not be read, X posts returned 402, and some news sites (Blockworks, Medium) returned 403. The web-search budget ran out before every lead was followed. Gaps are listed in §10.

## Summary

- **2025 was the mini app boom year; 2026 was the contraction.** Farcaster relaunched Frames v2 as "Mini Apps" in early 2025, Coinbase relaunched its wallet as the social **Base App** (Jul 16, 2025) with Farcaster mini apps inside, and World App paid developers up to $100K/week. By December 2026, two of the three hosts had pulled back:
  - **Base App** dropped its Farcaster social feed (Feb 2026), ended Creator Rewards, **stopped supporting the Farcaster mini app spec on Apr 9, 2026**, and now treats every app as a standard web app in an in-app browser. Its docs now say the app has been renamed **Coinbase Wallet** and "no longer supports mini apps".
  - **Farcaster** was sold to **Neynar** (Jan 2026; the original company returned about $180M to investors), then to Balaji Srinivasan's **Network School** (Oct 2026), which is rebranding it as the "Network State Protocol" and has started AI-enforced conduct bans. DAU fell to about 34K in Jan 2026 [Reported]. The mini app spec is still maintained.
  - **World App** is the only host still growing its mini app ecosystem: 500+ mini apps, more than 2M daily opens, and $100K/week in developer rewards (to Dec 31, 2025) [Verified]. Roughly 40% of mini app activity is WLD claims [Unverified], and chance-based games are effectively banned.
- **Audiences are small and farm-heavy.** Farcaster: about 250K MAU and about 34K DAU (Jan 2026). World: about 500K weekly unique mini app users (Jun 2025). Launch spikes are dominated by airdrop farmers. One builder went from 1K to 30K users in a day and believes most were farming.
- **Winning categories:** money-native utilities such as token launchers (Clanker), tipping, crowdfunding, prediction and betting markets (Bracky), and token claims (ORO on World), plus light social games with daily loops (FarVille, Drawcast). Pure games rarely monetize directly.
- **Distribution that worked:** in-feed shareable embeds, notifications, social-graph pre-fill, founder casting, channel presence, small token airdrops gated by reputation scores, and platform featuring and rewards leaderboards.

---

## 1. Platforms: what they are, status, discovery

### 1.1 Farcaster Mini Apps (formerly Frames v2)

- **What it is:** Full-screen HTML/JS web apps that launch from a cast embed inside Farcaster clients (the Farcaster app, formerly Warpcast). They have access to a wallet (Ethereum and Solana), sign-in, notifications and sharing via `@farcaster/miniapp-sdk` [Verified, miniapps.farcaster.xyz docs].
- **Timeline:**
  - Frames v1 (Jan 2024) drove DAU from about 2.4K to 24.7K in a week [Reported, BlockEden].
  - Frames v2 / Mini Apps launched early 2025. Builders Garden's FarVille was live as a Frame v2 on Jan 17, 2025 [Verified].
  - Mini Apps got their own navigation tab and app store in the client in April 2025 [Reported, BlockEden/Bankless].
  - Oct 2025: Clanker was integrated into Farcaster [Reported].
  - **Jan 21, 2026:** Neynar acquired the protocol, the app and Clanker. Merkle Manufactory refunded about $180M to investors, and Neynar positioned Farcaster as "developer-first infrastructure" [Reported, 99Bitcoins/Yahoo].
  - **Oct 15, 2026:** Network School (Balaji Srinivasan) acquired Farcaster from Neynar and plans a rebrand to "Network State Protocol". Users must accept "social smart contracts" or drop to read-only, and an AI model enforces the rules, including on past posts [Reported, Cointelegraph, Oct 16 2026]. The impact on mini apps has not been announced, and Clanker's fate is unclear [Reported].
  - May 2026: Farcaster restricted a mini app spreading a harmful link, so moderation reaches mini apps too [Reported, Paragraph/arcabot].
- **Discovery:** cast embeds in the feed (the main channel), the mini app store and rankings ("trending"), search, notifications, channels, and "Rewards" leaderboards.

### 1.2 Base App (Coinbase): from social super app back to wallet

- **Jul 16, 2025:** Coinbase Wallet relaunched as the **Base App**, which bundled a Farcaster-powered social feed, Zora creator coins, chat and mini apps (Farcaster spec plus MiniKit/OnchainKit) [Reported, Nicky Sap].
- Discovery ran through the social feed, search, a saved-app launcher and featured placement. Featuring required verification on Base.dev and meeting "a very high bar": in-app sign-in with no redirects or email/phone, and paymaster-sponsored gas recommended [Verified, Base featured guidelines docs].
- **Feb 9–10, 2026:** The Base App removed its Farcaster "Talk" feed. Jesse Pollak: "The app needs to have one primary focus, and that thing is trading." Creator Rewards closed Feb 15 after paying "more than $450,000 to roughly 17,000 creators" over six months [Reported, The Block], which works out to about $26 per creator.
- **Mar 12, 2026:** Base announced the end of Farcaster mini app spec and Neynar notification support, effective **Apr 9, 2026**. After that, the app "treats apps as standard web apps regardless of Farcaster manifests" [Verified, Base migration docs]. Metadata moved to Base.dev, notifications moved to wallet-address targeting through a Base API (20 req/min per IP, up to 1,000 addresses per send, 30-character titles and 200-character bodies), and auth moved to wagmi/viem/SIWE [Reported, Paragraph/arcabot].
- **Now:** Base docs list MiniKit, mini apps and OnchainKit as sunset or retired, and say the Base App is now named **Coinbase Wallet** and "no longer supports mini apps". Apps register on dashboard.base.org to be listed in its in-app browser [Verified, docs.base.org; the date of the rename was not found].

### 1.3 World App (World / Tools for Humanity) Mini Apps

- **What it is:** Web apps in a World App webview using the **MiniKit** SDK, with access to World ID proof-of-human, the World Wallet and Pay (WLD plus local stablecoins) [Verified, docs.world.org]. MiniKit 2.0 lets one codebase run on the web and in World App [Reported, Crypto Briefing].
- **Timeline:**
  - Mini apps launched Oct 2024.
  - Mini Apps 1.2 shipped Mar 27, 2025, with 2x faster loads, haptics, widgets, Spotlight search and reordering [Verified, world.org].
  - Dev Rewards pilot: $300K in WLD over three months from Apr 1, 2025 [Verified]. Raised to **$100K/week from Sep 29 to Dec 31, 2025** [Verified, world.org, Oct 3 2025].
  - No 2026 reward terms were found.
- **Discovery:** the Mini Apps section or store in World App after approval in the Developer Portal, plus search, Spotlight, widgets and notifications. Rejected apps are told to contact a named staffer on Telegram [Verified, docs.world.org app-store].
- **Status:** Active. A Substack analysis (Apr 2026) calls World "the exception", the only host still growing mini app activity [Unverified, opinion].

### 1.4 Other crypto-social mini app hosts worth noting

- **LINE Mini Dapps (Kaia):** launched Jan 22, 2025. Reported 35M cumulative users in the first month (Mar 2025), mostly in Japan, Taiwan, Thailand and Korea. The top dapp had 1.7M cumulative users, the top earner about $773K, and in-app sales totalled about $2M [Reported, LINE/Kaia press]. The 35M figure counts registrations, not actives. No 2026 data was found.
- **Telegram/TON** (covered elsewhere) is the cautionary benchmark. Hamster Kombat fell from 300M to 13.1M users by Feb 2025, and Telegram mini app users from 1.44B (Sep 2024) to under 150M (mid-2025) [Unverified, Nicky Sap citing third parties].
- **Remix (formerly Farcade)** is a cross-host game layer rather than a host. It publishes "Snap Apps" to Farcaster, Base and World App (see §5).

---

## 2. Audience size and engagement

| Metric | Value | Date | Label | Source |
|---|---|---|---|---|
| Farcaster MAU | ~250,000 | Dec 2025 | Reported (Romero via press) | Cointelegraph; Yahoo/99Bitcoins |
| Farcaster funded wallets | >100,000 | Oct 2025 / Jan 2026 | Reported | Blockworks; Yahoo/99Bitcoins |
| Farcaster DAU | ~34,000 | Jan 21, 2026 | Reported | Yahoo/99Bitcoins |
| Farcaster DAU | 40–60K (bot-inflated; only 4,360 Power Badge accounts) | Oct 2025 | Unverified | BlockEden |
| Farcaster DAU spike from Mini Apps launch | ~40K, "not sticky" | Mar 2025 | Unverified | BlockEden |
| Daily unique casters after Mini Apps launch | ~2,400 → 19,100 in a week | 2025 | Unverified | farcasternews.com via search |
| Farcaster protocol revenue | ~$10K/month | Oct 2025 | Unverified | BlockEden |
| Farcaster Pro launch | 10K subs sold in <6 h, $1.2M | May 28, 2025 | Reported | BlockEden |
| World App users | ~25M holders (Mar 2025); ~37M users, nearly half Orb-verified (Apr 2026) | — | Verified / Unverified | world.org; Nicky Sap |
| World mini app weekly unique users | >500,000 "using WLD in Mini Apps each week" | Jun 2025 | Reported (exec X post) | The Block |
| World mini app daily opens | >2M | Oct 2025 | Verified | world.org |
| World mini app daily opens / impressions | 3.8M / 6.7M | Dec 2024 | Verified | world.org |
| World mini app count | 150+ (Mar 2025) → 500+ (Oct 2025) → 622 tracked (Sep 2026) | — | Verified / Verified / Unverified | world.org; Humanary |
| WLD transacted in mini apps | >10M (Mar 2025) → >100M (Sep 2025) | — | Verified | world.org |
| Share of World mini app activity that is WLD claims | ~40% | Apr 2026 | Unverified | Nicky Sap |
| Base App users | not found | — | — | — |

**Top mini apps with numbers (where found):**

- **World:**
  - ORO (daily token for unique humans): ~1.4M weekly World ID verifications (Dec 2024) [Verified, world.org].
  - "Worldcoin" claim app: ~569.6K weekly users and 21.8M total; ORO: 99.8K weekly and 3.9M total; World ID Rewards: 83.5K weekly (2026) [Unverified, Humanary directory].
  - Credit (microloans): >70K users (Mar 2025) [Verified, creator quote on world.org].
  - Meritt (human-only social): >30K verified users within weeks [Verified].
  - Holdstation Eggs Vault: 8.2M impressions in one day (Nov 22, 2024) [Verified].
  - Cudis: "tens of thousands of dollars" in sales [Verified].
  - Games named as popular: UNO [Reported].
- **Farcaster:**
  - FarVille: 7,671 players and >2,000 DAU in alpha (Feb 2025) [Verified, builder post].
  - Bracket (Bracky's predecessor): 10K DAU and $10M volume [Reported, cited by Builders Garden].
  - Bracky: $BRACKY market cap ~$4M; 500%+ net-new users per game from webhook outreach [Verified, Neynar blog].
  - Clanker: ~$400–500K weekly fees in Oct 2025 [Unverified]; "tens of millions in fees" [Reported, Seed Club].
  - Drawcast: 300–450 DAU (Nov 2025) [Verified, builder post].
  - Seed Club Crowdfund: reached #1 in mini app rankings [Verified, Seed Club].
- **Remix (cross-host games):** 570K players, 800 games and 17M plays (Blockworks, date unclear) → 959K players and 37K games (later profile) [Reported/Unverified].

---

## 3. Developer access, SDKs, review and limits

| | Farcaster | Base App / Coinbase Wallet | World App |
|---|---|---|---|
| SDK | `@farcaster/miniapp-sdk`, `create-mini-app` CLI; Neynar APIs and notifications | Was MiniKit/OnchainKit + Farcaster SDK; **now none** (wagmi/viem; Coinbase Wallet SDK `@base-org/account` for sign-in, payments, gas sponsorship, spend permissions) | MiniKit (2.0 = web + World App); IDKit for World ID |
| Manifest | `farcaster.json` manifest + embed meta tags; dev-mode tools | Ignored since Apr 9, 2026; register on Base.dev / dashboard.base.org | Developer Portal registration |
| Review | No formal store review found; client moderation can restrict apps (May 2026 case) | Listing via dashboard; featuring by application, "very high bar" | **Formal review**; rejected unless guidelines met |
| Notable rules | Must call `sdk.actions.ready()`; Node ≥22.11 | No email/phone verification or redirects for featuring; paymaster recommended | **Chance-based games "very low likelihood of approval"**; prizes only for skill; no token pre-sales; no yield-boosting memberships; no "official" or World logo; mobile-first; 2–3 s load target; localize (EN, ES, TH, JA, KO, PT); 345×240 content card |
| Payments | Wallet transactions (any token, EVM + Solana) | Standard wallet txs + paymaster | `Pay` command: WLD + local stablecoins; `user_blocked` where region unsupported; verify on backend |
| Identity | FID + social graph + Neynar score | Wallet address | World ID (Orb or device) proof-of-human |

Sources: miniapps.farcaster.xyz; docs.base.org migration and featured guidelines; docs.world.org app-guidelines, app-store and pay [all Verified].

---

## 4. Monetization

- **Platform reward programs (the main "revenue" for most builders in 2025):**
  - **World Dev Rewards:** $300K pilot (Apr–Jun 2025), up to $25K/week per top app [Reported, Blockworks]. Then **$100K/week** (Sep 29 – Dec 31, 2025), paid in WLD according to usage by verified humans [Verified]. No 2026 continuation was confirmed.
  - **Farcaster:** weekly USDC creator rewards (≥$25K/week, top ~3,000 posters) and weekly USDC developer rewards for top mini apps (amount per app not found) [Reported, Bankless/Seed Club]. Status after the 2026 ownership changes is unknown.
  - **Base:** Builder Rewards (Builder Score/Talent Protocol, "up to 2 ETH weekly"); Onchain Summer 2025 awards ($200K pool; $1K per top emerging app under 5K users) [Reported, Base docs/Devfolio]. Creator Rewards ended Feb 15, 2026 at about $450K across 17K creators [Reported]. A Substack says payouts were "under $30 per creator" [Unverified].
  - **Grants and credits:** World Build 2 accelerator (200+ applications, ~70 submissions), World Chain grants, Alchemy credits ($500 compute for World ID integration) [Verified/Reported].
- **Direct on-chain revenue patterns:**
  - Protocol fees on bets (Betttr's plan).
  - Token launch fees (Clanker).
  - App tokens with airdrops (Bracky: 2% of supply airdropped).
  - USDC crowdfunding with no fee (Crowdfund: Los Fomos raised $10K in 2–4 days plus $2.5K from token fees).
  - Paid boosts (Amps: buy likes in USDC).
  - Commerce (Cudis on World).
  - Lotteries and slots (Megapot, Warpslot on Farcaster; banned on World).
- **Revenue data:** Almost no builder has published revenue. The only hard figures found: LINE's top Mini Dapp at about $773K (2025) [Reported], Cudis at "tens of thousands" [Verified], and Crowdfund campaigns. Remix plans to take a cut of ads and IAP [Reported].

---

## 5. Notable apps, winning categories, saturation

- **Categories that worked** (from rankings, editorial picks and builder posts):
  1. **Money tools and token mechanics:** Clanker, Mint.Club, Rounds.wtf, ORO/WLD claims, Morpho vaults, Noice tipping.
  2. **Prediction and betting:** Bracket/Bracky, Betttr, Megapot. Allowed on Farcaster, restricted on World.
  3. **Light social games with daily loops:** FarVille (farming), Drawcast (draw and guess), FarGuesser (GeoGuessr-like), Clankermon, Arrows, Farcade/Remix arcade.
  4. **Creator and community funding:** Crowdfund, Paragraph, Pods, TITLES.
  5. **On World specifically:** finance (Credit microloans), eSIM and top-ups, human-only social (Meritt), skill games.
- **Game-specific notes:**
  - World says "Games have been popular" [Reported, Blockworks]. One Remix Snap App, Pixel Survivors, hit #124 on Farcaster in a day [Reported].
  - Remix promotes only "graduated" games with 500+ unique players to Snap Apps on Farcaster, Base and World [Reported].
- **Saturation:**
  - Rankings are crowded with token and airdrop apps. The CastOut-style community game seasons (Yoink, /fctrivia) show demand for social competition, not deep games.
  - Many 2025 "Monad", "GM" and "check-in" mini apps were farm-bait clones (e.g. lists of "12 Monad mini apps to interact with") [Reported, X post].
  - Builders report that fewer than 1% of World game users do anything beyond opening and adding the app [Unverified, Nicky Sap].

---

## 6. Real developer and user posts (builder voices)

1. **Builders Garden, "FarVille" alpha report (Paragraph, Feb 19, 2025)** [Verified]: "Farville became an onboarding tool for Farcaster itself."
   - Numbers: 7,671 registered players, >2,000 DAU, 84% planting daily, 33,185 daily quests by >2,500 players.
   - Lessons: players hit the level-20 cap in 10 days instead of a month ("level progression should be logarithmic, not linear"); the economy needs more coin sinks; a 6-hour wait after the first harvest hurts onboarding; donations, trades and leaderboards drove virality.
   - On World App: "the experience within the World App is super smooth".
   - https://paragraph.com/@builders-garden/mini-apps-1
2. **Builders Garden, "Come for the mini app, stay for the network" (May 23, 2025)** [Verified]: "Miniapps are the spark, the network is the fire."
   - Mini apps pull in non-crypto users, such as family members who play daily without using the rest of Warpcast.
   - https://paragraph.com/@builders-garden/come-for-the-mini-app-stay-for-the-network
3. **Tamas Torok, Drawcast retention guide (Paragraph, Nov 11, 2025)** [Verified]: "Deliver the core value as fast as possible."
   - Numbers: DAU went from 50–60 (May 2025) to 300–450 (Nov 2025). Week-1 retention was 18.7% and rose to about 20–21% after making "Guess" the default landing screen. Users who guessed correctly on their first visit retained at 47%, and claiming a treasure chest correlated with 38–41%.
   - Lessons: guessing (a short feedback loop) retains better than drawing, and retention falls as the audience broadens.
   - https://paragraph.com/@product/mini-app-retention
4. **Bracky team, interviewed on Neynar's blog (Jul 23, 2025)** [Verified]: "we wouldn't have even tried the experiment if the cost to do so had been higher."
   - Mechanics: an agentic sports-betting app in the feed. Keyword webhooks find people discussing games and send a small token transfer with an invite, which produced 500%+ net-new users per game. Neynar notifications saved about a week of engineering. The team airdropped 2% of supply, gated by Neynar reputation score.
   - https://neynar.com/blog/bracky-agentic-sports-betting-on-farcaster
5. **Seed Club, "The medium is the mini app" (Jul 2, 2025)** [Verified]: "We develop distribution-first software, which is software that meets people where they already are."
   - Their Crowdfund mini app hit #1 in the rankings. The Los Fomos podcast raised $10K in a themed 14-day campaign, plus $2.5K via Clanker token fees.
   - https://paragraph.com/@seedclubhq/the-medium-is-the-mini-app
6. **Nicky Sap, "Are We Still Doing Mini Apps?" (Substack, Apr 24, 2026)** [Verified as a builder's account; the numbers he cites are Unverified]: his Solana mini app, promoted on the big screen at a May 2025 event, went from under 1K to over 30K users in a day, but most were airdrop farmers who did little onchain.
   - "The chain is winning. The users, creators, and builders, not so much." He now treats mini apps as a complement to native and web apps.
   - https://nickysap.substack.com/p/are-we-still-doing-mini-apps
7. **Nicky Sap, "Farcaster Was 'Dead,' So I Started Building" (Mar 27, 2026)** [Verified]: built Juke, a live-audio Farcaster client, as a **native** app because "If the audio dies when you lock your phone, nothing else matters". This is a limit of the webview mini app format.
   - Uses cast reply threads as chat so non-users can join. Plans no token; paid host features instead.
   - https://nickysap.substack.com/p/farcaster-was-dead-so-i-started-building
8. **World Mini App creators (world.org, Mar 2025)** [Verified]: the Credit (microloans) creator says "Credit has already reached over 70,000 users."
   - https://world.org/blog/announcements/world-launches-mini-apps-300k-dev-rewards-pilot-inspire-human-first-apps
9. **Smaller builder casts and posts seen in search, not readable here** [Unverified]:
   - Natalie D, "How I Vibe-coded My First Farcaster/Base Mini-app 'Content Hunt' in a Month with $60" (Medium).
   - @icedpourover "My first mini app is here!" cast.
   - @hopscup.base.eth "Built my first app on Base", "still very raw … transactions work, users are counted".
   - A livestream mini app builder reported a ~25% viewership lift.
   - URLs: https://natalie-d.medium.com/how-i-made-my-first-farcaster-mini-app-content-hunt-in-a-month-with-60-f3165948276f, https://farcaster.xyz/icedpourover/0x5adf0b8d, https://farcaster.xyz/hopscup.base.eth/0xe402644c

**Cross-cutting lessons:**
- Launch spikes are mostly farmers.
- Short feedback loops and the "aha" moment in the first session drive week-1 retention.
- Notifications and reputation-gated airdrops beat paid amplification.
- The webview format limits background audio and other native features.
- Platform dependence is the biggest risk: Base removed support about 9 months after launch.

---

## 7. Marketing and distribution tactics that worked

- **Feed-native embeds:** a shareable result card after each action ("@alice scored 91 points") with the app URL embedded in the cast. Make preview images legible at small size and include social proof [Verified, Builders Garden viral guide].
- **Social-graph pre-fill:** show friends and followers who play, with leaderboards ("3 of your followers also played today") [Verified].
- **Notifications** for return visits: bet outcomes, "2 hours to vote". Bracky and the Builders Garden guide both credit them [Verified].
- **Pre-save or referral lists before launch**, with rewards for early signups: Betttr's mock-bet pre-save with a 0% fee for winners [Verified].
- **Keyword-webhook outreach plus micro-token "gas" gifts** to start wallets, gated by a reputation score (Neynar score) to avoid farmers [Verified, Bracky].
- **Founder casting and channel presence:** about 4+ founder casts a week and a weekly post in two relevant channels. An agency audit of 18 apps claims a 14.6x gap in week-4 WAU (4,200 vs 287) between top-quartile and median apps, and $3.14 vs $42.80 cost per retained WAU [Unverified; vendor audit, anonymized, correlational].
- **Action-based points instead of snapshot airdrops:** the same audit's token-led app fell from 11.4K WAU to 312 by week 4 [Unverified].
- **Multi-host shipping:** Farcaster + Base + World (Builders Garden, Remix Snap Apps). Now harder, because Base dropped the spec.
- **Platform levers:** featuring on Base, rankings and Rewards leaderboards on Farcaster, Dev Rewards leaderboards on World, and hackathons and accelerators (World Build, Onchain Summer).
- **Themed, time-boxed campaigns** treated as content: Los Fomos ran 14 days with a daily theme [Verified].

---

## 8. Gaps and opportunities

1. **Skill-based, proof-of-human games on World App.** World bans chance-based mechanics but allows skill prizes, and sybil-resistant World ID makes fair leaderboards, tournaments and "humans-only" multiplayer credible. This is the one host still paying developers and growing. Few non-claim apps hold attention, and less than 1% of users go beyond opening a game [Unverified], so a game with a genuine daily loop stands out.
2. **Portable "build once" cross-host game layer.** After the Base/Farcaster split, identity, notifications and manifests diverge (FID vs wallet vs World ID). Tooling or a game studio that ships one web game to Farcaster, World App, Coinbase Wallet's browser, Telegram and LINE, with a shared leaderboard, fills a gap. Remix is the main incumbent, at roughly 1M players [Unverified].
3. **Social and asynchronous casual formats with short loops** (draw and guess, daily puzzles, guess-the-place, farming with friends) that turn every result into a feed post. These retained better than token-first apps, and the Drawcast and FarVille data are the clearest public evidence.
4. **Analytics and retention tooling:** no public cross-host dashboard of opens, retention, notification opt-ins or revenue exists [Reported, arcabot]. Builders hand-roll analytics.
5. **Asia via LINE/Kaia:** large reach (196M LINE users), with games already the leading category. Less crowded with Western builders, but 2026 data is missing.

---

## 9. Risks

- **Platform risk (highest):**
  - The Base App adopted and then removed Farcaster mini apps in about 9 months, and was renamed back to Coinbase Wallet.
  - Farcaster changed owners twice in 2026. The new owner applies retroactive, AI-enforced conduct rules, and an "access NFT / social smart contract" gate could shrink the active base further.
  - World reward programs are time-boxed pilots.
- **Small audience:** Farcaster is at about 34K DAU and 250K MAU, small compared with mainstream mini game hosts. Base App numbers were never disclosed.
- **Sybil, bots and farmers:** Farcaster DAU is considered bot-inflated (only 4,360 Power Badge accounts) [Unverified]. Launch spikes are farmers (30K in a day). World ID mitigates this, but about 40% of World mini app activity is token claims [Unverified].
- **Crypto volatility:** reward and token values move with WLD, ETH and memecoins. Hamster Kombat ($HMSTR down 98%+) and Notcoin (down ~99%) show the token-led fade [Unverified, cited by Nicky Sap].
- **Regulation:**
  - Betting, lotteries and slots carry gambling-law exposure (banned on World).
  - Token pre-sales are banned on World.
  - World faces regulatory pushback in several countries over biometric data. Not researched here; World Pay returns `user_blocked` in unsupported regions [Verified].
  - Apple's NFT rules limit purchase CTAs on iOS [Verified, World guidelines].
- **Format limits:** a webview cannot run background audio or deep native features, and load-time targets are tight (2–3 s).
- **Monetization depends on subsidies:** most builder income was platform rewards, not user spend, and those programs are being cut (Base) or are time-limited (World).

---

## 10. Data not found or not verified

- Base App MAU/DAU, number of mini apps, and the date of the Coinbase Wallet rename.
- Any Farcaster mini app count or official per-app usage after mid-2025. Farcaster developer-reward amounts per app. Status of mini apps under Network School.
- World developer-reward terms for 2026, and official 2026 weekly mini app users (only the third-party Humanary directory).
- Builder revenue figures for any Farcaster or World game.
- LINE Mini Dapp data after Mar 2025.
- Farcaster casts and X posts could not be read directly, so builder posts quoted here come from Paragraph, Substack and Neynar blogs.

---

## Sources

- Nicky Sap, "Are We Still Doing Mini Apps?" (Apr 24, 2026): https://nickysap.substack.com/p/are-we-still-doing-mini-apps
- Nicky Sap, "Farcaster Was 'Dead,' So I Started Building" (Mar 27, 2026): https://nickysap.substack.com/p/farcaster-was-dead-so-i-started-building
- The Block, Base App removes Farcaster-powered Talk feed (Feb 10, 2026): https://www.theblock.co/news/ecosystems/2026-02-10-base-app-removes-farcaster-powered-talk-feed-to-sharpen-focus-on-onchain-trading-389191
- The Defiant, Base App cuts Creator Rewards: https://thedefiant.io/newsletter/defi-daily/base-app-cuts-creator-rewards
- Base Build on X, "We're Updating How Apps Work in the Base App" (Mar 2026): https://x.com/buildonbase/status/2032126286542311778
- Base docs, Migrate to a Standard Web App: https://docs.base.org/apps/guides/migrate-to-standard-web-app
- Base docs, Migrated and Deprecated Products: https://docs.base.org/sdks/migrated-products#minikit-and-mini-apps
- Base docs, Successful mini apps in TBA (now deprecation note): https://docs.base.org/cookbook/successful-miniapps-in-tba
- Base docs, Featured guidelines: https://docs.base.org/mini-apps/featured-guidelines/overview
- Base docs, Rewards: https://docs.base.org/mini-apps/growth/rewards
- Onchain Summer Awards (Devfolio): https://onchain-summer-awards.devfolio.co/
- arcabot, "Base and Farcaster Split the Mini App Stack" (May 13, 2026): https://paragraph.com/@arcabot/base-and-farcaster-split-the-mini-app-stack
- Yahoo Finance / 99Bitcoins, Farcaster denies shutdown, returns $180M after Neynar takeover (Jan 23, 2026): https://finance.yahoo.com/news/farcaster-denies-shutdown-returns-180m-120502782.html
- Cointelegraph, Balaji's Farcaster takeover and bans (Oct 16, 2026): https://cointelegraph.com/news/balajis-singapore-of-social-media-begins-with-a-wave-of-bans
- TechFlow, Farcaster acquired by Network School: https://www.techflowpost.com/en-US/newsletter/140159
- CoinCodex, Network School acquires Farcaster: https://coincodex.com/article/93808/balaji-srinivasans-network-school-acquires-farcaster-starts-banning-users-for-alleged-misconduct
- BlockEden/Bex, "Farcaster in 2025: The Protocol Paradox" (Oct 28, 2025): https://bex.co/blog/2025/10/28/farcaster-in-2025-the-protocol-paradox/
- Blockworks, Farcaster hits 100K+ funded wallets: https://blockworks.co/news/farcaster-app-100k-funded-wallets
- Farcaster Mini Apps docs: https://miniapps.farcaster.xyz/docs/getting-started
- Neynar, What are mini apps: https://docs.neynar.com/docs/what-are-mini-apps
- Neynar blog, Bracky: Agentic Sports Betting on the Feed (Jul 23, 2025): https://neynar.com/blog/bracky-agentic-sports-betting-on-farcaster
- Builders Garden, Mini apps / FarVille report (Feb 19, 2025): https://paragraph.com/@builders-garden/mini-apps-1
- Builders Garden, Come for the mini app, stay for the network (May 23, 2025): https://paragraph.com/@builders-garden/come-for-the-mini-app-stay-for-the-network
- Builders Garden, How to Build Viral Farcaster Mini-Apps (Apr 3, 2025): https://paragraph.com/@builders-garden/viral-farcaster-mini-apps
- Tamas Torok, Stop Losing Users: mini app retention (Nov 11, 2025): https://paragraph.com/@product/mini-app-retention
- Seed Club, The medium is the mini app (Jul 2, 2025): https://paragraph.com/@seedclubhq/the-medium-is-the-mini-app
- Bankless, 20 Farcaster Mini Apps (Apr 7, 2025): https://www.bankless.com/read/20-farcaster-mini-apps
- Bankless, Back to Farcaster: https://www.bankless.com/read/back-to-farcaster
- Bankless, Farcaster Fires Up: https://www.bankless.com/read/farcaster-fires-up
- FORKOFF, Farcaster Mini App Distribution: 6 Loops, 14.6x (Apr 30, 2026; vendor audit): https://forkoff.xyz/blog/ecosystem/farcaster-mini-apps-distribution-2026
- Blockworks, Remix raises $5M seed: https://blockworks.co/news/remix-5m-seed-funding
- PlayToEarn, Farcade rebrands to Remix and launches Snap Apps: https://playtoearn.com/news/farcade-rebrands-to-remix-and-launches-snap-apps
- Natalie D (Medium), Content Hunt mini app: https://natalie-d.medium.com/how-i-made-my-first-farcaster-mini-app-content-hunt-in-a-month-with-60-f3165948276f
- Farcaster cast, @icedpourover: https://farcaster.xyz/icedpourover/0x5adf0b8d
- Farcaster cast, @hopscup.base.eth: https://farcaster.xyz/hopscup.base.eth/0xe402644c
- TON Daily on X, 12 Monad mini apps on Farcaster: https://x.com/TONDailyTK/status/1930100328374120509
- World, Mini Apps 1.2 and $300K Dev Rewards pilot (Mar 27, 2025): https://world.org/blog/announcements/world-launches-mini-apps-300k-dev-rewards-pilot-inspire-human-first-apps
- World, Dev Rewards increase to $100K/week, 500+ Mini Apps (Oct 3, 2025): https://world.org/blog/announcements/dev-rewards-pilot-increases-to-100k-per-week-as-the-world-ecosystem-surpasses-500-mini-apps
- World, Network growth helps Mini Apps developers reach millions daily (Dec 5, 2024): https://world.org/blog/announcements/world-network-growth-helps-mini-apps-developers-reach-millions-daily
- The Block, World's mini app ecosystem holds steady at 500,000 weekly users (Jun 20, 2025): https://www.theblock.co/news/ecosystems/2025-06-20-worlds-mini-app-ecosystem-holds-steady-at-500000-weekly-users-amid-us-launch-and-new-partnerships-359061
- Blockworks, World launches Mini Apps 1.2: https://blockworks.co/news/world-launches-mini-apps-1-2
- Crypto Briefing, MiniKit 2.0: https://cryptobriefing.com/minikit-2-0-launch-app-development/
- World docs, Mini Apps intro: https://docs.world.org/mini-apps
- World docs, App Guidelines: https://docs.world.org/mini-apps/guidelines/app-guidelines.md
- World docs, Mini App Store: https://docs.world.org/mini-apps/quick-start/app-store.md
- World docs, Pay command: https://docs.world.org/mini-apps/commands/pay.md
- Humanary, World MiniApps rankings (third-party): https://miniapps.humanary.world/en/apps
- Alchemy, World Mini App builder program: https://www.alchemy.com/blog/world-mini-app-builder-program
- Kaia blog, Mini Dapp on LINE attracts 35M users in first month: https://blog.kaia.io/kaia-mini-dapp-on-line-messenger-attracts-35-million-users-in-its-first-month-of-launch/
- LINE Corp press release (Mar 6, 2025): https://www.linecorp.com/pr/news/global/20250306/
- The Block, LINE introduces Telegram-style Dapps: https://www.theblock.co/post/336294/line-introduces-telegram-style-dapps-to-boost-web3-adoption-in-asia

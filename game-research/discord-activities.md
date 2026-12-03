# Discord Activities (Embedded App SDK) and Discord's app / monetization ecosystem

*Research date: 2026-12-03. Labels: **Verified** = Discord primary source (blog, docs, press release, case study published by Discord); **Reported** = press or third-party write-up; **Unverified** = single vendor/blog claim with no cited source, or conflicting figures. Discord-published case studies count as primary sources, but they are promotional and only cover the winners.*

## Summary

- **What:** Activities are HTML5 web apps that run in an iframe inside Discord voice calls, text channels and DMs, on desktop, web and mobile. They use the Embedded App SDK. The SDK opened in March 2024, and Activities opened to all developers with discovery and in-app purchases on **26 Sep 2024** (Verified).
- **Scale:** Discord has 200M+ MAU (Discord 2024–25 figures) and 90M+ DAU (Discord, Mar 2026). Discord says apps are used by more than 25% of MAU (Verified, Sep 2024). **Discord publishes no Activities-specific MAU or revenue figure.**
- **Breakout titles:** *Death by AI* (Playroom): ~7M players within weeks, 700K peak DAU. *Chef Showdown* (Mojiworks): 14M+ players. *Farm Merge Valley* (CoolGames/Keesing): six-figure first-month revenue on Discord. *Krunker Strike* (FRVR): player base more than doubled. All Verified, from Discord's own pages.
- **Money:** Native SKUs (subscriptions, durable and consumable one-time purchases). Discord takes a 15% platform fee on a team's first US$1M and 30% after that, calculated after taxes and processing fees (Verified/Reported). Launch IAP was limited to developers in the US, UK and EU, on desktop. There is **no developer fund** I could find.
- **Direction of travel:** Discord's 2025–26 developer messaging (GDC 2026, the monthly newsletters) centres on the **Social SDK, Social Commerce / Game Shop, Quests (ads) and Game Profiles** for *external* games. Activities barely appear. This is my inference, and it suggests Activities are now a lower internal priority.
- **The big caveat:** discovery is weak. There is no global storefront. Growth comes from friend groups and voice calls, and developers themselves say the platform is "not yet" a place to earn significant revenue.

---

## 1. What it is, launch and status, how users discover and play

| Item | Detail | Label / source |
|---|---|---|
| Tech model | Single-page web app in an iframe. It talks to the Discord client over postMessage through `@discord/embedded-app-sdk`. All traffic is proxied via `https://<app-id>.discordsays.com` under a strict CSP. | Verified ([docs](https://docs.discord.com/developers/activities/how-activities-work); [GitHub](https://github.com/discord/embedded-app-sdk)) |
| SDK developer preview | Embedded App SDK available to all developers from 18 Mar 2024 (GDC 2024). Before that, Activities were first-party or partner-only (Putt Party, Gartic Phone, Watch Together, Poker Night, Chess in the Park, Blazing 8s and others). | Verified ([GDC 2024 blog](https://discord.com/blog/headed-to-gdc-2024-check-out-the-latest-news-for-discord-game-devs)); Reported ([Slashdot](https://games.slashdot.org/story/24/03/12/2010235/discord-opens-up-to-games-and-apps-embedded-in-its-chat-app)) |
| Activities in text chats | Activities could launch in any text channel or group DM, no voice call needed, from Jul 2024. | Reported ([AlternativeTo](https://alternativeto.net/news/2024/7/discord-introduces-activities-feature-to-text-chats)) |
| General availability | 26 Sep 2024: "officially opened Discord Activities to all developers", with verification, opt-in discovery, IAP and Premium Apps SKUs. | Verified ([Discord blog](https://discord.com/blog/build-where-the-world-plays)) |
| App Launcher | Launched 24 Sep 2024 on mobile and desktop. It sits beside the chat bar and at the bottom of voice calls, with search, "Trending" and "Popular" lists, and user-installable apps that follow you across servers and DMs. "Over 2,000" apps at launch (bots and Activities combined). | Verified ([Discord blog](https://discord.com/blog/discover-more-ways-to-play-with-apps-now-anywhere-on-discord)) |
| Social surfaces | Rich embeds for invites; "Playing X / Join" shown in chat, member lists and profiles. | Verified ([blog](https://discord.com/blog/build-where-the-world-plays)) |
| Session model | An instance is tied to a voice channel or DM and closes when the last participant leaves. The docs recommend 3–8 players and say to plan for 25+ in a call. | Verified ([design patterns](https://docs.discord.com/developers/activities/design-patterns)) |
| Status in late 2026 | Live. Embedded App SDK v2.5.0 was reportedly released 5 May 2026. No Activities headline at GDC 2026. | Unverified for the version ([Cinevva](https://app.cinevva.com/guides/publish-game-discord-activities)); Verified that GDC 2026 is Social SDK-focused ([GDC 2026 blog](https://discord.com/blog/building-on-the-social-layer-of-games-whats-new-from-gdc-2026)) |

## 2. Audience size and engagement

**Platform-level (all Verified unless noted):**
- 200M+ monthly users, and 90%+ of them play games: "over 1.5 billion hours playing thousands of titles each month" ([Sep 2024 blog](https://discord.com/blog/build-where-the-world-plays)).
- **Apps used by over 25% of MAU** (bots and Activities together, Sep 2024). Improved discovery added "an additional 1 million game launch days each month" (same source). "Tens of thousands of developers" started building after the preview.
- 90M+ DAU; profiles viewed by ~133M users/month ([GDC 2026 blog](https://discord.com/blog/building-on-the-social-layer-of-games-whats-new-from-gdc-2026), Mar 2026).
- 5B+ hours of PC gameplay detected 15 Dec 2025 – 15 Jan 2026; 10,000 unique PC titles played in Dec 2025 (Reported, a Discord developer advocate quoted by [PocketGamer.biz](https://www.pocketgamer.biz/discords-plans-for-acquisition-retention-and-monetisation/), Mar 2026).
- Third-party MAU estimates for 2025 range from 200M to 259M (Reported/Unverified; e.g. [DemandSage](https://demandsage.com/discord-statistics/), [Backlinko](https://backlinko.com/discord-users)).

**Activity-specific numbers (no official aggregate exists):**

| Activity (studio) | Numbers | Label / source |
|---|---|---|
| Death by AI (Playroom) | ~7M players and 1M+ hours "in just weeks" | Verified ([Discord blog](https://discord.com/blog/build-where-the-world-plays)) |
| | 5M users in week 1; peak 700K DAU; avg ~400K daily players (Discord + web); peak 50K users/hour; 1.36M hours in 30 days; 85% of games had 3+ players | Verified-by-developer ([Playroom Substack, Jun 2024](https://playroom.substack.com/p/discord-activity-playbook)) |
| | >70% of week-1 sessions had 3+ friends; >30% D7 engagement "for many weeks"; "thousands of subscribers within the first month" | Verified ([Discord case study](https://discord.com/build-case-studies/playroom)) |
| Chef Showdown (Mojiworks) | 1M players on launch weekend (Oct 2023 global launch); 14M+ players to date; 3x session time vs their other platforms; collaborative mode +50% new-user retention, +30% play time vs PvP/PvE | Verified ([Discord case study](https://discord.com/build-case-studies/mojiworks)) |
| Farm Merge Valley (CoolGames / Keesing) | Discord launch Aug 2024; six-figure revenue in month 1, "on track" for seven figures in year 1; ~300K official server members within 6 months; 300+ concurrent in server voice chats; ARPDAU 56% higher for official-server players | Verified ([Discord case study, Mar 2025](https://discord.com/developer-case-studies/farm-merge-valley)); Reported ([Automaton, Nov 2024](https://automaton-media.com/articles/newsjp/farm-merge-valley-20241112-317789/)) |
| | Server at ~358–365K members in later snapshots; 400K+ active players across Facebook + Discord | Reported ([Discord server page](https://discord.com/servers/farm-merge-valley-1158408201344135258), [Keesing](https://www.keesing.com/brands/farm-merge-valley/)) |
| Krunker Strike FRVR (FRVR) | Player base "more than doubled" after the Discord launch; no absolute numbers | Verified ([Discord case study](https://discord.com/build-case-studies/frvr)) |
| Word Rummy (Stone Fruit Studio) | 2,000+ players in first month (small-studio baseline) | Verified-by-developer ([Substack devlog, Mar 2025](https://brittgibbons.substack.com/p/dev-log-series-building-a-game-for)) |

**Not found:** total Activity MAU or DAU, an official top-Activities chart with numbers, average retention, or the share of Activity sessions on mobile versus desktop.

## 3. Developer access: SDK, tech stack, review, limits

- **Cost:** Free to create an app and enable Activities in the Developer Portal (Verified, [docs](https://docs.discord.com/developers/platform/activities)).
- **Stack:** Any web tech: HTML5/JS frameworks, WebGL, Phaser, PlayCanvas, Unity WebGL and Godot web export. Native-only engines are out. Multiplayer needs your own game server (e.g. Mojiworks uses PlayCanvas + Heroic Labs Nakama; Playroom uses Playroom Kit) (Verified, [Mojiworks case study](https://discord.com/build-case-studies/mojiworks); Reported, [Cinevva](https://app.cinevva.com/guides/publish-game-discord-activities)).
- **Auth flow:** `ready()` → `authorize()` → `authenticate()` via OAuth2. Minimum scopes are `identify` plus others as needed (Verified, [GitHub SDK](https://github.com/discord/embedded-app-sdk)).
- **Network limits:** All requests go through the Discord proxy. Every external domain (API, CDN, game server) needs a URL mapping or `patchUrlMappings`, and unmapped calls fail with `blocked:csp`. This is the most common source of friction (Verified docs; developer comments in the [Playroom case study](https://discord.com/build-case-studies/playroom): "Proxy setup needed for third-party domains").
- **Review / verification:** Anyone can ship privately to their own servers and playtesters. Appearing in the App Launcher and App Directory needs **app verification plus opt-in to Discovery**, and it can take up to 30 hours to show up (Verified, [Sep 2024 blog](https://discord.com/blog/build-where-the-world-plays); the [support article](https://support-dev.discord.com/hc/en-us/articles/21204493235991-How-Can-Users-Discover-and-Play-My-Activity) was 403 when fetched, so the 30-hour figure is Reported via search snippet). Payouts need separate approval from Developer Support (Reported, [Cinevva](https://app.cinevva.com/guides/publish-game-discord-activities)).
- **Mobile:** Activities run on mobile clients. The docs warn about safe areas, notches, Android back buttons and WASM compile stutter on older iOS devices. One third-party source claims mobile compatibility (touch and safe area) is now enforced for approval (Unverified, [Discord-Media](https://discord-media.com/en/news/development-2025-the-complete-year-in-review-api-migration-guide.html)).
- **Size:** No published bundle-size limit, but heavy WebGL loads lose players inside a chat window (Reported).
- **Security:** SDK data "can be spoofed by a malicious client". Entitlements must be verified server-side through the HTTP API (Verified, [IAP docs](https://docs.discord.com/developers/monetization/implementing-iap-for-activities)). Browser games are open to tampering, so competitive anti-cheat titles fit poorly (Reported, [StraySpark](https://www.strayspark.studio/blog/discord-activities-embedded-app-sdk-indie-game-distribution-2026)).
- **Related SDK:** The **Discord Social SDK** (announced at GDC on 17 Mar 2025; communications features opened 13 Aug 2025) is a *different* product for native games: friends lists, lobbies, cross-platform chat and voice. It is free, and players don't need Discord accounts (Verified, [press release](https://discord.com/press-releases/social-sdk-ingame-communications); Reported, [TechCrunch](https://techcrunch.com/2025/03/17/discord-launches-sdk-to-help-developers-enhance-social-experiences-in-their-games)).

## 4. Monetization

| Item | Detail | Label / source |
|---|---|---|
| SKU types | Subscriptions (user or server), durable one-time, consumable one-time. Listings can be "Store and API" (buyable from the App Directory store page without opening the Activity) or "API only" (in-Activity storefront). SKUs can never be deleted. | Verified ([IAP docs](https://docs.discord.com/developers/monetization/implementing-iap-for-activities), [App monetization](https://docs.discord.com/developers/platform/app-monetization)) |
| SDK calls | `getSkus()`, `getEntitlements()`, `startPurchase()`, `ENTITLEMENT_CREATE` event | Verified (same) |
| Region / platform at launch | IAP for developers in the **US, UK and EU, on desktop**, with expansion to more regions "soon". I found no confirmation of Activity IAP on iOS or Android. | Verified ([Sep 2024 blog](https://discord.com/blog/build-where-the-world-plays)); mobile status Unknown |
| Platform fee | **15% on a developer team's first US$1M cumulative gross ("Growth Tier"), then 30% ("Standard")**, effective 6 Jun 2024. It is applied after taxes, payment processing and transaction fees. An older developer-support article states 85% to the developer. | Verified via search snippets of Discord support pages ([Required Support](https://support-dev.discord.com/hc/en-us/articles/23810643331735-Premium-Apps-Required-Support-for-Monetizing-Apps), [Payout](https://support-dev.discord.com/hc/en-us/articles/17299902720919-Premium-Apps-Payout); both returned 403 to direct fetch); Reported ([GIGAZINE](https://gigazine.net/gsc_news/en/20240607-discord-monetization-terms/)) |
| Processing fee | ~6% on desktop/browser payments; payout review after the first US$100 | Unverified ([Cinevva](https://app.cinevva.com/guides/publish-game-discord-activities), not found on a Discord page) |
| Developer complaints | Community post "Lower Premium App Subscriptions fees": "we only receive 70% of the tiny profits we MAY do" (pre-Growth-Tier era) | Reported ([Discord community](https://support.discord.com/hc/da/community/posts/22834240582423-Lower-Premium-App-Subscriptions-fees)) |
| Developer fund | **None found.** Discord ran "App Pitches 2024" and a **2025 Buildathon** (bots, Activities and games; champions announced Jan/Feb 2026). Prizes weren't stated on the pages I fetched. | Verified ([App Pitches](https://discord.com/blog/app-pitches-2024), [Newsletter Feb 2026](https://discord.com/developer-newsletter/february-2026)) |
| Adjacent monetization (not Activities) | **Social Commerce / Game Shop** (Marvel Rivals pilot Dec 2025, Rust 2026; invite-only; 41% of purchases were gifts). **Quests** video ads (96% median completion) and **Instant Play Quests** (cloud-streamed trials, up to 4x new-user trial rate). **Orbs** currency. | Verified ([GDC 2026 press release](https://discord.com/press-releases/discord-deepens-its-ability-to-drive-growth-for-games)) |

**Observed models:** Death by AI sold **subscription tiers** ("thousands of subscribers within the first month", which funded a live-ops team). Farm Merge Valley sells **consumable resources** (F2P speed-ups). Krunker Strike runs cosmetic IAP experiments. Discord's design guide warns against login walls, paywalls and pay-to-win, and pushes cosmetics ([design patterns](https://docs.discord.com/developers/activities/design-patterns)).

## 5. Top and notable Activities, winning genres, saturation

- **First-party / launch partners:** Watch Together (YouTube), Putt Party, Gartic Phone, Poker Night, Chess in the Park, Blazing 8s, Land-io, Bobble League, Sketch Heads, Know What I Meme, Whiteboard (Verified that they exist, from [Discord blog](https://discord.com/blog/discover-more-ways-to-play-with-apps-now-anywhere-on-discord); no usage numbers published).
- **Third-party breakouts:** Death by AI (AI party game), Chef Showdown (co-op cooking), Farm Merge Valley (idle/merge farming), Krunker Strike FRVR (FPS), Rythm (music listening), Arena Kingdoms (server-vs-server auto-battler, Captain.tv) ([a16z, Sep 2024](https://a16z.com/discord-activities-social-gaming/)).
- **What wins (consistent across sources):**
  1. **Social party / social deduction / drawing and word games** for 3–8 friends in voice. Death by AI had 85% of games with 3+ players.
  2. **Co-op over PvP:** Mojiworks saw +50% new-user retention in collaborative tests.
  3. **"Hang-out" idle / merge games** played *while* in voice. Farm Merge Valley has channels such as "Sleeping Farmers" and "Quiet Playrooms", with players idling in voice for hours (Automaton).
  4. **Server-as-guild mechanics** (clan tags, server vs server). This is Playroom's "solo → friends → guilds" ladder.
  5. Short sessions (5–15 min); Discord users "engage in shorter gameplay sessions" (Farm Merge Valley case study).
- **Poor fits / oversaturated:** Playroom says hyper-casual and hardcore MMO-style games are poor fits. Forced 2-player minimums hurt. Long single-player narrative, heavy-asset and anti-cheat-dependent competitive games fit poorly ([StraySpark](https://www.strayspark.studio/blog/discord-activities-embedded-app-sdk-indie-game-distribution-2026)). **Inferred saturation:** drawing and guessing clones (Gartic-likes), trivia, card games (UNO-likes), and generic .io / HTML5 portal ports. Many web-portal studios ported catalogue games after GA. I found no source that quantifies this, so treat it as Unverified.

## 6. Real developer and user posts

*Caveat: my search budget ran out before I could find Reddit (r/discordapp, r/gamedev, r/IndieDev), X/Twitter or Hacker News threads, so none are quoted here. Most of the material below is developer-authored but hosted or curated by Discord, which creates survivorship bias.*

1. **Tabish Ahmed, Playroom (Death by AI): "Discord Activity Playbook"** (Jun 13, 2024), [playroom.substack.com](https://playroom.substack.com/p/discord-activity-playbook).
   *Numbers:* 5M users in week 1, 700K peak DAU, ~400K avg daily, 1.36M hours/30 days, 85% of games with 3+ players. No revenue disclosed.
   *Quotes:* "It's not yet a perfect platform where you can launch and start earning significant revenue"; "Discord currently offers limited in-app purchase (IAP) methods and only a single subscription type"; "There is no efficient way to notify users about new content unless they are part of your server."
   *Lessons:* design for solo → friends → guilds; launch localized; plan async catch-up; avoid hyper-casual.
2. **Playroom case study (Discord)**, [discord.com/build-case-studies/playroom](https://discord.com/build-case-studies/playroom).
   *Numbers:* ~7M users in weeks; >30% D7 "for many weeks"; thousands of subscribers in month 1.
   *Quote:* "We had a build of our game running within a day of getting access to the platform." *Lessons:* launch one region, then global; ship 10+ languages; use a bot user to re-engage players; push updates at 11pm–2am PST.
3. **Mojiworks (Chef Showdown)**, [discord.com/build-case-studies/mojiworks](https://discord.com/build-case-studies/mojiworks).
   *Numbers:* 1M players on launch weekend, 14M+ total, 3x session length, +50% retention in co-op tests.
   *Quote:* "Joining Activities in progress is very easy (even from phones!)". A player said: "I usually just play browser games, so having a voice channel is really helpful."
   *Lessons:* ask "why would your player come to Discord to play your Activity?"; soft launch for 6 months; use your own server for feedback.
4. **FRVR (Krunker Strike)**, [discord.com/build-case-studies/frvr](https://discord.com/build-case-studies/frvr).
   *Numbers:* player base more than doubled. *Quotes:* Chris Benjaminsen: "Discord is the most exciting new games channel by a wide margin"; but also "still far away from being completely satisfied with our monetization layer."
   *Lessons:* load-test ahead of a featuring spike; use native voice and video.
5. **CoolGames / Keesing (Farm Merge Valley)**, [discord.com/developer-case-studies/farm-merge-valley](https://discord.com/developer-case-studies/farm-merge-valley).
   *Numbers:* six figures in month 1, seven figures projected for year 1; ~300K server members in 6 months; +56% ARPDAU for server members.
   *Lessons:* in-game CTA to join the official server; voice-channel co-play; giveaways and events; tune progression for short sessions.
6. **Brittany Gibbons, Stone Fruit Studio: "Dev Log Series: Building a Game for Discord Activities"** (Mar 24, 2025), [brittgibbons.substack.com](https://brittgibbons.substack.com/p/dev-log-series-building-a-game-for).
   *Numbers:* 3 casual Activities shipped in 3 months; best one (*Word Rummy*) 2,000+ players in month 1. This is a realistic small-studio baseline, far below the case-study winners.
   *Quote:* "Discord's server-based structure naturally encourages games to spread virally through community-driven word-of-mouth."
7. **StraySpark studio: "Shipping Indie Games on Discord Activities… Playbook for 2026"** (May 14, 2026), [strayspark.studio](https://www.strayspark.studio/blog/discord-activities-embedded-app-sdk-indie-game-distribution-2026).
   An indie studio's view. It estimates a successful Activity gets "thousands to tens of thousands of plays" against hundreds of thousands for a good Steam launch, and calls Discord "an additive channel for most studios, not a primary one" (Unverified estimates).
8. **User-side behaviour: Automaton on Farm Merge Valley** (Nov 12, 2024), [automaton-media.com](https://automaton-media.com/articles/newsjp/farm-merge-valley-20241112-317789/).
   40–50 voice channels running at once, 300+ people in voice, players idling near 24h. When the server went down, chat filled with "everyone, good night" messages. This shows Activities working as *ambient hangout* games.
9. **Developer complaint:** Discord community thread "Lower Premium App Subscriptions fees" ([link](https://support.discord.com/hc/da/community/posts/22834240582423-Lower-Premium-App-Subscriptions-fees)): "we only receive 70% of the tiny profits we MAY do." This predates the Jun 2024 Growth Tier.

**Pattern across posts:** player counts can be huge and fast when a game gets featured or catches on in friend groups. Disclosed revenue is rare. The only hard monetization claim (Farm Merge Valley's six figures) comes from a game that already had a Facebook audience and a mature F2P economy.

## 7. Marketing and distribution tactics that worked

- **Seed an official server and pull players into it from inside the game.** Farm Merge Valley grew to ~300K members through in-game CTAs, and server members monetize 56% better. Playroom: without server membership there is "no efficient way to notify users."
- **Design for invites in voice calls:** rich-embed invites, "Join" on presence, and invite prompts placed throughout the game, not only on the start screen ([design patterns](https://docs.discord.com/developers/activities/design-patterns)).
- **Regional soft launch, then global** (Playroom; Mojiworks soft-launched for 6 months before a global launch).
- **Get verified, opt into Discovery, and aim for editorial placement** (App Launcher "Trending/Popular", curated collections). Discord says improved discovery added 1M game launch days/month ([blog](https://discord.com/blog/build-where-the-world-plays)).
- **Localize at launch:** Discord launches are global on day one, and localization was the top request from Death by AI's playtesters.
- **Bring an existing audience:** FRVR (Krunker) and CoolGames (Facebook) ported proven games with existing communities.
- **Community events, giveaways and voice co-play rooms** (Farm Merge Valley). Server-vs-server tournaments (Arena Kingdoms).
- **Paid community activations** through agencies such as Wildfire (claims reach of 44M+ members across Discord communities; Reported, [GamesBeat](https://gamesbeat.com/?p=314671)). Discord **Quests** ads are aimed at external games, not Activities.
- Streamers: no Activity-specific streamer data found.

## 8. Gaps and opportunities

1. **Discovery and re-engagement tooling is thin.** There is no global Activities storefront or push notifications, and re-engagement depends on server membership. *Opportunity:* games built around a **companion bot + server** loop (daily challenges posted to channels, async results, leaderboards per server) to make up for the missing notifications. Playroom used a bot user for exactly this.
2. **Server-scale ("guild") mechanics are underused.** Most Activities are friend-group party games. Server-vs-server, clan wars, community-wide persistent worlds and moderator-run event games (Arena Kingdoms is a rare example) use Discord's unique unit, the server. Few titles do this.
3. **Ambient / co-presence games.** Farm Merge Valley shows demand for low-attention games played while people hang out in voice for hours: idle, merge, cozy, builder. There are few of these compared with the crowded drawing, trivia and card clones.
4. **Async daily and shared-result games** (Wordle-style puzzles with server leaderboards) and **community-specific trivia / question packs** (StraySpark).
5. **Monetization tooling gaps** that a developer or middleware vendor could fill: Playroom notes sales, localized pricing and multiple subscriptions are "not straightforward". Activity IAP may still be desktop-only, and server subscriptions (one buyer unlocks for the group) are underused.
6. **AI-native social games:** Death by AI proved the format. AI-generated content scaled for groups is a differentiator, but inference costs need care (1.2B text characters/day at peak).
7. **Companion Activities for external games** (StraySpark): mini-games or teasers that funnel into a Steam wishlist or Game Shop, in line with Discord's 2026 Social Commerce push.

**Common complaints (developer side):** proxy and CSP friction, limited IAP options, the 30%-era fee level, weak notification and re-engagement, mobile performance (WASM on older iOS), and spoofable client data.

## 9. Risks

- **Platform priority risk (Inferred):** In 2025–26, Discord's developer marketing (GDC 2026, newsletters Sep 2025 – Nov 2026) focuses on the Social SDK, Social Commerce, Quests and Game Profiles. Activities and the Embedded App SDK are almost absent. Investment in Activities discovery may have plateaued. a16z warns that platform game channels have historically been "removed or throttled" (Facebook, Snap, FB Instant Games) ([a16z](https://a16z.com/discord-activities-social-gaming/)).
- **Corporate change:** Discord confidentially filed a draft S-1 on 6 Jan 2026, and an IPO is now expected in late 2026 or 2027 (Reported, e.g. [curvedtrading](https://curvedtrading.com/articles/en/investing/discord-ipo/)). Pressure to monetize could change fees and priorities. Mobile video ads are also arriving ([BGR](https://bgr.com/tech/discord-is-bringing-ads-to-mobile-but-its-not-all-bad-news/)).
- **Discoverability:** no storefront, and editorial placement is opaque. Without featuring or a viral friend-group hit, small studios see thousands, not millions, of players (Word Rummy: 2K in month 1).
- **Payouts and fees:** the 15% rate applies only to the first $1M, then 30%, after processing fees. Payouts need approval. Monetization is limited to developers in the US, UK and EU, and possibly to desktop. Refunds and chargebacks reduce net revenue.
- **Technical / security:** iframe sandbox, CSP proxy, browser tampering, and spoofable SDK data.
- **Policy:** Discord can change SDK behaviour, verification requirements (e.g. mobile compliance) and monetization terms at will. App Directory verification and Developer Policy apply. Activities are played by a young audience, which raises moderation and privacy obligations (anonymize cross-server users by default).
- **Revenue concentration:** the published monetization wins are ports of already-proven F2P games with existing audiences.

## Data I could not find

- Total Activities MAU/DAU, a ranked list of top Activities with numbers, or Discord's payouts to Activity developers.
- Whether Activity IAP now works on iOS/Android, and whether IAP expanded beyond the US, UK and EU.
- The current text of the Monetization Terms (the support pages returned 403 to direct fetch; fee figures come from search snippets and press).
- Reddit, X/Twitter and Hacker News developer threads. My search budget was exhausted before I could reach them, so that is worth a follow-up.
- Retention benchmarks beyond Playroom's ">30% D7" and Mojiworks' relative figures.

## Sources

- https://discord.com/blog/build-where-the-world-plays
- https://discord.com/blog/discover-more-ways-to-play-with-apps-now-anywhere-on-discord
- https://discord.com/blog/headed-to-gdc-2024-check-out-the-latest-news-for-discord-game-devs
- https://discord.com/blog/app-pitches-2024
- https://discord.com/blog/building-on-the-social-layer-of-games-whats-new-from-gdc-2026
- https://discord.com/press-releases/discord-deepens-its-ability-to-drive-growth-for-games
- https://discord.com/press-releases/social-sdk-ingame-communications
- https://discord.com/build-case-studies/playroom
- https://discord.com/build-case-studies/mojiworks
- https://discord.com/build-case-studies/frvr
- https://discord.com/developer-case-studies/farm-merge-valley
- https://discord.com/servers/farm-merge-valley-1158408201344135258
- https://discord.com/developers/developer-newsletter
- https://discord.com/developer-newsletter/january-2026
- https://discord.com/developer-newsletter/february-2026
- https://docs.discord.com/developers/activities/how-activities-work
- https://docs.discord.com/developers/activities/design-patterns
- https://docs.discord.com/developers/platform/activities
- https://docs.discord.com/developers/platform/app-monetization
- https://docs.discord.com/developers/monetization/implementing-iap-for-activities
- https://github.com/discord/embedded-app-sdk
- https://support-dev.discord.com/hc/en-us/articles/17299902720919-Premium-Apps-Payout
- https://support-dev.discord.com/hc/en-us/articles/23810643331735-Premium-Apps-Required-Support-for-Monetizing-Apps
- https://support-dev.discord.com/hc/en-us/articles/21204493235991-How-Can-Users-Discover-and-Play-My-Activity
- https://support.discord.com/hc/da/community/posts/22834240582423-Lower-Premium-App-Subscriptions-fees
- https://playroom.substack.com/p/discord-activity-playbook
- https://brittgibbons.substack.com/p/dev-log-series-building-a-game-for
- https://www.strayspark.studio/blog/discord-activities-embedded-app-sdk-indie-game-distribution-2026
- https://app.cinevva.com/guides/publish-game-discord-activities
- https://discord-media.com/en/news/development-2025-the-complete-year-in-review-api-migration-guide.html
- https://a16z.com/discord-activities-social-gaming/
- https://www.pocketgamer.biz/discord-activities-opens-up-to-all-developers-to-make-games-on-the-platform/
- https://www.pocketgamer.biz/discords-plans-for-acquisition-retention-and-monetisation/
- https://gamesbeat.com/discord-opens-activities-in-app-games-and-features-to-all-developers/
- https://gamesbeat.com/?p=314671
- https://gigazine.net/gsc_news/en/20240607-discord-monetization-terms/
- https://automaton-media.com/articles/newsjp/farm-merge-valley-20241112-317789/
- https://www.keesing.com/brands/farm-merge-valley/
- https://www.casestudies.com/company/discord/case-study/coolgames-unlocks-six-figure-first-month-revenue-with-discord
- https://techcrunch.com/2025/03/17/discord-launches-sdk-to-help-developers-enhance-social-experiences-in-their-games
- https://alternativeto.net/news/2024/7/discord-introduces-activities-feature-to-text-chats
- https://games.slashdot.org/story/24/03/12/2010235/discord-opens-up-to-games-and-apps-embedded-in-its-chat-app
- https://demandsage.com/discord-statistics/
- https://backlinko.com/discord-users
- https://curvedtrading.com/articles/en/investing/discord-ipo/
- https://bgr.com/tech/discord-is-bringing-ads-to-mobile-but-its-not-all-bad-news/

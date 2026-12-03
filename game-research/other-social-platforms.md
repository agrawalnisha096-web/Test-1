# Mini Games and Mini Apps on Messaging and Social Platforms (beyond the big ones)

Research date: 2026-12-03. Scope: Snapchat, Instagram/Threads, WhatsApp, X/Twitter, Twitch Extensions, Slack, Microsoft Teams, Netflix Games, Apple iMessage and App Clips, Android Instant Apps.

Confidence labels: **Verified** = stated on an official/first-party page I read or a primary source; **Reported** = trade press or secondary reporting; **Unverified** = single secondary source, undated, or estimate.

---

## Summary

- **Most "mini app" experiments on Western social platforms have been shut down.** Snap Games and Minis ended in early 2023, Microsoft's Teams "Games for Work" pilot ended in May 2024, and Google Play Instant (Instant Apps) was switched off in December 2025. Netflix pulled ~23 mobile games in mid-2025 and closed or sold all but one of its studios by August 2026.
- **What survives is narrow and platform-shaped:** Snapchat Lens Games (AR games built in Lens Studio, 175M+ monthly players, paid via creator payouts), Netflix's TV party games (phone as controller, first-party/licensed only), Twitch Extensions (Bits revenue share), Slack/Teams apps (B2B SaaS, not consumer games), iMessage apps (open, but discovery is weak) and App Clips (alive, up to 100 MB, rarely used for games).
- **Meta is emerging, not live:** Threads is prototyping in-DM games (Jan 2026, internal only), Instagram has a hidden emoji Pong game (2024), and Meta's separate "Pocket" app for AI-generated mini games launched in limited markets in mid-2026. WhatsApp has no game surface. X has no mini-app surface; xAI's game ambitions are a separate studio.
- **The one surface that combines reach, an open SDK and a payout is Snapchat Lens Games.** Everything else is either closed to third parties (Netflix, Instagram/Threads), monetizes poorly for developers (Twitch: 20% of Bits), or is a B2B channel (Slack/Teams).

---

## 1. Snapchat

### 1a. Snap Games and Snap Minis: SHUT DOWN (2022–2023)
- **What it was:** Snap Games launched in 2019 as HTML5 multiplayer games inside Chat (partners included Zynga and Spry Fox). Minis (2020) were "bite-sized" third-party HTML5 utilities inside chat. [Reported: Game Developer, TechCrunch]
- **When:** Snap's Aug 2022 restructuring stopped investment in Originals, Minis, Games and the Pixy drone; Games were removed around Feb 2023. Snapchat Support (Feb 2023): *"Games and Minis are no longer available. We'll be bringing more focus to other Snapchat products and features that will be beneficial to creators and content viewers."* [Verified: Snapchat Support on X; timing Reported via ScreenRant]
- **Scale before shutdown:** Over 200M people had played Snap Games by 2021. [Reported]
- **Lessons:** Reach alone was not enough. Snap could not monetize third-party HTML5 games well during a cost-cutting cycle, so the feature was cut. Developers who built only for Snap Games lost the channel overnight.

### 1b. Lens Games (AR games in the camera): LIVE and growing
- **What it is:** Games built as Lenses in Lens Studio. Played from the Camera Carousel, Games Explorer, Lens Explorer, Search, and, since Lens Fest 2025, a **Games Chat Drawer** inside Chat. No install. [Verified: Snap developer docs, Lens Fest 2025 newsroom]
- **Audience:** "Over 175 million people play Lens Games on Snapchat every month"; game sharing up 130% YoY (Sept 2025 vs Sept 2024). Docs cite 350M daily Lens users and 900M+ MAU for Snapchat. [Verified: Snap newsroom, Snap docs]
- **Developer access:** Free Lens Studio; game components (Character Controller, Camera Controller, Input System, Bitmoji Suite), Leaderboard with friend highlights, Turn Based (async via Snaps), live Multiplayer via Connected Framework, Persistent Storage. Snap Cloud (built on Supabase) for heavier assets. Live multiplayer matchmaking "planned for next year" (i.e. 2026). ~400,000 developers have built 4M+ Lenses. [Verified]
- **Monetization:**
  - *Top Performer Payouts* (formerly Lens Creator Rewards, since Aug 2023): paid when a Lens is a top performer; creators have earned >$1M through it. At launch, up to $7,200/month per Lens creator in US, India and Mexico. [Verified: Snap AR blog Nov 2025; TechCrunch 2023]
  - *Lens+ Payouts* (Oct 16, 2025): approved creators mark Lenses "Exclusive" and earn a share based on engagement from Lens+ and Snapchat Platinum subscribers. [Verified]
  - Snap says "Games are some of our most rewarded Lenses" and **Game Lenses are over 28% of rewards paid in the Top Performer program**. [Verified: Snap AR blog]
  - *Commerce Kit*: in-Lens payments, currently on Spectacles (Snap OS 2.0) for select creators; not on phone Snapchat. [Verified]
  - Eligibility: 18+, eligible countries only; payouts at Snap's discretion. [Verified]
- **Notable titles:** Snap promotes Bitmoji games (Lens Studio 5.10, June 2025) and Spectacles games (Star Wars: Holocron Histories, Synth Riders, Avatar: The Last Airbender). [Verified]
- **Marketing tactics:** Virality through Snaps/Stories/Spotlight sharing, friend leaderboards with notifications, turn-based "your move" Snaps, Lens Fest challenges with cash prizes (e.g. Bitmojiverse challenge, Reported in localized newsroom only).
- **Ads context:** Games advertisers reportedly drive ~60% of Snapchat advertising. [Unverified: Outlook Respawn citing Snap]

---

## 2. Instagram and Threads: EMERGING (first-party only, no developer access)
- **Instagram:** A hidden emoji "Pong" game in DMs (send an emoji, tap it, keep it bouncing). Covered March 7, 2024; Meta called it a hidden game to make the app more fun. No third-party games or SDK. [Reported: TechCrunch 2024]
- **Threads:** Meta is prototyping a swipe-to-shoot basketball game in Threads DMs (Jan 6, 2026). Meta confirmed it is internal and not public; no timeline. I found no evidence it launched by Dec 2026. [Reported: TechCrunch, Social Media Today]
- **Meta "Pocket":** A separate experimental app (launched June 29, 2026 per Appfigures) for creating and sharing AI-generated mini games ("gizmos") from text prompts, built from the acqui-hired Gizmo/Atma Sciences team. Limited availability (reports say Brazil, possibly US). Cross-promotion into Instagram/WhatsApp is speculation. [Reported: TechCrunch, gHacks]
- **Note:** Facebook/Messenger Instant Games are out of scope (covered as a "big" platform).
- **Verdict:** Watch. Meta is testing chat games for engagement, but nothing is open to developers.

## 3. WhatsApp: NONE
- No built-in game or mini-app surface for consumers. "WhatsApp games" are text games or browser links shared in chat; WhatsApp does not host them. Meta AI in WhatsApp can run text games (brain teasers, guessing). [Reported: Curioroom guide, Tom's Guide]
- Developer surfaces are business messaging (WhatsApp Business Platform, Flows), not games. I found no WABetaInfo report of a games feature in 2025–2026.
- **Verdict:** Not a game channel. Distribution only, via shared links to web games.

## 4. X / Twitter: NONE
- No in-app games or mini apps found. X merged into xAI (March 2025); SpaceX acquired xAI (Feb 2026). [Reported: Wikipedia Timeline of X]
- xAI announced a game studio (2025) and Musk said it would ship a "great AI-generated game" by end of 2026. That is a standalone product, not a platform for third-party developers. I found no evidence it shipped as of Dec 2026. [Reported: VGC, KitGuru]
- **Verdict:** Not a mini-game surface.

## 5. Twitch Extensions: LIVE (mature, low developer revenue)
- **What it is:** Web apps (HTML/JS in iframes) that run as video overlays, panels or components on a streamer's channel, used for polls, predictions, viewer mini-games, loot drops and game stats.
- **Audience:** Twitch viewers; extensions interacted with 4.9 billion times in 2017 (old figure). [Verified: Twitch Game Developer Playbook]
- **Developer access:** Open; Extensions console, review process. June 8, 2026 changelog: developers no longer need an Apple Developer account or the iOS allowlist form for an Extension to run in the iOS Twitch app (lowering friction for mobile). [Reported via TwitchySharp mirror of official changelog]
- **Monetization:** Bits in Extensions only. Revenue share is **80% to the streamer, 20% to the developer** ("for every Bit used in your Extension, you receive 20% of 1 U.S. cent"). "Over 64% of Twitch developers with Bits-in-Extensions enabled have earned revenue in 2024." Onboarding can take up to two business days. [Verified: dev.twitch.tv]
- **Notable examples:** Sound Alerts (streamers earned "thousands of dollars" in revenue share), Muxy Community Predictions at The Game Awards (engaged nearly 70% of registered viewers), Darwin Project spectator interactions, Pokémon Badge Collector, Dead Cells chat integration. Mostly 2018-era. [Verified: Twitch blog]
- **Shutdown signals:** Bungie will deprecate the Destiny 2 Twitch Extension on Dec 15, 2026. [Verified: Bungie help]
- **Marketing tactics:** Partner with streamers (they earn 80%, so they promote it); tie extensions to big live events; design for viewer participation during broadcasts.
- **Lessons:** Twitch dropped promised developer revenue options (subscriptions, ads) after betas (staff confirmation, 2020). Value for game studios is marketing (viewer engagement, watch time), not direct revenue.

## 6. Slack apps: LIVE (B2B, games are a niche)
- **What it is:** Bots, slash commands, Block Kit UI, Workflow steps, listed in the Slack Marketplace. Games exist as team-building apps (trivia, icebreakers, karma/kudos).
- **Developer access:** Open, but tightened in 2025. From May 29, 2025, commercially distributed **non-Marketplace** apps have `conversations.history` and `conversations.replies` cut to Tier 1 (~1 request/minute); applies to existing installs of unlisted distributed apps from March 3, 2026. Internal and Marketplace apps are unaffected. [Verified: Slack changelog]
- **Monetization:** Your own billing (Stripe/Paddle); Slack takes no cut. Per-team subscriptions.
- **Lesson:** Marketplace listing is now effectively required for any distributed app that reads messages.

## 7. Microsoft Teams apps: LIVE (B2B); first-party games SHUT DOWN
- **Games for Work (first-party):** Launched Nov 2022 (Solitaire, Minesweeper, Wordament, IceBreakers), enterprise-only pilot. Microsoft's blog update dated May 24, 2024 says it is "no longer available." No reason given. [Verified: Microsoft 365 blog]
- **Third-party apps:** Tabs, bots, message extensions and meeting apps. The **Live Share SDK** builds real-time multi-user experiences in meeting stage/side panel on Azure Fluid Relay (free, managed). [Verified: Microsoft Learn]
- **Monetization:** Link a transactable SaaS offer from Partner Center to the Teams app so subscriptions sell in the Teams Store; optional Microsoft-managed license assignment. [Verified: Microsoft Learn]
- **Lesson:** Microsoft itself did not sustain casual games in Teams. Team-building/engagement tools sold to managers work better than games for employees.

## 8. Netflix Games: LIVE but closed (first-party/licensed only), strategy pivoted
- **What it is:** Games included in a Netflix subscription. Since late 2025: **TV games** played with a phone as the controller (Netflix app on Android; Netflix Game Controller app on iPhone); mobile games via app stores; web/Tudum puzzles. [Verified: Netflix Tudum, Netflix Help]
- **Availability:** TV games are a beta for a subset of members in the US, Canada, UK, Spain, Mexico, France, Italy and Germany; phone is the only controller. A dedicated games tab in the TV UI was reported in May 2026. [Verified: Netflix Help; Reported: Outlook Respawn citing The Verge]
- **Notable titles (holiday 2025):** LEGO Party!, Boggle Party (up to 8 players), Party Crashers: Fool Your Friends (3–6), Pictionary: Game Night, Tetris Time Warp, Dead Man's Party: A Knives Out Game; mobile: Red Dead Redemption, WWE 2K25, Toca Boca Hair Salon 4, Netflix Puzzled (8 daily puzzles). [Verified: Netflix Tudum, Dec 8, 2025]
- **Focus areas:** kids, party, narrative, mainstream games. Netflix says FIFA and Unhinged were its two most successful cloud game debuts. [Reported: Game File/Variety via search results]
- **Shut-downs and pullbacks:**
  - Team Blue closed 2024; Boss Fight Entertainment (Squid Game: Unleashed) closed Oct 2025; Spry Fox sold back to founders Dec 2025; Night School (Oxenfree) and Moonloot closed Aug 2026. Only Next Games remains in-house. [Reported: Game Developer, Push Square, GamesBeat]
  - June/July 2025: **23 games (~20% of the catalogue) removed**, including Monument Valley 3, Hades (iOS), Carmen Sandiego, Katana Zero, Poinpy, Death's Door. [Verified: What's on Netflix, 9to5Mac]
  - Engagement: the widely quoted "<1% of subscribers play" is from 2022 (Apptopia: 1.7M daily players). No 2025–26 official figure found. [Reported]
- **Developer access:** No open SDK. Licensing deals and commissions only.
- **Lessons:** Licensing deals can end early; studios lost mobile distribution with little notice and players lost saves. Studios with PC/console versions (Monument Valley 3 launched on PC/consoles July 22, 2025) recovered; mobile-only Netflix exclusives did not.

## 9. Apple iMessage apps and App Clips: LIVE (open, weak discovery)
### iMessage apps
- **What it is:** Messages extensions (stickers, apps, turn-based games) installed via the App Store, opened from the "+" drawer in Messages. Still supported in iOS 26 (Settings > Apps > Messages > iMessage Apps). [Verified: App Store listing, how-to guides]
- **Notable title:** **GamePigeon** (solo developer Vitalii Zlotskii): 8-Ball, Mini Golf, Cup Pong, Chess, Word Hunt etc. Free with IAP. Revenue estimates of $5M–$20M+/yr are **Unverified** (secondary wiki, no primary data).
- **Monetization:** Standard App Store (paid, IAP, ads); Apple's standard commission.
- **Discovery problem:** The separate iMessage App Store faded soon after launch in 2016–17 (see developer posts below).
### App Clips
- **What it is:** Small, instant parts of an app launched from NFC/QR/App Clip codes, links, Maps, Safari, Messages. Max size **100 MB** for clips targeting iOS 17+ (digital invocations, reliable connection), **15 MB** for iOS 16+, 10 MB earlier. [Verified: App Store Connect Help]
- Games can use App Clips as playable demos, but I found **no 2025–2026 data** on game usage of App Clips.

## 10. Android Instant Apps / Google Play Instant: SHUT DOWN (Dec 2025)
- **What it was:** "Try Now" playable game demos and instant apps from Play without installing (launched 2016–2018).
- **Shutdown:** From December 2025, Instant Apps can no longer be published, Instant APIs in Play services stop working, and "Users will no longer be served Instant Apps by Play using any mechanism." Google recommends deep links into the full app instead. [Verified: developer.android.com]
- **Why:** Never caught on; 15 MB size cap was very limiting. [Reported: heise]
- **What it achieved (Google case studies, self-reported):** OneSoft Galaxy Attack +15% install rate and 36% more playtime from Try Now users; Panzerdog Tacticool 3x conversion for players who tried the instant game; InnoGames +16% store-listing interaction; Ultimate Guitar +8% installs. [Verified as Google-published; results Reported]
- **Lesson:** "Try before install" improved conversion, but strict size limits, extra engineering and weak entry points meant few developers adopted it. Playable ads and web games filled the gap.

---

## Developer posts and first-hand accounts

| # | Platform | Source | Quote | Numbers | Lesson |
|---|---|---|---|---|---|
| 1 | Slack | Paweł Urbanek, "How I've made $50,000 profit from a side project anonymous Slack bot" (updated Jun 2022), https://pawelurbanek.com/anonymous-slack-bot-income | "Abot is an *indie* project, so the math plays out differently." | ~$50K profit over 5+ yrs; 5,000+ Slack teams installed; ~100 paying teams; MRR ~$1.5K pre-Covid, peaked ~$5K, now ~$4K; ~$50/mo infra; ~5 hrs/mo upkeep | A Hacker News feature and the Slack App Directory listing drove growth; SEO, Product Hunt and an agency had almost no effect. Build features only when a customer commits to a yearly plan. |
| 2 | Slack / Teams | Karma bot, via Superframeworks (Jul 20, 2023), https://superframeworks.com/blog/karma-bot ; Indie Hackers https://www.indiehackers.com/post/how-karmabot-made-62k-in-1-month-929b789e67 | "Your business doesn't have to be complicated. It just has to solve a painful problem." | $33K MRR, ~$100 ARPU, ~350 paying customers, 2-person bootstrapped team, 8 years; earlier $156 (Jan 2018) to $13,361 (Jan 2019) monthly revenue [Reported] | Most traffic came from the Slack and Teams marketplaces. Sell engagement/retention to managers, not "games" to employees. Took years, not months. |
| 3 | Twitch | Twitch developer forum, "When are we going to get more developer revenue options?" (Nov 2020), https://discuss.dev.twitch.com/t/when-are-we-going-to-get-more-developer-revenue-options/28988 | WLG3R: "TwitchCon 2018 was promised more revenue options for developers in extensions but we still only have bits." Dist: "only a tiny fraction of extensions with in-extension transactions generate significant profit." | Dev share 20% of Bits; no earnings figures given | Twitch staff confirmed planned revenue features were dropped after experiments. Don't build an extension business on platform promises. |
| 4 | iMessage | Genady Okrain, via The Loop, "My first 3 months on the iMessage App Store" (Jan 27, 2017), https://www.loopinsight.com/2017/01/27/my-first-3-months-on-the-imessage-app-store/ | "As you can see the iMessage App Store was very promising at the beginning but nowadays it is somehow abandoned." | Downloads shown as charts in the original; strong launch spike then decline (no numbers in summary) | An iMessage extension bundled with a full iOS app beat a standalone iMessage app. Discovery inside Messages is the bottleneck. |
| 5 | Netflix | Developers on Netflix delistings, What's on Netflix (Jun 26, 2025), https://www.whats-on-netflix.com/news/netflix-games/out-of-our-control-developers-and-gamers-react-to-more-games-being-pulled-from-netflix/ | Conor Clarke (ustwo, Monument Valley): mobile access ending is "out of our control." Devolver: looking at bringing Poinpy, Katana Zero, Death's Door "to mobile stores as premium titles." | 23 games removed (~20% of catalogue); MV3 last day Jul 14, PC/console launch Jul 22, 2025 | Keep rights to other platforms. Netflix deals pay upfront but can end early, and saves don't transfer. |
| 6 | Android Instant | OneSoft Galaxy Attack case study, https://developer.android.com/stories/instant-apps/galaxy-attack | (Google-published) Try Now users "spent 36% more time playing" | +15% install rate | Playable demos lift conversion, but the platform was killed in Dec 2025. Treat platform-owned demo surfaces as temporary. |

Gaps in developer posts: I could not find a first-hand 2025–2026 post from a Snapchat Lens game developer with earnings figures (only Snap's aggregates), a Twitch extension developer with revenue numbers, or any App Clip game postmortem.

---

## Gaps and opportunities

1. **Snapchat Lens Games are the under-served open surface.** 175M monthly players, no install, an in-Chat games drawer, turn-based and multiplayer tooling, and Game Lenses already take >28% of Top Performer payouts. Few established game studios build here, and most creators are AR artists. Gap: there is no in-Lens purchase on phone yet (Commerce Kit is Spectacles-only), so revenue is payout-based. Opportunity: studios that use Lens games for UA/brand (link to the full game) plus payouts.
2. **"Try before install" is now an empty slot.** Google Play Instant is dead (Dec 2025), Snap Minis are gone, and App Clips (100 MB) are barely used for games. Web/HTML5 playable demos shared by deep link in iMessage, WhatsApp and Instagram DMs, plus App Clips on iOS, can fill the gap the platforms left.
3. **TV party games with phone controllers are being validated by Netflix but only for Netflix's own catalogue.** Netflix has shown the "couch party" format (Jackbox-style) works, but it is closed to open submissions. Opportunity: licensing pitches to Netflix (kids, party, narrative, mainstream hooks), or building the same format for other TV/web surfaces.
4. **Workplace games are a B2B "engagement" product, not a game.** Microsoft dropped Games for Work, but Karma bot-style team-building apps reach $33K MRR through the Slack/Teams marketplaces. Opportunity: trivia/icebreaker apps sold per seat to HR/managers, Marketplace-listed (required since Slack's 2025 rate-limit change), with Teams Live Share for real-time meeting games.
5. **Meta chat games are coming but closed.** Threads DM games (prototype), Instagram hidden games and the Pocket AI mini-game app show Meta is testing. No third-party access yet. Watch for an SDK; don't build for it now.
6. **Twitch Extensions: marketing tool, not revenue.** 20% of Bits rarely covers costs. Best use: studios adding viewer-interaction extensions to their own games to grow streams.

---

## Status table

| Platform | Status (Dec 2026) | Open to devs? | Monetization for devs | Verdict |
|---|---|---|---|---|
| Snap Games / Minis | Shut down (2022–Feb 2023) | No (closed) | n/a | Lesson: platform cut it when it couldn't monetize |
| Snapchat Lens Games | Live, growing (175M MAU players) | Yes (Lens Studio, free) | Top Performer + Lens+ Payouts; Commerce Kit on Spectacles only | **Best open opportunity in this set** |
| Instagram DMs | Hidden first-party game only (2024) | No | None | Watch |
| Threads DMs | Internal prototype (Jan 2026) | No | None | Watch |
| Meta Pocket (AI mini games) | Emerging, limited markets (Jun 2026) | Users create via prompts; no dev SDK | None known | Watch |
| WhatsApp | No game surface | No (business APIs only) | None | Distribution via links only |
| X / Twitter | No mini-app surface | No | None | Skip |
| Twitch Extensions | Live, mature | Yes | 20% of Bits (streamer gets 80%) | Marketing / engagement tool |
| Slack apps | Live; stricter for non-Marketplace apps (2025–26) | Yes | Own billing, no Slack cut | B2B team-building niche |
| Microsoft Teams apps | Live; first-party Games for Work retired May 2024 | Yes (incl. Live Share SDK) | Transactable SaaS via Partner Center | B2B team-building niche |
| Netflix Games | Live; TV party-game pivot; 23 mobile titles pulled 2025; studios closed 2024–26 | No (licensing/commission only) | Licensing fees | Pitch-only; keep other-platform rights |
| iMessage apps | Live (iOS 26) | Yes | App Store (IAP/paid/ads) | Viable for turn-based social games; discovery weak |
| App Clips | Live (100 MB for iOS 17+) | Yes | Drives full-app install | Under-used demo channel |
| Google Play Instant | Shut down (Dec 2025) | No | n/a | Lesson: size caps + low adoption |

---

## Data I could not find
- Any official 2025–2026 Netflix games engagement percentage (latest is the 2022 "<1%" figure).
- Snap Lens game revenue per creator, or a named creator's earnings.
- Twitch Extensions active-developer counts or total Bits paid to developers.
- GamePigeon's real revenue (only unverified estimates).
- Whether Threads DM games or xAI's game shipped by Dec 2026 (no evidence found).
- App Clip usage for games, and iMessage app store traffic data.

---

## Sources
- https://x.com/snapchatsupport/status/1623083258463285248
- https://screenrant.com/snapchat-games-disappeared/
- https://www.pocket-lint.com/what-are-snap-games/
- https://www.gamedeveloper.com/game-platforms/snapchat-s-new-snap-games-platform-includes-games-from-zynga-spry-fox
- https://techcrunch.com/2020/06/11/snapchat-debuts-minis-bite-sized-third-party-apps-that-live-inside-chat
- https://developers.snap.com/lens-studio/features/games/games-overview
- https://newsroom.snap.com/lens-fest-2025
- https://newsroom.snap.com/lens-studio-5.10
- https://techcrunch.com/2025/06/03/snapchat-adds-new-tools-for-building-bitmoji-games/
- https://ar.snap.com/blog/monetizing-with-snap
- https://ar.snap.com/blog/guide-ar-games-on-snapchat
- https://ar.snap.com/lens-creator-rewards
- https://developers.snap.com/lens-studio/monetization/lens-creator-rewards/lens-plus-payouts?lang=en-US
- https://techcrunch.com/2023/08/01/snapchat-is-launching-a-new-rewards-program-for-ar-lens-creators
- https://respawn.outlookindia.com/gaming/gaming-news/games-now-drive-around-60-of-advertising-on-snapchat
- https://techcrunch.com/2024/03/07/bored-go-play-this-hidden-game-in-your-instagram-dms/
- https://techcrunch.com/2026/01/06/threads-is-developing-in-message-games
- https://www.socialmediatoday.com/news/threads-experiments-with-games-in-dms/809032/
- https://www.contentgrip.com/threads-in-message-games/
- https://techcrunch.com/2026/07/02/meta-quietly-launches-vibe-coded-gaming-app-pocket/
- https://www.ghacks.net/2026/07/05/meta-tests-pocket-an-experimental-app-for-ai-generated-mini-games-called-gizmos/
- https://curioroom.net/blog/games-to-play-on-whatsapp
- https://tomsguide.com/ai/7-hacks-to-get-more-out-of-whatsapp-using-meta-ai
- https://en.wikipedia.org/wiki/Timeline_of_X
- https://www.videogameschronicle.com/news/elon-musk-says-his-xai-company-will-release-a-great-ai-generated-game-by-the-end-of-2026/
- https://www.kitguru.net/gaming/joao-silva/elon-musk-claims-xai-will-make-an-ai-generated-game-before-the-end-of-2026/
- https://dev.twitch.tv/docs/extensions/bits/
- https://dev.twitch.tv/extensions/bits/
- https://dev.twitch.tv/docs/extensions/monetization-strategies/
- https://dev.twitch.tv/marketing-assets/images/gdc-playbook/Twitch%20Game%20Developer%20Playbook.pdf
- https://github.com/Yoyoyopo5/TwitchySharp/issues/106
- https://help.bungie.net/hc/en-us/articles/55360380960276-Notice-Destiny-2-Twitch-Extension-and-Private-Messages-on-Bungie-net-and-Companion-App-to-be-Deprecated-on-December-15-2026
- https://blog.twitch.tv/en/2018/08/27/sound-alerts-a-bits-in-extensions-success-story-f464eb1c59d5
- https://blog.twitch.tv/en/2018/07/18/how-muxy-created-one-of-the-most-engaged-extensions-in-just-two-weeks-3060da5cbb3d/
- https://blog.twitch.tv/en/2018/07/24/scavengers-spectator-interactions-extension-makes-all-viewers-players-4a1b2ceb10f8
- https://discuss.dev.twitch.com/t/when-are-we-going-to-get-more-developer-revenue-options/28988
- https://docs.slack.dev/changelog/2025/05/29/rate-limit-changes-for-non-marketplace-apps
- https://api.slack.com/changelog/2025-05-terms-rate-limit-update-and-faq
- https://api.slack.com/changelog/slack-connect-api-2025
- https://pawelurbanek.com/anonymous-slack-bot-income
- https://superframeworks.com/blog/karma-bot
- https://www.indiehackers.com/post/how-karmabot-made-62k-in-1-month-929b789e67
- https://microsoft.com/en-us/microsoft-365/blog/2022/11/16/build-connections-with-games-for-work-a-new-microsoft-teams-app
- https://learn.microsoft.com/microsoftteams/platform/apps-in-teams-meetings/teams-live-share-overview
- https://learn.microsoft.com/microsoftteams/platform/concepts/deploy-and-publish/appsource/prepare/include-saas-offer
- https://learn.microsoft.com/microsoftteams/platform/concepts/deploy-and-publish/appsource/prepare/monetize-overview
- https://www.netflix.com/tudum/articles/new-netflix-games-play-on-tv-2025
- https://www.netflix.com/tudum/articles/how-to-play-netflix-games-on-tv
- https://help.netflix.com/en/node/132197
- https://techcrunch.com/2025/10/09/netflix-is-letting-users-play-games-on-their-tv-screens
- https://respawn.outlookindia.com/gaming/gaming-news/netflix-makes-gaming-feel-native-with-its-new-tv-experience
- https://www.whats-on-netflix.com/news/netflix-games/out-of-our-control-developers-and-gamers-react-to-more-games-being-pulled-from-netflix/
- https://9to5mac.com/2025/06/24/netflix-is-pulling-the-plug-on-21-indie-games/
- https://www.gamedeveloper.com/business/netflix-closing-oxenfree-developer-night-school-studio-and-moonloot-games
- https://www.pushsquare.com/news/2026/08/netflix-shuts-down-oxenfree-dev-night-school-studio-as-it-downscales-in-house-game-teams
- https://mobilesyrup.com/2026/08/14/netflix-changing-gaming-strategy-studio-closures/
- https://www.gamedeveloper.com/business/netflix-shutters-squid-game-unleashed-developer-boss-fight-entertainment
- https://www.tomsguide.com/news/netflixs-games-are-being-played-by-less-than-1-of-subscribers
- https://apps.apple.com/us/app/id1124197642
- https://www.loopinsight.com/2017/01/27/my-first-3-months-on-the-imessage-app-store/
- https://ai-research-wiki.pages.dev/entities/gamepigeon
- https://developer.apple.com/help/app-store-connect/reference/maximum-build-file-sizes/
- https://developer.apple.com/videos/play/wwdc2023/10178/
- https://developer.android.com/topic/instant-apps
- https://heise.de/-10447201
- https://developer.android.com/stories/instant-apps/galaxy-attack
- https://developer.android.com/stories/games/panzerdog
- https://developer.android.com/stories/instant-apps/ultimate-guitar
- https://www.thinkwithgoogle.com/intl/en-cee/marketing-strategies/app-and-mobile/innogames-attracts-new-players-and-boosts-conversions-google-play-instant

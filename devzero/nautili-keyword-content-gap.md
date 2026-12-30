# Nautili: keyword and content gap analysis

*December 2026. Covers Google US.*

**Data used:**
- **Competitor keyword rankings:** 17 competitor domains, 41,000 ranking rows (DataForSEO Labs).
- **Competitor top pages:** the 100 highest-traffic pages for 12 domains.
- **Keyword ideas:** 32 Nautili product themes.
- **Live Google results:** 175 gap keywords, checked between 15 and 24 December.
- **Site structure:** sitemaps of 12 sites, about 75,000 URLs.
- **Nautili's own data:** its Search Console export.

**Definitions:**
- **Volume** is monthly US searches.
- **KD** is keyword difficulty on a 0–100 scale.
- **Gap** means at least one gateway competitor ranks in the top 20 and Nautili does not.
- **Open** means no gateway competitor ranks in the top 20.

**Supporting data:** `data/nautili-gap/`. The full keyword list (8,267 rows) is in `keyword-gap.csv`.

---

## Summary

1. **Nautili has almost no search presence.** It ranks for 55 keywords, every one of them a model-catalog page, at positions 31 to 95. Estimated traffic is 31 visits a month. Search Console shows 17 clicks in 5 weeks.
2. **Its best-ranking pages are disappearing.** 6 of the 26 URLs that rank now return 404, after models were removed from the catalog. The 404s include `/models/google/gemini-2.5-pro`, which ranked for "gemini 2.5 pro" (8,100 searches), "gemini 2.5" (6,600) and "google gemini 2.5 pro" (3,600). Retired models need a 301 redirect or an archived page.
3. **The gap is about whole types of page, not single keywords.** Seven page types that competitors use to win traffic don't exist on nautili.ai at all: solution pages, customer stories, per-model cost pages, model-vs-model pages, calculators, data reports and rankings, and changelog/status pages. Four more have 4 pages or fewer: features, integrations, alternatives and glossary.
4. **The biggest open opportunity is AI coding tools.** Pricing and usage searches for Claude Code, Codex, Cursor and Copilot add up to 110,650 searches a month after merging close variants. 994 of these 1,099 keywords have no gateway competitor in the top 20. On top of that, coding-tool comparisons such as "cursor vs claude code" add 37,210 searches at a median KD of 9. Google shows pricing guides from small sites, not vendors, so these are winnable. They also fit Nautili's positioning exactly.
5. **The catalog is Nautili's biggest asset, and it's underused.** Model API pricing (84,530 searches) and model-vs-model comparisons (221,170 searches, median KD 10) belong on pages Nautili already has the data for.
   - OpenRouter has 3,764 comparison pages and Helicone 3,459.
   - Helicone's per-model cost pages earn 41% of its top-page traffic.
6. **Portkey's content is gone.** After the Palo Alto acquisition its sitemap lists 6 URLs. Its alternatives pages, error library (563 pages), integration pages and blog are dropping out of results. Portkey still ranks for 1,273 keywords for now.
   - Portkey ranks third for "openrouter alternatives" (1,000 searches, KD 0), and that position will open up.
   - Alternatives and vs searches total 9,970 at a median KD of 0.
7. **Head category terms are expensive.** "ai gateway" (3,600, KD 56) and "llm gateway" (1,900, KD 40) are held by Vercel, Cloudflare, Microsoft, IBM, Kong, TrueFoundry and Gartner. Nautili still needs pillar pages for them, but the traffic will come first from the long tail: coding tools, the catalog and alternatives pages.
8. **Competitor traffic comes from page templates, not blog posts.**
   - **LiteLLM:** docs and provider pages earn 32% of its top-page traffic. Its homepage earns 65%.
   - **OpenRouter:** docs and integration pages earn 75%.
   - **Requesty:** catalog and ranking pages earn 44%.
   - **TrueFoundry:** its glossary earns 25%.
   - **Bifrost:** provider status pages and API-key guides are among its top pages.

---

## 1. Search footprint (US, keywords with 10+ searches a month)

| Site | Ranking keywords | Est. monthly traffic (of keywords pulled) | What drives it |
|---|---:|---:|---|
| OpenRouter | 7,125 | 163,600 | Docs quickstart, app pages (Janitor AI), model pages |
| TrueFoundry | 5,226 | 8,900* | Blog (competitor reviews, API pricing), glossary |
| Bifrost (Maxim) | 1,945 | 1,800 | Provider status pages, API-key guides, coding-agent articles |
| nexos.ai | 1,524 | 1,800 | Model-vs-model blog posts |
| LiteLLM | 1,504 | 19,200 | Homepage (brand), proxy and provider docs |
| Requesty | 1,470 | 3,200 | Model catalog, ranking pages ("cheapest", "intelligence") |
| LLMGateway.io | 1,304 | 1,700 | Model and provider catalog, "vs LiteLLM" post |
| Portkey | 1,273 | 3,700 | Homepage, AI gateway feature page; content now removed |
| CloudZero (AI keywords only) | 1,188 | 4,200 | Blog posts on API and model pricing |
| Langfuse | 893 | 10,500 | Brand, evaluation docs |
| Vercel (AI gateway URLs only) | 802 | 4,100 | AI Gateway product page and docs |
| Helicone | 640 | 550 | Per-model cost pages |
| Cloudflare (AI gateway URLs only) | 206 | 1,000 | AI Gateway product page and docs |
| Kong (AI gateway URLs only) | 138 | 290 | AI Gateway, "what is an MCP gateway" |
| **Nautili** | **55** | **31** | **Model pages only** |
| Revenium / Not Diamond / Vantage (AI) | 21 / 26 / 70 | 16 / 339 / 71 | Too small to compete in search |

\*TrueFoundry was capped at 3,000 of its 5,226 keywords. OpenRouter was capped at 3,000 of 7,125.

---

## 2. Where Nautili stands today

- **55 ranking keywords, all from model pages.**
  - **Positions:** the best is 31.
  - **Biggest keywords:** "gemini 2.5 pro" (8,100), "gemini 2.5" (6,600), "google gemini 2.5 pro" (3,600) and "muse glimmer" (4,400).
  - **Indexed URLs with tracking parameters:** many of the ranking URLs carry a `?from=` parameter (for example `?from=google-ai-studio`), so Google indexed those variants rather than the clean URL.
- **Retired models now return 404,** and Nautili's three biggest keywords sit on one of those URLs. Six of the 26 ranking URLs are affected:
  - `/models/google/gemini-2.5-pro`
  - `/models/google/gemini-2.5-flash`
  - `/models/anthracite-org/magnum-v4-72b`
  - `/models/nousresearch/hermes-4-405b`
  - `/models/qwen/qwen-2.5-7b-instruct`
  - `/models/unbiased/pareto`
- **Only one non-catalog page ranks:** `/blog/open-source-llm-gateways`, at position 61 for "open source llm gateway" (90) and 95 for "open source ai gateway" (480).
- **What has improved:** the 39 duplicate DevZero posts are gone from the sitemap. `/models` now renders on the server (2,200 words). Provider pages carry price ranges, for example `/providers/anthropic` at 486 words.

---

## 3. Site architecture compared

Sitemap URLs by page type. Translated copies are excluded.

| Page type | Nautili | OpenRouter | LiteLLM | Helicone | TrueFoundry | Bifrost | Requesty | LLMGateway | nexos | Langfuse |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Feature / product pages | 4 | 17 | 3 | 0 | 6 | 11 | 8 | **60** | 31 | 30 |
| Solution / use-case pages | **0** | 2 | 1 | 0 | 26 | 16 | 9 | 29 | 12 | 1 |
| Customer stories | **0** | 6 | 1 | 1 | 23 | 0 | 8 | 0 | 8 | 15 |
| Integration / coding-agent pages | 2 | 248 | 263 | 64 | 0 | 0 | 37 | 7 | 0 | 158 |
| Alternatives / vs pages | 4 | 17 | 3 | 22 | **168** | 94 | 53 | 35 | 38 | 25 |
| Model & provider catalog | 473 | 1,184 | 0 | 161 | 0 | 52 | 296 | 516 | 106 | 1 |
| **Per-model cost pages** | **0** | 1 | 0 | **1,125** | 0 | **2,027** | 4 | 0 | 0 | 0 |
| **Model-vs-model pages** | **0** | **3,764** | 4 | **3,459** | 0 | 0 | 300 | 95 | **1,431** | 0 |
| **Calculators / tools** | **0** | 18 | 0 | 0 | 2 | 2 | 1 | 3 | 0 | 0 |
| **Data reports / rankings** | **0** | 14 | 0 | 0 | 6 | 1 | **538** | 0 | 0 | 0 |
| **Glossary / "what is"** | 1 | 4 | 0 | 1 | **264** | 65 | 7 | 20 | 9 | 163 |
| Guides / tutorials | 13 | 66 | 0 | 0 | 0 | 27 | 3 | 26 | 0 | 54 |
| Blog | 9 | 136 | 414 | 96 | 768 | 1,249 | 159 | 121 | 105 | 169 |
| Docs / API reference | 51 | 490 | 1,330 | 147 | 0 | 0 | 159 | 0 | 0 | 134 |
| **Changelog / status** | **0** | 0 | 0 | 62 | 0 | 0 | 0 | 206 | 0 | 200 |
| **Total** | **567** | 22,299 | 2,036 | 5,155 | 1,384 | 3,899 | 1,595 | 1,145 | 1,769 | 1,071 |

Nautili has none at all of these page types:
- solution pages
- customer stories
- per-model cost pages
- model-vs-model pages
- calculators
- data reports and rankings
- changelog and status pages

It has a token presence (4 or fewer pages) in these:
- feature pages
- integration pages
- alternatives pages
- the glossary

The full matrix is in `architecture-matrix.csv`.

### What earns competitor traffic

Share of traffic by page type, across each competitor's 100 highest-traffic pages (`competitor-top-pages.csv`):

| Site | Main traffic earners |
|---|---|
| LiteLLM | Homepage 65%. Docs 22%: `/docs/simple_proxy`, release notes. Provider pages 10%: `/docs/providers/gemini` and others. |
| OpenRouter | Docs 43%: `/docs/quickstart`. Integrations and apps 32%: `/apps/janitor-ai`, the Claude Code integration page. Model pages and `/rankings` 16%. |
| Requesty | Catalog 44%: `/models`, `/models/rankings/cheapest`, `/models/rankings/intelligence`. Homepage 42%. |
| Helicone | Per-model cost pages 41%: `/llm-cost/provider/anthropic/model/...`. Homepage 30%. |
| TrueFoundry | Blog 57%: "OpenRouter reviews", "Claude API pricing", "MCP". Glossary 25%: "what is conversational AI", "MCP connectors". |
| Bifrost | Provider status pages and benchmarks 21%: `/provider-status/openai`. Articles 19%: Pi coding agent, `claude --dangerously-skip-permissions`. API-key guides 19%: "how to get an Anthropic API key". |
| nexos.ai | Model-vs-model posts 43%: "ChatGPT free vs paid", "Gemini vs Gemini Advanced", "Claude vs ChatGPT". |
| Portkey (before removal) | Homepage 63%, AI gateway feature page, "Claude Code limits" post, error library |

---

## 4. Keyword gap by topic

Keyword groups related to Nautili's product (Gap = at least one gateway competitor in the top 20, Nautili not):

*Volumes in this table add up every keyword, including close variants that share one search figure, so they run 2–40% higher than the deduplicated page figures in §9.*

| Topic | Fit | Keywords | Volume | Gap keywords | Gap volume | Median KD (gap) | Who leads | Page types that win |
|---|---|---:|---:|---:|---:|---:|---|---|
| MCP & agent gateway | Core | 566 | 385k | 255 | 174.7k | 20 | TrueFoundry, Langfuse, LiteLLM | Blog, docs, glossary |
| Competitor pricing & limits | Core | 113 | 35.7k | 72 | 27.6k | 18 | OpenRouter, LiteLLM, TrueFoundry | Blog, catalog |
| AI cost & token economics | Core | 452 | 68.4k | 109 | 25.0k | 25 | CloudZero, Bifrost, Helicone | Blog, catalog, cost pages, calculators |
| Coding tools: pricing, usage, plans | Core | 1,114 | 144.5k | 105 | 23.3k | 29 | CloudZero, LLMGateway, Vantage | Blog (pricing guides) |
| AI/LLM gateway & routing | Core | 313 | 28.1k | 53 | 20.3k | 26 | Vercel, LLMGateway, Cloudflare, LiteLLM | Blog, feature pages |
| Governance, guardrails, security | Core | 249 | 67.7k | 34 | 11.2k | 14 | TrueFoundry, Cloudflare | Docs, blog, glossary |
| Competitor alternatives & vs | Core | 82 | 12.5k | 51 | 8.9k | 0 | Langfuse, Portkey, TrueFoundry | Alternatives pages |
| Model pricing | Adjacent | 965 | 629k | 797 | 529.8k | 34 | CloudZero, OpenRouter, TrueFoundry | Catalog, blog, cost pages |
| Model API & providers | Adjacent | 723 | 538k | 456 | 368.7k | 34 | OpenRouter, LiteLLM, Requesty | Catalog, integration pages |
| API keys, limits, errors, status | Adjacent | 499 | 406k | 222 | 163.5k | 20 | Bifrost, OpenRouter | Catalog (status pages), guides |
| Model vs model | Adjacent | 485 | 283k | 296 | 117.8k | 7 | OpenRouter, CloudZero, nexos | Comparison pages |
| Coding tools: setup & how-to | Adjacent | 462 | 187k | 206 | 113.8k | 18 | OpenRouter, LiteLLM, TrueFoundry | Blog, integration pages |
| Evaluations | Adjacent | 381 | 113k | 93 | 77.9k | 30 | OpenRouter, Langfuse | Blog, catalog |
| Self-hosting & private AI | Adjacent | 282 | 62.7k | 14 | 22.4k | 12 | TrueFoundry, Bifrost | Blog, docs |
| Coding tools: comparisons | Adjacent | 82 | 61.6k | 36 | 13.8k | 14 | OpenRouter, TrueFoundry | Comparison pages |
| Observability | Adjacent | 214 | 41.3k | 87 | 11.3k | 3 | Langfuse | Docs, glossary |
| Caching | Adjacent | 192 | 21.6k | 18 | 5.6k | 26 | LiteLLM, TrueFoundry | Docs, blog |

Topics with little search demand:
- **The main product terms:** "llm cost tracking", "ai spend management" (90 searches), "llm budget" and "chargeback ai" each have fewer than 100 searches. Nautili's positioning words aren't what buyers type, so the pages should target the searches that sit next to them: coding-tool usage and cost, token cost, and "self hosted llm".
- **Self-hosted gateways:** "self hosted ai gateway" and "self hosted llm gateway" have 20 searches each. The searches are broader: "self hosted ai" (4,400), "private llm" (3,600) and "on-premise llm" (2,900, KD 3).

Excluded as off-topic for Nautili:
- roleplay searches ("janitor ai proxy" drives OpenRouter's second-biggest page)
- general ML and Kubernetes terms
- bare model names, which only the catalog can serve

---

## 5. Missing page sets, ranked

Each set is a template plus a list of URLs. The figures cover every keyword mapped to the set, with close variants counted once (`page-sets.csv`). The pages within each set are broken down in §9. **Fit** is what Google showed in December.

### Priority 1: build first

#### A. AI coding tool pricing, usage and team plans: `/ai-coding/{tool}`, `/ai-coding/{tool}/pricing`
- **Demand:** 1,099 keywords, 110,650 searches a month (53,180 at KD 20 or below) across 14 pages. 994 keywords have no gateway competitor in the top 20.
  - **Biggest pages:** Claude Code pricing 33,800, Codex pricing 18,700, Copilot pricing 17,400 (KD 68), Claude Code usage limits 13,900, Cursor usage limits 7,800, Cursor pricing 4,700.
- **Top keywords:** claude code subscription 22,200 (KD 15), codex pricing 8,100 (KD 12), claude code cost 5,400 (KD 22), cursor usage 4,400 (KD 12), claude code usage 4,400 (KD 27), how much does claude code cost 1,900 (KD 7), claude code team 1,600 (KD 10), claude code usage limits 1,000, cursor cost 1,000, claude code token cost 720 (KD 10).
- **What Google shows:**
  - The official Anthropic, OpenAI and Cursor pages hold positions 1 and 2.
  - Positions 3 to 10 are pricing guides from small sites (mem0, MindStudio, ssdnodes, superblocks, codingscape), Reddit, YouTube, and usage trackers (ccusage, sessionwatcher).
  - Among the competitors, only Vantage and CloudZero rank, with a few blog posts.
- **Fit:** exact. This is Nautili's main buyer and its main feature: per-developer cost and seat versus API spend.
- **Nautili today:** 3 blog posts (`claude-code-cost`, `cursor-cost-per-developer`, `claude-code-proxy`) and `/integrations/claude-code`.
- **Build:**
  - one hub, `/ai-coding`
  - one page per tool for Claude Code, Codex, Cursor, Copilot, Gemini CLI and OpenCode, each covering plans, limits, API versus subscription cost, cost per developer, team and enterprise plans, and how to track and cap usage through Nautili
  - a "usage limits explained" page per tool
  - an AI coding cost calculator

  Refresh each page monthly with the price changes.

#### B. Coding tool vs coding tool: `/ai-coding/{a}-vs-{b}`
- **Demand:** 82 keywords, 37,210 searches across 8 pages, median KD 9. 46 keywords have no gateway competitor in the top 20.
- **Top keywords:** cursor vs claude code 8,100 (KD 2), claude code vs codex 6,600 (KD 32), claude code vs cursor 5,400 (KD 6), codex vs claude 2,900, github copilot vs claude code 1,600 (KD 0), gemini cli vs claude code 1,300 (KD 2), claude code alternatives 1,300 (KD 2).
- **What Google shows:** comparison posts (builder.io, ksred, hackernoon, composio), Reddit and YouTube. No vendor holds these.
- **Fit:** high. Nautili can compare on cost per developer and on model choice, which the existing posts don't cover in depth.
- **Build:** 8 to 10 pairs. Start with Cursor vs Claude Code, Claude Code vs Codex, Copilot vs Claude Code, Gemini CLI vs Claude Code, Codex vs Cursor, and Claude Code alternatives.

#### C. Model API pricing and token cost: per-model pricing on the existing catalog, plus `/pricing/{provider}` hubs
- **Demand:** 427 keywords, 84,530 searches (38,400 at KD 20 or below).
  - **Biggest pages:** `/pricing/anthropic` 29,700 (KD 13), `/pricing/openai` 23,600 (KD 38), `/pricing/llm-api-pricing` 6,500, `/pricing/deepseek` 5,100, `/pricing/google` 3,500, `/pricing/xai` 2,700. Pricing for individual models (300–1,100 each) belongs on the existing model pages.
- **Top keywords:** claude api pricing 8,100 (KD 1), claude api price 8,100 (KD 23), claude token cost 3,600 (KD 5), claude ai cost 3,600, deepseek api price 3,600 (KD 15), anthropic api pricing 2,900 (KD 8), claude cost per token 1,000, ai token cost 1,300, openai api pricing 12,100 (KD 38).
- **What Google shows:** pricing guides (aipricing.guru, pricepertoken, benchlm, mem0) and Reddit, with TrueFoundry's "Claude API pricing" post at #2. The official pricing page is usually in the top 3. CloudZero's blog takes 59 top-10 positions in this set.
- **Fit:** high. Nautili already holds list prices for 380 models and 93 providers.
- **Nautili today:** model pages carry prices, but there is no page per provider and nothing aimed at "pricing" searches.
- **Build:**
  - **Provider hubs:** `/pricing/anthropic`, `/pricing/openai`, `/pricing/google`, `/pricing/deepseek`, `/pricing/xai`, `/pricing/mistral`, each with a full price table, batch and cache discounts, prices across the providers that serve each model, and the price-change history.
  - **"Pricing" sections** on the top 50 model pages.

  Helicone's 1,125 cost pages and Bifrost's 2,027 calculator pages show the template works.

#### D. Competitor alternatives and vs pages: `/alternatives/{x}`, `/compare/{x}`
- **Demand:** 87 keywords, 9,970 searches, median KD 0.
  - **Biggest pages:** OpenAI API alternatives 2,400, OpenRouter alternatives 1,900, LiteLLM alternatives 630, LiteLLM vs OpenRouter 320. The Langfuse/LangSmith pages (2,100) fit less well.
- **Top keywords:** openai api alternatives 2,400 (KD 0), openrouter alternatives 1,000 (KD 0), litellm alternatives 480 (KD 0), litellm vs openrouter 320 (KD 4), openrouter competitors 260 (KD 2), bifrost vs litellm 170 (KD 0).
- **What Google shows:** listicles in 7 to 9 of the top 10 (DigitalOcean, Braintrust, Merge, haimaker, mixroute), plus Reddit. Portkey ranks #3 for "openrouter alternatives", and its site is gone.
- **Nautili today:** `/compare/openrouter`, `/compare/portkey`, `/compare`.
- **Build:**
  - **Alternatives pages:** OpenRouter, LiteLLM, Portkey (after Palo Alto), Helicone, Requesty, Bifrost.
  - **Compare pages:** LiteLLM, Helicone, Requesty, TrueFoundry, Bifrost, Cloudflare, Vercel, Kong.
  - **Pages beyond gateways:** "OpenAI API alternatives" and "LiteLLM vs OpenRouter".

  Each page should carry a dated "last checked" note.

#### E. Calculators and price-comparison tools: `/tools/*`
- **Demand:** 33 keywords, 3,760 searches as tagged. Add "token calculator" (1,300), where every top-10 result is a tool.
- **Top keywords:** token calculator 1,300, cheapest ai 480 (KD 17), cheapest llm api 260, cheapest ai models 260 (KD 1), ai pricing comparison 260, llm pricing comparison 170, llm pricing calculator 70 (KD 6), llm api pricing comparison 140.
- **What Google shows:** tools only (token-calculator.net, tokencalculator.ai, llm-prices.com, pricepertoken).
- **Build:**
  - token and cost calculator
  - LLM API price comparison table
  - "cheapest model by task"
  - gateway fee calculator, already inside the OpenRouter compare page
  - AI coding cost-per-developer calculator

  These also attract links.

#### F. Coding tools through the gateway: `/integrations/{tool}`
- **Demand:** 134 keywords, 19,390 searches across 7 pages, median KD 18.
- **Top keywords:** claude code router 2,900 (KD 11), claude code api key 1,300, codex api key 1,300, openrouter for claude code 880 (KD 13), opencode config 880, cursor api key 590, opencode api key 590, claude code proxy 480 (KD 18).
- **What Google shows:** GitHub projects (claude-code-router), official docs, and OpenRouter's own pages for "claude code openrouter".
- **Who has these pages:** OpenRouter (248), LiteLLM (263) and Helicone (64). Nautili has 2.
- **Build:** one page per coding tool and SDK covering setup, environment variables, base URL, keys, routing profiles and budgets:
  - **Coding tools:** Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Cline, Roo Code, Kilo Code, Continue, Aider.
  - **SDKs and frameworks:** OpenAI SDK, Anthropic SDK, Vercel AI SDK, LangChain, LlamaIndex.

#### G. Category pillar pages: `/ai-gateway`, `/llm-gateway`, `/llm-router`, `/llm-proxy`, `/openai-compatible-api`
- **Demand:** 316 keywords, 18,520 searches across 6 pages. The head terms are hard; the long tail is easy.
- **Top keywords:** ai gateway 3,600 (KD 56), ai gateways 3,600, llm gateway 1,900 (KD 40), llm gateways 1,900 (KD 26), ai router 1,000, llm router 880, openai compatible api 480, llm proxy 390 (KD 14), what is an ai gateway 390, best ai gateway 140 (KD 2).
- **What Google shows:** vendor product pages (Vercel, Cloudflare, Kong, TrueFoundry, Portkey) and explainers (Microsoft, IBM), plus Gartner Peer Insights.
- **Build:** five pillar pages that define each term, show the architecture, compare build versus buy, and link to the feature pages. Plus a "Best AI gateways 2026" roundup that includes Nautili.

### Priority 2: next quarter

#### H. Model vs model: `/models/compare/{a}-vs-{b}`
- **Demand:** 485 keywords, 221,170 searches, median KD 10.
  - **Biggest pages:** ChatGPT vs Claude 120,800 (consumer), Claude Opus vs Sonnet 21,600 (KD 8), ChatGPT vs Grok 16,700, ChatGPT vs Perplexity 12,500, Claude Opus versions 5,600 (KD 3), Claude vs Grok 4,200 (KD 0).
- **What Google shows:** listicles, Reddit and Substack. OpenRouter ranks in 65 top-10 positions and nexos.ai in 59.
- **Fit:** medium. ChatGPT vs Claude is mostly consumer intent. API model pairs (Opus vs Sonnet 8,100, KD 5–9; Opus 5 vs Opus 4.8; Sonnet vs Haiku) fit well.
- **Build:** a generated template showing price, context window, speed and benchmarks side by side, and the cost of 1M requests. Start with 50 API pairs, and add editorial copy to the top 10.

#### I. Provider API-key guides: `/guides/api-keys/{provider}`
- **Demand:** 200 keywords, 161,170 searches.
  - **Biggest pages:** Anthropic 52,800 (KD 19), Google 51,600 (KD 29), OpenAI 31,800 (KD 24), Groq 8,700, xAI 4,400, DeepSeek 3,900 (KD 15).
- **What Google shows:** official docs hold the top 3. Below them are YouTube, Reddit and blog guides. Bifrost's API-key guides are among its top-earning pages.
- **Fit:** medium. These readers are developers starting to bring their own keys; end each guide with "use this key across tools with budgets".
- **Build:** guides for Anthropic, OpenAI, Gemini, DeepSeek, xAI, Groq, Mistral and OpenRouter.

#### J. Provider status and uptime: `/status/{provider}`
- **Demand:** 56 keywords, 68,580 searches (47,780 at KD 20 or below). Biggest pages: `/status/openai` 42,700, `/status/anthropic` 23,200.
- **Top keywords:** chatgpt status 18,100 (KD 16), anthropic status 8,100, claude ai status 3,600, claude uptime 1,900 (KD 8), is deepseek down 1,900 (KD 7).
- **What Google shows:** status-page services (status.openai.com, Downdetector, isdown, UptimeRobot). Bifrost's `/provider-status/openai` is its single biggest page.
- **Fit:** good if the pages show Nautili's own health and failover data. Without that data the pages won't compete.

#### K. Self-hosted and private AI: `/self-hosted`, `/private-llm`
- **Demand:** 202 keywords, 32,520 searches across 3 pages (`/self-hosted` 13,900, `/on-premise-llm` 9,500, `/private-llm` 9,200), median KD 12. 191 keywords have no gateway competitor in the top 20.
- **Top keywords:** self hosted ai 4,400 (KD 18), private llm 3,600 (KD 10), self-hosted llm 3,600 (KD 2), private ai platform 3,600 (KD 15), on premise ai 3,600 (KD 0), on-premise llm 2,900 (KD 3).
- **What Google shows:** mixed. Hardware vendors (Supermicro, Dell) for the "server" searches, onprem.ai, Reddit and GitHub.
- **Fit:** high for "self-hosted / private LLM gateway" pages. Leave the hardware searches alone.
- **Build:** a self-hosted landing page (Helm, Docker Compose, air-gapped, own GPUs, no prompt retention) and a "private LLM" explainer.

#### L. Runtime governance, guardrails and shadow AI: `/ai-governance`, `/shadow-ai`, `/features/guardrails`
- **Demand:** 241 keywords, 40,880 searches across 7 pages, median KD 18.
- **Top keywords:** ai governance 6,600 (KD 36), shadow ai 4,400 (KD 27), what is shadow ai 2,900, guardrails ai 1,600, ai governance platforms 1,000, ai compliance 880 (KD 14), ai security platforms 720 (KD 11).
- **What Google shows:** explainers (IBM, Palo Alto, Vanta), plus listicles for the "platforms" searches.
- **Build:** a shadow-AI page tied to Harness, a runtime-governance page, a guardrails feature page, and glossary entries for PII redaction and prompt injection.

#### M. Competitor pricing explainers: `/compare/{x}/pricing`
- **Demand:** 64 keywords, 11,060 searches. Most of it is one page: `/compare/openrouter/pricing` at 9,000.
- **Top keywords:** openrouter pricing 1,600 (KD 28), openrouter free 1,300 (KD 14), openrouter credits 480, openrouter costs 390 (KD 6), langsmith pricing 390.
- **What Google shows:** OpenRouter's own pages, plus costgoat and Reddit.
- **Build:** "OpenRouter pricing explained" with the fee calculator. Add LiteLLM Enterprise pricing and Helicone pricing pages.

#### N. MCP and agent gateway: `/features/mcp`, glossary entries
- **Demand:** 211 keywords, 25,860 searches across 6 pages.
- **Top keywords:** mcp connector 3,600 (KD 9), mcp vs api 2,900 (KD 8), mcp gateway 2,400 (KD 21), agent gateway 1,600, mcp authentication 590.
- **Who leads:** TrueFoundry, with 20 top-10 positions.
- **Fit:** needs a product decision first. Build only if Nautili supports MCP or has it on a dated roadmap. Explainer pages such as "MCP vs API" can be written either way.

#### O. Rate-limit and error pages: `/errors/{provider}/{error}`
- **Demand:** 28 keywords, 4,110 searches, median KD 8.5. Most of it is one page: `/errors/anthropic/529-overloaded` at 2,700.
- **Top keywords:** claude 529 overloaded 720 (KD 0), 529 overloaded claude 590 (KD 0), openai rate limits 320, claude code 529 overloaded 210.
- **Why now:** Portkey's 563-page error library has been removed. Each page should explain the error and show how fallback routing avoids it.

#### P. Glossary: `/glossary/{term}`
- TrueFoundry earns 25% of its top-page traffic from 264 glossary entries, and Langfuse has 163.
- **Build:** 40 entries drawn from the topics above:
  - AI gateway, LLM proxy, LLM router, OpenAI-compatible API, BYOK
  - prompt caching (1,600), semantic caching (480, KD 10)
  - evals (the "evals meaning" and "eval definition" searches total about 5,000 at KD 1–13)
  - shadow AI, prompt injection, PII redaction
  - token cost, context window, rate limiting, fallback, failover
  - MCP connector, chargeback, showback

### Priority 3: needs product data or a decision

| Set | Demand | Why it waits |
|---|---|---|
| Model leaderboards (`/models/rankings/*`) | 153 keywords, 90,100 searches, median KD 43 (head terms KD 90+) | Artificial Analysis and LM Arena hold the head terms. Start with long-tail rankings Nautili can generate from list prices, such as "cheapest", "cheapest for coding" and "biggest context window", the way Requesty's `/models/rankings/cheapest` does. |
| LLM evaluation pages | 299 keywords, 38,800 searches | Langfuse, Maxim and DeepEval hold the docs results. Cover it with the glossary plus an evaluations feature page. |
| LLM observability | 113 keywords, 12,900 searches | Datadog and Langfuse lead. One feature page plus a glossary entry. |
| AI cost management / FinOps | 172 keywords, 20,900 searches, median KD 14 | Google shows finance and procurement tools (1Password, Tempo, Zylo) for "spend management". Frame it as "AI cost management for engineering". |
| Provider API docs (`/providers/{p}`) | 449 keywords, 203,600 searches, median KD 34 | OpenRouter, LiteLLM and Requesty win with "{provider} API via gateway" pages. Expand the existing 93 provider pages with setup snippets and model lists. |
| Customer stories, changelog, status, AI coding spend report | Not driven by search | Needed for trust, freshness and links. TrueFoundry has 23 case studies, LLMGateway 206 changelog entries, Requesty 538 data pages. |

---

## 6. Fixes to existing pages

| Fix | Why |
|---|---|
| **Redirect retired model pages (301) to their successor, or keep an archived page** with "retired, use X" | 6 of 26 ranking URLs are now 404, including the page behind Nautili's three biggest keywords |
| **Keep `?from=` variants out of the index:** canonical to the clean URL and drop the parameter from internal links | Google indexed tracking-parameter URLs instead of the clean ones |
| **Model page template:** add a pricing block, cheaper alternatives, a "compare with" block linking to the model-vs-model pages, and a code snippet | It becomes the base for sets C, E and H |
| **Provider pages:** setup snippet, full price table, status link, API-key guide link | They become `/pricing/{provider}` and pick up provider API searches |
| **`/compare` hub:** list every compare and alternatives page with a criteria matrix | Today it holds 2 comparisons |
| **`/integrations` hub:** a card per tool linking to its page | Today it holds 1 integration page |
| **Blog categories:** `/blog/category/Engineering` is still in the sitemap | Redirect to `/blog` (from the sitemap work) |
| **Internal linking:** link from blog posts to the `/ai-coding` hub and tool pages, from model pages to pricing and compare pages, and from the glossary to feature pages | Turns each set into a cluster rather than isolated pages |

---

## 7. Proposed site structure

```
/                                   home (rebuilt)
/how-it-works  /security → /trust   /pricing/inference
/features/  spend-attribution · budgets · routing · evaluations · guardrails · caching · failover · self-hosted · own-gpus · mcp*
/solutions/ engineering-leaders · platform-teams · ai-product-teams · finance
/ai-coding/                         hub: what AI coding costs
   claude-code · codex · cursor · copilot · gemini-cli · opencode            (pricing, plans, limits, team usage)
   claude-code/pricing · claude-code/usage-limits · …                         (per-tool sub-pages)
   cursor-vs-claude-code · claude-code-vs-codex · copilot-vs-claude-code · … (comparisons)
/integrations/                      claude-code · codex · cursor · gemini-cli · opencode · cline · roo-code · kilo-code · continue · aider
                                    openai-sdk · anthropic-sdk · vercel-ai-sdk · langchain · llamaindex
/models/                            catalog (380) + /models/{org}/{model} with pricing block
   compare/{a}-vs-{b}               model-vs-model (start with 50 API pairs)
   rankings/cheapest · rankings/coding · rankings/context-window
/pricing/{provider}                 anthropic · openai · google · deepseek · xai · mistral · …
/providers/{provider}               (existing 93, enriched)
/status/{provider}                  (when gateway health data is available)
/tools/                             token-cost-calculator · llm-price-comparison · gateway-fee-calculator · ai-coding-cost-calculator
/alternatives/                      openrouter · litellm · portkey · helicone · requesty · bifrost
/compare/                           openrouter · portkey · litellm · helicone · requesty · truefoundry · bifrost · cloudflare · vercel · kong
/ai-gateway  /llm-gateway  /llm-router  /llm-proxy  /openai-compatible-api  /self-hosted  /private-llm  /shadow-ai  /ai-governance
/glossary/{term}                    40 entries
/guides/  (existing 13) + api-keys/{provider}
/errors/{provider}/{error}
/customers/  /changelog  /reports/ai-coding-spend
/docs/  /blog/
```
\* MCP only if the product supports it.

---

## 8. Order of work

| When | Build | Searches addressed (KD 20 or below) |
|---|---|---:|
| Month 1 | Fixes in §6. `/ai-coding` hub plus Claude Code, Codex and Cursor pages. 6 alternatives pages. Fee and token calculators. | ≈ 61k |
| Month 2 | 6 coding-tool comparison pages. Provider pricing hubs (Anthropic, OpenAI, Google, DeepSeek). Pricing block on the model template. 5 category pillar pages. 8 compare pages. | ≈ 73k |
| Month 3 | 10 integration pages. Self-hosted and private-LLM pages. Shadow AI and governance pages. First 20 glossary entries. First 50 model-vs-model pages (Claude-family and other API pairs first). | ≈ 106k |
| Next quarter | API-key guides, error pages, status pages (with data), rankings, remaining glossary entries, customer stories, changelog, AI coding spend report | — |

"Searches addressed" is the deduplicated monthly search volume at KD 20 or below of the pages built that month (see §9). It shows the size of the opportunity, not a traffic forecast.

---

## 9. Page-level plan

This section breaks each set into individual pages. Each page gets its own group of keywords, so every keyword counts toward one page only. **Close variants are counted once**: "claude api price", "claude api prices" and "claude api pricing" share one volume figure in Google's data and would otherwise be counted three times. The full plan is in `data/nautili-gap/pages-plan.csv`. It has 231 rows: 152 pages with at least 300 searches a month, plus 79 smaller topics to cover inside a parent page. For each row it gives the page's secondary keywords and its best-ranking competitor.

**Columns:**
- **Searches/mo** is the deduplicated monthly volume of every keyword assigned to the page.
- **KD ≤20** is the share of that volume at difficulty 20 or below.
- **Google today** is the mix of the top 10 results for the primary keyword, checked in December 2026.
- **Build as:**
  - "Page" means a standalone URL.
  - "Section" means official pages hold most of the top 10, so cover it inside the tool or provider page.
  - "Block on model page" means add a pricing section to the existing `/models/...` page.

| Priority | Pages (300+ searches/mo) | Searches/mo (deduplicated) | at KD ≤20 |
|---|---:|---:|---:|
| P1 | 70 | 276,890 | 136,210 |
| P2 | 62 | 569,460 | 342,480 |
| P3 | 20 | 267,130 | 43,080 |

### P1-A AI coding pricing, usage & plans: 14 pages, 110,180 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/ai-coding/claude-code/pricing` | Merge/expand: `blog/claude-code-cost` | 33,760 | 77% | claude code subscription (22,200, 15) | pricing guides 3, forums 2, other sites 2 | High | Page |
| `/ai-coding/codex/pricing` | New | 18,740 | 50% | codex pricing (8,100, 12) | pricing guides 6, official pages 2, forums 1 | High | Page |
| `/ai-coding/copilot/pricing` | New | 17,400 | 2% | github copilot pricing (8,100, 83) | GitHub 4, pricing guides 4, forums 1 | Medium (KD high) | Page, long-term (KD 50+) |
| `/ai-coding/claude-code/usage-limits` | New | 13,870 | 35% | claude code usage (4,400, 27) | other sites 6, official pages 3, video 1 | High | Page |
| `/ai-coding/cursor/usage-limits` | New | 7,820 | 75% | cursor usage (4,400, 12) | official pages 2, other sites 2, explainers 2 | High | Page |
| `/ai-coding/cursor/pricing` | Merge/expand: `blog/cursor-cost-per-developer` | 4,670 | 74% | cursor cost (1,000, 18) | pricing guides 5, official pages 2, forums 1 | High | Page |
| `/ai-coding/opencode/pricing` | New | 3,220 | 0% | opencode go subscription (880, 23) | official pages 5, pricing guides 3, forums 1 | High | Section (official pages dominate) |
| `/ai-coding/codex/usage-limits` | New | 3,010 | 6% | openai codex usage (720, 40) | official pages 4, forums 4, GitHub 1 | High | Section (official pages dominate) |
| `/ai-coding/copilot/teams` | New | 2,300 | 1% | copilot enterprise (880, 65) | official pages 6, other sites 1, GitHub 1 | Medium (KD high) | Section (official pages dominate) |
| `/ai-coding/claude-code/teams` | New | 1,830 | 97% | claude code team (1,600, 10) | official pages 5, other sites 2, video 2 | High | Section (official pages dominate) |
| `/ai-coding/cursor/teams` | New | 1,420 | 2% | cursor teams (880, 25) | — | High | Page |
| `/ai-coding/codex/teams` | New | 810 | 0% | codex enterprise (260, 33) | official pages 6, other sites 1, forums 1 | High | Section (official pages dominate) |
| `/ai-coding/opencode/usage-limits` | New | 700 | 40% | opencode usage (210, 66) | official pages 7, GitHub 1, pricing guides 1 | High | Section (official pages dominate) |
| `/ai-coding` | New | 630 | 83% | ai coding tools cost analysis (260, 20) | pricing guides 5, comparison posts 2, forums 1 | High | Page |

### P1-B Coding tool vs coding tool: 8 pages, 36,170 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/ai-coding/claude-code-vs-cursor` | New | 16,140 | 100% | cursor vs claude code (8,100, 2) | comparison posts 8, forums 1, other sites 1 | High | Page |
| `/ai-coding/claude-code-vs-codex` | New | 12,050 | 1% | claude code vs codex (6,600, 32) | comparison posts 6, forums 2, video 2 | High | Page |
| `/ai-coding/claude-code-alternatives` | New | 2,280 | 84% | claude code alternative (1,300, 6) | comparison posts 6, forums 2, official pages 1 | High | Page |
| `/ai-coding/claude-code-vs-copilot` | New | 1,810 | 100% | github copilot vs claude code (1,600, 0) | comparison posts 7, forums 2, video 1 | High | Page |
| `/ai-coding/best-ai-coding-tools` | New | 1,640 | 62% | best coding agents (880, 12) | comparison posts 4, video 2, vendors 1 | High | Page |
| `/ai-coding/claude-code-vs-gemini-cli` | New | 1,300 | 100% | gemini cli vs claude code (1,300, 2) | comparison posts 7, forums 2, video 1 | High | Page |
| `/ai-coding/copilot-vs-cursor` | New | 480 | 100% | cursor vs github copilot (480, 18) | comparison posts 8, forums 1, GitHub 1 | High | Page |
| `/ai-coding/opencode-vs-others` | New | 470 | 100% | openrouter vs opencode (210, 0) | other sites 5, forums 2, vendors 1 | High | Page |

### P1-C Model API pricing & token cost: 24 pages, 81,270 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/pricing/anthropic` | New | 29,720 | 77% | claude api pricing (8,100, 1) | pricing guides 7, forums 1, vendors 1 | High | Page |
| `/pricing/openai` | New | 23,640 | 4% | openai api pricing (12,100, 38) | official pages 3, pricing guides 3, tools 2 | High | Page |
| `/pricing/llm-api-pricing` | New | 6,470 | 68% | ai token cost (1,300, 11) | pricing guides 4, comparison posts 2, explainers 2 | High | Page |
| `/pricing/deepseek` | New | 5,110 | 74% | deepseek api price (3,600, 15) | pricing guides 6, official pages 2, forums 1 | High | Page |
| `/pricing/google` | New | 3,540 | 3% | gemini api costs (1,300, 26) | official pages 4, pricing guides 4, tools 1 | High | Page |
| `/pricing/xai` | New | 2,730 | 36% | grok api price (1,000, 30) | official pages 3, pricing guides 3, forums 1 | High | Page |
| `/pricing/anthropic/opus` | New | 1,120 | 53% | claude opus api price (590, 5) | pricing guides 6, forums 1, official pages 1 | High | Block on model page |
| `/pricing/deepseek/deepseek-v4` | New | 880 | 36% | deepseek v4 flash api pricing (390, 25) | pricing guides 4, official pages 2, vendors 2 | High | Block on model page |
| `/pricing/anthropic/fable-5` | New | 750 | 28% | claude fable 5 api price (390, 25) | pricing guides 5, official pages 2, vendors 2 | High | Block on model page |
| `/pricing/anthropic/haiku-4.5` | New | 740 | 0% | claude haiku 4.5 api pricing (720, 24) | pricing guides 3, official pages 2, other sites 2 | High | Block on model page |
| `/pricing/perplexity` | New | 690 | 9% | perplexity api price (480, 27) | pricing guides 5, other sites 2, forums 1 | High | Page |
| `/pricing/anthropic/sonnet` | New | 690 | 52% | claude sonnet api price (320, 8) | pricing guides 7, official pages 1, forums 1 | High | Block on model page |
| `/pricing/anthropic/opus-4.6` | New | 660 | 83% | claude opus 4.6 api pricing (480, 10) | pricing guides 4, official pages 2, vendors 2 | High | Block on model page |
| `/pricing/moonshot` | New | 610 | 7% | kimi api price (390, 29) | pricing guides 4, other sites 2, vendors 1 | High | Page |
| `/pricing/anthropic/sonnet-4.6` | New | 500 | 86% | claude sonnet 4.6 api pricing (320, 14) | pricing guides 6, vendors 2, official pages 1 | High | Block on model page |
| `/pricing/openai/gpt-5.5` | New | 440 | 20% | gpt-5.5 api pricing (210, 59) | official pages 4, pricing guides 4, vendors 1 | High | Block on model page |
| `/pricing/anthropic/opus-4.8` | New | 420 | 62% | claude opus 4.8 api pricing (260, 2) | pricing guides 5, vendors 2, forums 1 | High | Block on model page |
| `/pricing/anthropic/opus-5.5` | New | 420 | 50% | opus 5.5 token cost (210, 16) | comparison posts 2, pricing guides 2, tools 2 | High | Block on model page |
| `/pricing/anthropic/opus-4.7` | New | 400 | 95% | claude opus 4.7 api pricing (260, 0) | pricing guides 4, vendors 2, tools 2 | High | Block on model page |
| `/pricing/zai` | New | 400 | 38% | glm api pricing (140, 62) | vendors 4, other sites 3, pricing guides 1 | High | Page |
| `/pricing/anthropic/haiku` | New | 370 | 46% | claude haiku api pricing (170, 12) | pricing guides 5, official pages 1, forums 1 | High | Block on model page |
| `/pricing/openai/gpt-5` | New | 340 | 0% | openai gpt 5 api pricing (210, 100) | official pages 7, vendors 1, tools 1 | High | Block on model page |
| `/pricing/anthropic/sonnet-5` | New | 320 | 100% | claude sonnet 5 api price (320, 15) | pricing guides 6, official pages 3, forums 1 | High | Block on model page |
| `/pricing/anthropic/opus-5` | New | 310 | 45% | claude opus 5 api pricing (140, 8) | pricing guides 4, vendors 3, tools 2 | High | Block on model page |

### P1-D Competitor alternatives & vs: 9 pages, 8,630 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/alternatives/openai-api` | New | 2,400 | 100% | openai api alternatives (2,400, 0) | comparison posts 6, forums 3, video 1 | High | Page |
| `/alternatives/openrouter` | Merge/expand: `compare/openrouter` | 1,890 | 90% | openrouter alternatives (1,000, 0) | comparison posts 7, forums 1, video 1 | High | Page |
| `/compare/sglang-vs-vllm` | New | 1,000 | 100% | sglang vs vllm (1,000, 10) | comparison posts 8, forums 1, GitHub 1 | Low (inference engines) | Page |
| `/compare/langfuse-vs-langsmith` | New | 790 | 100% | langfuse vs langsmith (720, 0) | comparison posts 8, forums 1, official pages 1 | Medium (observability) | Page |
| `/alternatives/langsmith` | New | 710 | 99% | langchain vs langgraph vs langsmith (210, 3) | comparison posts 6, video 2, forums 1 | Medium (observability) | Page |
| `/alternatives/litellm` | New | 630 | 98% | litellm alternatives (480, 0) | comparison posts 9, forums 1 | High | Page |
| `/alternatives/langfuse` | New | 570 | 100% | langfuse alternatives (170, 0) | comparison posts 9, forums 1 | Medium (observability) | Page |
| `/compare/litellm-vs-openrouter` | New | 320 | 100% | litellm vs openrouter (320, 4) | comparison posts 6, forums 2, vendors 1 | High | Page |
| `/alternatives/other` | New | 320 | 100% | lm studio vs open webui (110, 0) | comparison posts 4, video 3, forums 2 | Low | Page |

### P1-E Calculators & price tools: 3 pages, 3,550 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/models/rankings/cheapest` | New | 1,410 | 71% | cheapest ai (480, 17) | comparison posts 4, other sites 2, forums 1 | High | Page |
| `/tools/llm-price-comparison` | New | 1,260 | 31% | ai pricing comparison (260, 32) | — | High | Page |
| `/tools/cloud-llm-pricing-calculator` | New | 880 | 36% | aws bedrock pricing calculator (260, 17) | tools 6, official pages 2, pricing guides 2 | High | Page |

### P1-F Coding tools through the gateway: 6 pages, 18,810 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/integrations/claude-code` | Merge/expand: `integrations/claude-code` | 6,720 | 61% | claude code api key (1,300, 27) | official pages 5, forums 2, video 2 | High | Section (official pages dominate) |
| `/integrations/opencode` | New | 3,730 | 11% | opencode config (880, 42) | official pages 4, GitHub 2, other sites 2 | High | Section (official pages dominate) |
| `/integrations/claude-code (routing)` | Merge/expand: `blog/claude-code-proxy` | 2,910 | 100% | claude code router (2,900, 11) | other sites 5, forums 2, GitHub 1 | High | Page |
| `/integrations/codex` | New | 2,410 | 29% | codex api key (1,300, 30) | official pages 3, forums 3, other sites 2 | High | Page |
| `/integrations/cursor` | New | 2,120 | 50% | cursor settings (720, 28) | official pages 4, video 2, forums 2 | High | Page |
| `/integrations/copilot` | New | 920 | 40% | copilot api key (320, 18) | other sites 3, official pages 2, GitHub 2 | High | Page |

### P1-G Category pillars (gateway/router/proxy): 6 pages, 18,280 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/ai-gateway` | New | 7,890 | 21% | ai gateways (3,600, 55) | vendors 6, explainers 2, comparison posts 1 | High | Page |
| `/llm-router` | Merge/expand: `blog/llm-routing-profiles` | 4,390 | 11% | ai router (1,000, 22) | explainers 2, vendors 2, other sites 2 | High | Page |
| `/llm-gateway` | New | 2,650 | 0% | llm gateways (1,900, 26) | vendors 4, comparison posts 3, forums 1 | High | Page |
| `/open-source-ai-gateway` | Merge/expand: `blog/open-source-llm-gateways` | 1,180 | 0% | open source ai gateway (480, 40) | vendors 4, comparison posts 3, GitHub 1 | High | Page |
| `/llm-proxy` | New | 1,170 | 86% | ai proxy (480, 16) | GitHub 2, vendors 2, other sites 2 | High | Page |
| `/openai-compatible-api` | New | 1,000 | 11% | openai compatible api (480, 29) | other sites 3, official pages 2, vendors 2 | High | Page |

### P2-H Model vs model: 21 pages, 219,500 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/models/compare/chatgpt-vs-claude` | New | 120,720 | 89% | claude vs chatgpt (60,500, 13) | comparison posts 5, video 2, other sites 2 | Low-medium (consumer intent) | Page |
| `/models/compare/claude-opus-vs-sonnet` | New | 21,610 | 100% | claude sonnet vs opus (8,100, 5) | comparison posts 7, official pages 1, forums 1 | Medium | Page |
| `/models/compare/chatgpt-vs-grok` | New | 16,400 | 98% | grok vs chatgpt (8,100, 0) | comparison posts 8, forums 2 | Low (consumer) | Page |
| `/models/compare/chatgpt-vs-perplexity` | New | 12,170 | 100% | perplexity vs chatgpt (6,600, 13) | comparison posts 8, forums 1, video 1 | Low (consumer) | Page |
| `/models/compare/chatgpt-vs-others` | New | 9,620 | 80% | gpt sol vs terra vs luna (1,300, 14) | comparison posts 4, other sites 3, forums 1 | Low (consumer) | Page |
| `/models/compare/claude-vs-others` | New | 6,980 | 90% | claude model comparison (2,400, 19) | comparison posts 4, official pages 2, explainers 1 | Medium | Page |
| `/models/compare/gemini-vs-others` | New | 5,950 | 79% | gemini thinking vs pro (1,300, 17) | official pages 3, explainers 2, comparison posts 2 | Medium | Page |
| `/models/compare/claude-opus-versions` | New | 5,620 | 100% | opus 5 vs opus 4.8 (1,000, 0) | comparison posts 7, forums 1, other sites 1 | Medium | Page |
| `/models/compare/claude-fable-versions` | New | 4,540 | 100% | gpt 6 astra vs fable 5.1 (720, 4) | comparison posts 7, video 2, forums 1 | Medium | Page |
| `/models/compare/claude-vs-grok` | New | 4,150 | 100% | grok vs claude (2,400, 0) | comparison posts 5, video 2, forums 1 | Medium | Page |
| `/models/compare/claude-fable-vs-opus` | New | 2,540 | 100% | opus 5 vs fable 5 (2,400, 9) | comparison posts 7, video 2, forums 1 | Medium | Page |
| `/models/compare/claude-haiku-vs-sonnet` | New | 2,340 | 100% | haiku vs sonnet (1,300, 10) | comparison posts 6, official pages 2, forums 1 | Medium | Page |
| `/models/compare/claude-haiku-vs-opus` | New | 2,070 | 100% | opus vs sonnet vs haiku (1,000, 6) | comparison posts 6, video 2, official pages 1 | Medium | Page |
| `/models/compare (other pairs)` | New | 1,440 | 100% | fable vs astra (590, 7) | comparison posts 6, video 2, forums 1 | Medium | Page |
| `/models/compare/chatgpt-vs-gemini` | New | 690 | 100% | gemini 3 vs chatgpt 5.1 (260, 10) | comparison posts 7, video 2, forums 1 | Medium | Page |
| `/models/compare/qwen-vs-others` | New | 540 | 100% | qwen 3.6 vs gemma 4 (260, 0) | comparison posts 5, video 2, other sites 2 | Medium | Page |
| `/models/compare/deepseek-vs-others` | New | 540 | 100% | deepseek vs other ai models (170, 9) | comparison posts 7, forums 1, other sites 1 | Medium | Page |
| `/models/compare/kimi-vs-others` | New | 470 | 100% | kimi k3 vs glm 5.3 (210, 0) | comparison posts 6, forums 1, official pages 1 | Medium | Page |
| `/models/compare/claude-sonnet-versions` | New | 400 | 100% | claude sonnet 4.6 vs 5 (110, 9) | comparison posts 3, official pages 2, other sites 2 | Medium | Page |
| `/models/compare/claude-vs-qwen` | New | 390 | 100% | qwen vs claude (390, 0) | comparison posts 6, video 2, forums 1 | Medium | Page |
| `/models/compare/deepseek-vs-qwen` | New | 320 | 100% | deepseek vs qwen (320, 0) | comparison posts 7, forums 2, video 1 | Medium | Page |

### P2-I Provider API-key guides: 12 pages, 160,470 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/guides/api-keys/anthropic` | New | 52,750 | 50% | anthropic api key (22,200, 27) | official pages 5, forums 3, video 1 | Medium | Section (official pages dominate) |
| `/guides/api-keys/google` | New | 51,530 | 0% | gemini api keys (40,500, 26) | official pages 6, video 2, other sites 1 | Medium | Section (official pages dominate) |
| `/guides/api-keys/openai` | New | 31,730 | 0% | openai api key (27,100, 23) | other sites 4, official pages 3, video 2 | Medium | Page |
| `/guides/api-keys/groq` | New | 8,700 | 0% | groq api key (8,100, 41) | official pages 6, video 2, forums 1 | Medium | Section (official pages dominate) |
| `/guides/api-keys/xai` | New | 4,370 | 30% | grok api keys (2,900, 27) | other sites 5, official pages 2, video 2 | Medium | Page |
| `/guides/api-keys/deepseek` | New | 3,860 | 100% | deepseek api key (3,600, 15) | official pages 2, other sites 2, video 2 | Medium | Page |
| `/guides/api-keys/openrouter` | New | 3,750 | 0% | openrouter api keys (3,600, 22) | vendors 4, video 2, other sites 2 | Medium | Page |
| `/guides/api-keys/moonshot` | New | 1,720 | 0% | kimi api key (1,000, 56) | other sites 7, video 1, vendors 1 | Medium | Page, long-term (KD 50+) |
| `/guides/api-keys/mistral` | New | 760 | 4% | mistral api key (590, 27) | official pages 5, video 2, other sites 2 | Medium | Section (official pages dominate) |
| `/guides/api-keys/zai` | New | 490 | 65% | z.ai api key (320, 16) | other sites 8, forums 1, video 1 | Medium | Page |
| `/guides/api-keys/qwen` | New | 480 | 0% | qwen api key (480, 30) | other sites 5, video 2, vendors 1 | Medium | Page |
| `/guides/api-keys` | New | 330 | 0% | cohere api key (210, 42) | other sites 6, pricing guides 2, official pages 1 | Medium | Page |

### P2-J Provider status & uptime: 4 pages, 68,580 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/status/openai` | New | 42,650 | 96% | chatgpt status (18,100, 16) | status sites 9, forums 1 | Medium (needs live data) | Page |
| `/status/anthropic` | New | 23,200 | 19% | anthropic status (8,100, 40) | status sites 7, official pages 2, forums 1 | Medium (needs live data) | Page |
| `/status/deepseek` | New | 1,990 | 95% | is deepseek down (1,900, 7) | status sites 8, forums 1, other sites 1 | Medium (needs live data) | Page |
| `/status/openrouter` | New | 740 | 100% | openrouter status (390, 11) | status sites 5, vendors 3, forums 2 | Medium (needs live data) | Page |

### P2-K Self-hosted & private AI: 3 pages, 32,520 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/self-hosted` | Merge/expand: `guides/self-host-the-gateway-with-helm` | 13,840 | 81% | self hosted ai (4,400, 18) | other sites 3, forums 2, video 2 | High | Page |
| `/on-premise-llm` | New | 9,470 | 100% | on premise ai (3,600, 0) | other sites 4, comparison posts 2, forums 1 | High | Page |
| `/private-llm` | New | 9,210 | 100% | private ai platform (3,600, 15) | other sites 4, comparison posts 2, explainers 2 | High | Page |

### P2-L Governance, guardrails & shadow AI: 7 pages, 40,880 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/ai-governance` | Merge/expand: `blog/llm-governance` | 10,870 | 20% | ai governance (6,600, 36) | explainers 4, other sites 3, comparison posts 2 | Medium | Page |
| `/ai-security` | New | 7,750 | 25% | ai security (4,400, 39) | explainers 3, other sites 3, comparison posts 2 | Medium | Page |
| `/glossary/prompt-injection` | New | 6,970 | 2% | prompt injection (5,400, 65) | other sites 3, explainers 2, official pages 2 | Medium (KD 60) | Page, long-term (KD 50+) |
| `/shadow-ai` | New | 6,380 | 12% | shadow ai (4,400, 27) | explainers 4, other sites 4, vendors 1 | Medium | Page |
| `/features/guardrails` | Merge/expand: `guides/govern-llm-traffic-with-guardrails` | 5,970 | 46% | guardrails ai (1,600, 20) | other sites 6, explainers 3, GitHub 1 | Medium | Page |
| `/features/pii-redaction` | Merge/expand: `guides/keep-secrets-and-pii-out-of-prompts` | 1,920 | 70% | pii redaction (320, 0) | other sites 5, official pages 2, explainers 2 | Medium | Page |
| `/ai-compliance` | New | 1,020 | 100% | ai compliance (880, 14) | other sites 6, explainers 2, pricing guides 1 | Medium | Page |

### P2-M Competitor pricing explainers: 4 pages, 10,650 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/compare/openrouter/pricing` | Merge/expand: `compare/openrouter` | 9,040 | 33% | openrouter free models (2,900, 49) | vendors 7, forums 1, comparison posts 1 | High | Page |
| `/compare/langsmith/pricing` | New | 740 | 62% | langsmith pricing (390, 17) | official pages 5, comparison posts 3, pricing guides 2 | High | Section (official pages dominate) |
| `/compare/litellm/pricing` | New | 470 | 9% | litellm pricing (170, 28) | vendors 5, pricing guides 2, tools 1 | High | Page |
| `/compare/langfuse/pricing` | New | 400 | 8% | langfuse pricing (320, 33) | vendors 5, pricing guides 4, GitHub 1 | High | Page |

### P2-N MCP & agent gateway: 6 pages, 25,860 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/features/mcp-gateway` | New | 6,610 | 28% | mcp gateway (2,400, 21) | vendors 4, explainers 4, GitHub 1 | Product decision | Page |
| `/blog/mcp-vs-api` | New | 5,530 | 96% | mcp vs api (2,900, 8) | comparison posts 6, forums 3, other sites 1 | Product decision | Page |
| `/glossary/mcp-connector` | New | 3,950 | 99% | mcp connector (3,600, 9) | explainers 4, other sites 3, official pages 2 | Product decision | Page |
| `/features/agent-gateway` | New | 3,630 | 3% | agent gateway (1,600, 36) | other sites 5, vendors 3, official pages 1 | Product decision | Page |
| `/features/mcp-registry` | New | 3,570 | 14% | mcp registry (1,300, 54) | official pages 2, GitHub 2, explainers 2 | Product decision | Page |
| `/guides/mcp-security` | New | 2,570 | 21% | mcp auth (590, 30) | official pages 3, other sites 2, vendors 2 | Product decision | Page |

### P2-O Rate limits & error codes: 3 pages, 3,700 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/errors/anthropic/529-overloaded` | New | 2,670 | 100% | claude 529 overloaded (720, 0) | forums 3, other sites 2, vendors 2 | Medium | Page |
| `/errors/openai/rate-limits` | New | 520 | 100% | openai rate limits (320, 18) | — | Medium | Page |
| `/errors/anthropic/rate-limits` | New | 510 | 22% | anthropic rate limits (170, 27) | official pages 4, other sites 3, forums 2 | Medium | Page |

### P2-P Glossary: caching: 2 pages, 7,300 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/glossary/prompt-caching` | New | 6,480 | 8% | prompt caching (1,600, 47) | other sites 4, official pages 3, explainers 1 | Medium | Page |
| `/glossary/semantic-caching` | New | 820 | 99% | semantic caching (480, 10) | other sites 4, explainers 3, official pages 2 | Medium | Page |

### P3 AI cost management & FinOps: 1 pages, 15,430 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/ai-cost-management` | Merge/expand: `features/spend-attribution` | 15,430 | 62% | ai costs (1,000, 23) | pricing guides 7, forums 1, vendors 1 | Low-medium | Page |

### P3 LLM evaluation: 2 pages, 29,090 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/features/evaluations` | Merge/expand: `guides/your-first-model-trial` | 24,530 | 21% | deepeval (2,400, 26) | other sites 5, vendors 2, GitHub 1 | Low-medium | Page |
| `/glossary/evals` | New | 4,560 | 86% | evals definition (1,300, 1) | explainers 6, official pages 1, vendors 1 | Low-medium | Page |

### P3 LLM observability: 2 pages, 11,360 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/features/observability` | Merge/expand: `blog/llm-observability` | 9,900 | 34% | ai observability (1,000, 24) | other sites 5, explainers 2, vendors 2 | Low-medium | Page |
| `/glossary/llm-observability` | New | 1,460 | 0% | what is opentelemetry (1,000, 34) | explainers 4, other sites 4, vendors 1 | Low-medium | Page |

### P3 Model leaderboards & rankings: 1 pages, 63,860 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/models/rankings` | Merge/expand: `models` | 63,860 | 7% | llm leaderboard (9,900, 90) | — | Low (KD 69) | Page, long-term (KD 50+) |

### P3 Provider API docs: 14 pages, 147,390 searches/mo

| Page | Status | Searches/mo | KD ≤20 | Primary keyword (vol, KD) | Google today | Fit | Build as |
|---|---|---:|---:|---|---|---|---|
| `/providers/google` | Expand | 60,280 | 1% | gemini api (40,500, 56) | official pages 8, video 1, pricing guides 1 | Low (KD 58) | Section (official pages dominate) |
| `/providers/anthropic` | Expand | 25,880 | 7% | anthropic claude api (5,400, 55) | other sites 5, official pages 3, video 1 | Low-medium | Page |
| `/providers/xai` | Expand | 15,780 | 22% | grok api (9,900, 29) | official pages 3, other sites 3, GitHub 1 | Low-medium | Page |
| `/providers/openai` | Expand | 12,430 | 12% | openai responses api (1,600, 41) | official pages 4, other sites 3, forums 2 | Low-medium | Page |
| `/providers/aws-bedrock` | Expand | 6,860 | 74% | bedrock models (1,300, 11) | official pages 3, other sites 2, pricing guides 1 | Low-medium | Page |
| `/providers/deepseek` | Expand | 5,360 | 1% | deepseek-v4-flash api (1,000, 60) | official pages 4, video 2, vendors 1 | Low-medium | Page |
| `/providers` | Expand | 5,320 | 33% | nano banana api (1,300, 30) | other sites 5, official pages 2, video 2 | Low-medium | Page |
| `/providers/perplexity` | Expand | 5,130 | 0% | perplexity api (3,600, 49) | other sites 6, forums 1, vendors 1 | Low-medium | Page |
| `/providers/moonshot` | Expand | 3,570 | 0% | moonshot api (720, 34) | other sites 7, vendors 2, GitHub 1 | Low-medium | Page |
| `/providers/zai` | Expand | 2,340 | 0% | glm api (880, 68) | other sites 8, vendors 1, official pages 1 | Low-medium | Page, long-term (KD 50+) |
| `/providers/qwen` | Expand | 1,620 | 99% | qwen api (1,600, 18) | other sites 5, vendors 2, official pages 1 | Low-medium | Page |
| `/providers/minimax` | Expand | 1,360 | 4% | minimax api (1,300, 78) | other sites 5, pricing guides 4, vendors 1 | Low-medium | Page, long-term (KD 50+) |
| `/providers/mistral` | Expand | 1,090 | 0% | mistral api (880, 61) | official pages 8, vendors 1, other sites 1 | Low-medium | Section (official pages dominate) |
| `/providers/meta` | Expand | 370 | 86% | llama api (320, 13) | other sites 4, official pages 2, vendors 2 | Low-medium | Page |


---

## Files

| File | Contents |
|---|---|
| `data/nautili-gap/keyword-gap.csv` | 8,267 keywords, one row each. Columns: page set, topic, volume, KD, intent, CPC, year-on-year trend, competitor positions and best URL, Nautili position, Search Console impressions, and the live Google check where done. |
| `data/nautili-gap/pages-plan.csv` | 231 rows: 152 pages with 300+ searches a month, plus 79 smaller topics to cover inside a parent page. Columns: URL, priority, status (new or merge), fit, deduplicated volume, share at KD 20 or below, primary and secondary keywords, best competitor, Google check, build recommendation. |
| `data/nautili-gap/page-sets.csv` | The 21 page sets with demand, KD, open count, leading competitors and top keywords. Set names carry the same priority and letter as §5 (P1-A to P2-P; P3 sets unlettered). |
| `data/nautili-gap/clusters.csv` | Topic-level gap summary |
| `data/nautili-gap/architecture-matrix.csv` | Page types × 12 sites |
| `data/nautili-gap/competitor-top-pages.csv` | Top 100 pages by traffic for 12 domains, with page type |
| `data/nautili-gap/serp-checks.csv` | Top 10 Google results for 175 keywords, with the result type of each |
| `data/nautili-gap/search-footprint.csv` | Ranking keywords and traffic for each site |
| `data/raw3/` | Raw DataForSEO responses (gzipped) |

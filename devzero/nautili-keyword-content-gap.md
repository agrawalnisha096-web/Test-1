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
4. **The biggest open opportunity is AI coding tools.** Pricing and usage searches for Claude Code, Codex, Cursor and Copilot add up to 134,600 searches a month. 994 of these 1,099 keywords have no gateway competitor in the top 20. On top of that, coding-tool comparisons such as "cursor vs claude code" add 61,600 searches at a median KD of 9. Google shows pricing guides from small sites, not vendors, so these are winnable. They also fit Nautili's positioning exactly.
5. **The catalog is Nautili's biggest asset, and it's underused.** Model API pricing (141,400 searches) and model-vs-model comparisons (282,700 searches, median KD 10) belong on pages Nautili already has the data for.
   - OpenRouter has 3,764 comparison pages and Helicone 3,459.
   - Helicone's per-model cost pages earn 41% of its top-page traffic.
6. **Portkey's content is gone.** After the Palo Alto acquisition its sitemap lists 6 URLs. Its alternatives pages, error library (563 pages), integration pages and blog are dropping out of results. Portkey still ranks for 1,273 keywords for now.
   - Portkey ranks third for "openrouter alternatives" (1,000 searches, KD 0), and that position will open up.
   - Alternatives and vs searches total 17,400 at a median KD of 0.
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

Each set is a template plus a list of URLs. The figures cover every keyword mapped to the set (`page-sets.csv`). **Fit** is what Google showed in December.

### Priority 1: build first

#### A. AI coding tool pricing, usage and team plans: `/ai-coding/{tool}`, `/ai-coding/{tool}/pricing`
- **Demand:** 1,099 keywords, 134,600 searches. 59,700 of those searches are at KD 20 or below. 994 keywords have no gateway competitor in the top 20.
  - **By tool:** Claude Code 57,900 (37,800 at KD 20 or below), Copilot 30,000 (mostly high KD), Codex 25,800, Cursor 16,200, OpenCode 3,900.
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
- **Demand:** 82 keywords, 61,600 searches, median KD 9. 46 keywords have no gateway competitor in the top 20.
- **Top keywords:** cursor vs claude code 8,100 (KD 2), claude code vs codex 6,600 (KD 32), claude code vs cursor 5,400 (KD 6), codex vs claude 2,900, github copilot vs claude code 1,600 (KD 0), gemini cli vs claude code 1,300 (KD 2), claude code alternatives 1,300 (KD 2).
- **What Google shows:** comparison posts (builder.io, ksred, hackernoon, composio), Reddit and YouTube. No vendor holds these.
- **Fit:** high. Nautili can compare on cost per developer and on model choice, which the existing posts don't cover in depth.
- **Build:** 8 to 10 pairs. Start with Cursor vs Claude Code, Claude Code vs Codex, Copilot vs Claude Code, Gemini CLI vs Claude Code, Codex vs Cursor, and Claude Code alternatives.

#### C. Model API pricing and token cost: per-model pricing on the existing catalog, plus `/pricing/{provider}` hubs
- **Demand:** 427 keywords, 141,400 searches. 45,600 of those are at KD 20 or below.
  - **By provider:** Claude/Anthropic 54,200 (30,000 at KD 20 or below), OpenAI 58,100 (mostly KD 37–40), DeepSeek 7,300, Grok 4,300, Gemini 4,800.
- **Top keywords:** claude api pricing 8,100 (KD 1), claude api price 8,100 (KD 23), claude token cost 3,600 (KD 5), claude ai cost 3,600, deepseek api price 3,600 (KD 15), anthropic api pricing 2,900 (KD 8), claude cost per token 1,000, ai token cost 1,300, openai api pricing 12,100 (KD 38).
- **What Google shows:** pricing guides (aipricing.guru, pricepertoken, benchlm, mem0) and Reddit, with TrueFoundry's "Claude API pricing" post at #2. The official pricing page is usually in the top 3. CloudZero's blog takes 59 top-10 positions in this set.
- **Fit:** high. Nautili already holds list prices for 380 models and 93 providers.
- **Nautili today:** model pages carry prices, but there is no page per provider and nothing aimed at "pricing" searches.
- **Build:**
  - **Provider hubs:** `/pricing/anthropic`, `/pricing/openai`, `/pricing/google`, `/pricing/deepseek`, `/pricing/xai`, `/pricing/mistral`, each with a full price table, batch and cache discounts, prices across the providers that serve each model, and the price-change history.
  - **"Pricing" sections** on the top 50 model pages.

  Helicone's 1,125 cost pages and Bifrost's 2,027 calculator pages show the template works.

#### D. Competitor alternatives and vs pages: `/alternatives/{x}`, `/compare/{x}`
- **Demand:** 87 keywords, 17,400 searches, median KD 0.
  - **By competitor:** OpenAI API 4,800, OpenRouter 4,200, Langfuse/LangSmith 3,200, LiteLLM 1,900, Kong/Cloudflare/Vercel 1,500.
- **Top keywords:** openai api alternatives 2,400 (KD 0), openrouter alternatives 1,000 (KD 0), litellm alternatives 480 (KD 0), litellm vs openrouter 320 (KD 4), openrouter competitors 260 (KD 2), bifrost vs litellm 170 (KD 0).
- **What Google shows:** listicles in 7 to 9 of the top 10 (DigitalOcean, Braintrust, Merge, haimaker, mixroute), plus Reddit. Portkey ranks #3 for "openrouter alternatives", and its site is gone.
- **Nautili today:** `/compare/openrouter`, `/compare/portkey`, `/compare`.
- **Build:**
  - **Alternatives pages:** OpenRouter, LiteLLM, Portkey (after Palo Alto), Helicone, Requesty, Bifrost.
  - **Compare pages:** LiteLLM, Helicone, Requesty, TrueFoundry, Bifrost, Cloudflare, Vercel, Kong.
  - **Pages beyond gateways:** "OpenAI API alternatives" and "LiteLLM vs OpenRouter".

  Each page should carry a dated "last checked" note.

#### E. Calculators and price-comparison tools: `/tools/*`
- **Demand:** 33 keywords, 3,900 searches as tagged. Add "token calculator" (1,300), where every top-10 result is a tool.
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
- **Demand:** 134 keywords, 24,400 searches, median KD 18.
- **Top keywords:** claude code router 2,900 (KD 11), claude code api key 1,300, codex api key 1,300, openrouter for claude code 880 (KD 13), opencode config 880, cursor api key 590, opencode api key 590, claude code proxy 480 (KD 18).
- **What Google shows:** GitHub projects (claude-code-router), official docs, and OpenRouter's own pages for "claude code openrouter".
- **Who has these pages:** OpenRouter (248), LiteLLM (263) and Helicone (64). Nautili has 2.
- **Build:** one page per coding tool and SDK covering setup, environment variables, base URL, keys, routing profiles and budgets:
  - **Coding tools:** Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Cline, Roo Code, Kilo Code, Continue, Aider.
  - **SDKs and frameworks:** OpenAI SDK, Anthropic SDK, Vercel AI SDK, LangChain, LlamaIndex.

#### G. Category pillar pages: `/ai-gateway`, `/llm-gateway`, `/llm-router`, `/llm-proxy`, `/openai-compatible-api`
- **Demand:** 316 keywords, 26,800 searches. The head terms are hard; the long tail is easy.
- **Top keywords:** ai gateway 3,600 (KD 56), ai gateways 3,600, llm gateway 1,900 (KD 40), llm gateways 1,900 (KD 26), ai router 1,000, llm router 880, openai compatible api 480, llm proxy 390 (KD 14), what is an ai gateway 390, best ai gateway 140 (KD 2).
- **What Google shows:** vendor product pages (Vercel, Cloudflare, Kong, TrueFoundry, Portkey) and explainers (Microsoft, IBM), plus Gartner Peer Insights.
- **Build:** five pillar pages that define each term, show the architecture, compare build versus buy, and link to the feature pages. Plus a "Best AI gateways 2026" roundup that includes Nautili.

### Priority 2: next quarter

#### H. Model vs model: `/models/compare/{a}-vs-{b}`
- **Demand:** 485 keywords, 282,700 searches, median KD 10.
  - **By pair:** ChatGPT vs Claude 133,400, Claude model vs Claude model 53,200, Grok vs others 24,900, Perplexity vs others 14,600, Gemini vs others 8,100.
- **What Google shows:** listicles, Reddit and Substack. OpenRouter ranks in 65 top-10 positions and nexos.ai in 59.
- **Fit:** medium. ChatGPT vs Claude is mostly consumer intent. API model pairs (Opus vs Sonnet 8,100, KD 5–9; Opus 5 vs Opus 4.8; Sonnet vs Haiku) fit well.
- **Build:** a generated template showing price, context window, speed and benchmarks side by side, and the cost of 1M requests. Start with 50 API pairs, and add editorial copy to the top 10.

#### I. Provider API-key guides: `/guides/api-keys/{provider}`
- **Demand:** 200 keywords, 252,200 searches.
  - **By provider:** Gemini 102,700 (hard), OpenAI 62,800 (hard), Claude/Anthropic 57,800 (30,300 at KD 20 or below), DeepSeek 3,900 (KD 15).
- **What Google shows:** official docs hold the top 3. Below them are YouTube, Reddit and blog guides. Bifrost's API-key guides are among its top-earning pages.
- **Fit:** medium. These readers are developers starting to bring their own keys; end each guide with "use this key across tools with budgets".
- **Build:** guides for Anthropic, OpenAI, Gemini, DeepSeek, xAI, Groq, Mistral and OpenRouter.

#### J. Provider status and uptime: `/status/{provider}`
- **Demand:** 56 keywords, 70,100 searches. 48,300 of those are at KD 20 or below.
- **Top keywords:** chatgpt status 18,100 (KD 16), anthropic status 8,100, claude ai status 3,600, claude uptime 1,900 (KD 8), is deepseek down 1,900 (KD 7).
- **What Google shows:** status-page services (status.openai.com, Downdetector, isdown, UptimeRobot). Bifrost's `/provider-status/openai` is its single biggest page.
- **Fit:** good if the pages show Nautili's own health and failover data. Without that data the pages won't compete.

#### K. Self-hosted and private AI: `/self-hosted`, `/private-llm`
- **Demand:** 202 keywords, 44,500 searches, median KD 12. 191 keywords have no gateway competitor in the top 20.
- **Top keywords:** self hosted ai 4,400 (KD 18), private llm 3,600 (KD 10), self-hosted llm 3,600 (KD 2), private ai platform 3,600 (KD 15), on premise ai 3,600 (KD 0), on-premise llm 2,900 (KD 3).
- **What Google shows:** mixed. Hardware vendors (Supermicro, Dell) for the "server" searches, onprem.ai, Reddit and GitHub.
- **Fit:** high for "self-hosted / private LLM gateway" pages. Leave the hardware searches alone.
- **Build:** a self-hosted landing page (Helm, Docker Compose, air-gapped, own GPUs, no prompt retention) and a "private LLM" explainer.

#### L. Runtime governance, guardrails and shadow AI: `/ai-governance`, `/shadow-ai`, `/features/guardrails`
- **Demand:** 241 keywords, 59,500 searches, median KD 18.
- **Top keywords:** ai governance 6,600 (KD 36), shadow ai 4,400 (KD 27), what is shadow ai 2,900, guardrails ai 1,600, ai governance platforms 1,000, ai compliance 880 (KD 14), ai security platforms 720 (KD 11).
- **What Google shows:** explainers (IBM, Palo Alto, Vanta), plus listicles for the "platforms" searches.
- **Build:** a shadow-AI page tied to Harness, a runtime-governance page, a guardrails feature page, and glossary entries for PII redaction and prompt injection.

#### M. Competitor pricing explainers: `/compare/{x}/pricing`
- **Demand:** 64 keywords, 15,700 searches.
- **Top keywords:** openrouter pricing 1,600 (KD 28), openrouter free 1,300 (KD 14), openrouter credits 480, openrouter costs 390 (KD 6), langsmith pricing 390.
- **What Google shows:** OpenRouter's own pages, plus costgoat and Reddit.
- **Build:** "OpenRouter pricing explained" with the fee calculator. Add LiteLLM Enterprise pricing and Helicone pricing pages.

#### N. MCP and agent gateway: `/features/mcp`, glossary entries
- **Demand:** 211 keywords, 28,800 searches.
- **Top keywords:** mcp connector 3,600 (KD 9), mcp vs api 2,900 (KD 8), mcp gateway 2,400 (KD 21), agent gateway 1,600, mcp authentication 590.
- **Who leads:** TrueFoundry, with 20 top-10 positions.
- **Fit:** needs a product decision first. Build only if Nautili supports MCP or has it on a dated roadmap. Explainer pages such as "MCP vs API" can be written either way.

#### O. Rate-limit and error pages: `/errors/{provider}/{error}`
- **Demand:** 28 keywords, 5,100 searches, median KD 8.5.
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
| Month 1 | Fixes in §6. `/ai-coding` hub plus Claude Code, Codex and Cursor pages. 6 alternatives pages. Fee and token calculators. | ≈ 77k |
| Month 2 | 6 coding-tool comparison pages. Provider pricing hubs (Anthropic, OpenAI, Google, DeepSeek). Pricing block on the model template. 5 category pillar pages. 8 compare pages. | ≈ 85k |
| Month 3 | 10 integration pages. Self-hosted and private-LLM pages. Shadow AI and governance pages. First 20 glossary entries. First 50 model-vs-model pages (Claude-family and other API pairs first). | ≈ 120k |
| Next quarter | API-key guides, error pages, status pages (with data), rankings, remaining glossary entries, customer stories, changelog, AI coding spend report | — |

"Searches addressed" is the monthly search volume of the keywords mapped to each set at KD 20 or below. It shows the size of the opportunity, not a traffic forecast.

---

## Files

| File | Contents |
|---|---|
| `data/nautili-gap/keyword-gap.csv` | 8,267 keywords, one row each. Columns: page set, topic, volume, KD, intent, CPC, year-on-year trend, competitor positions and best URL, Nautili position, Search Console impressions, and the live Google check where done. |
| `data/nautili-gap/page-sets.csv` | The 21 page sets with demand, KD, open count, leading competitors and top keywords. Set names carry the same priority and letter as §5 (P1-A to P2-P; P3 sets unlettered). |
| `data/nautili-gap/clusters.csv` | Topic-level gap summary |
| `data/nautili-gap/architecture-matrix.csv` | Page types × 12 sites |
| `data/nautili-gap/competitor-top-pages.csv` | Top 100 pages by traffic for 12 domains, with page type |
| `data/nautili-gap/serp-checks.csv` | Top 10 Google results for 175 keywords, with the result type of each |
| `data/nautili-gap/search-footprint.csv` | Ranking keywords and traffic for each site |
| `data/raw3/` | Raw DataForSEO responses (gzipped) |

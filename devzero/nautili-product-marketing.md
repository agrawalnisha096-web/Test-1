# Nautili: product marketing review

*December 2026. Sources: a crawl of all 721 nautili.ai URLs; the homepages, pricing pages and sitemaps of 20 competitors (fetched 1 Dec 2026); US search volumes and live Google results from DataForSEO; and the nautili.ai Search Console export.*

---

## Summary

1. **The category is consolidating, and the vendors that remain all sound alike.**
   - Portkey's homepage now reads *"Portkey is now Prisma AIRS AI Gateway"*, and its pricing page redirects to Palo Alto Networks.
   - OpenRouter's enterprise page is headed *"Your inference control plane"*. Palo Alto says *"The AI Control Plane for the Enterprise"*. Cloudflare says *"An intelligent control plane for your AI applications"*.
   - Nautili's *"Inference, under control"* sits in the middle of that cluster, and nothing on the page sets it apart.
2. **Nautili sells eight features with equal weight to three audiences.** Every competitor lists routing, fallbacks, budgets, observability and guardrails, so a list of features is not a position. Nautili's real differentiators are on the site but buried:
   - **One view of seat spend and API spend.** It covers Cursor seats, Claude Code subscriptions and API tokens, with provider-attested and gateway-reported figures shown separately.
   - **Model trials on your own traffic,** so you can prove a cheaper model is good enough before you switch.
   - **A desktop and terminal client (Harness)** that sends people's AI use through the same controls as applications.
   - **Routing to your own GPUs,** which comes from DevZero.
3. **The buyer with budget and urgency is the engineering leader whose AI coding bill is growing.**
   - Coding agents are the fastest-growing AI cost in engineering organisations, and the gateway vendors have noticed. LiteLLM leads with *"AT&T cut coding costs by 56%"*. Portkey has `/for/claude-code`, Requesty has eight `/agents/*` pages, and Vercel has a coding-agents section in its gateway docs (Aider, Amp, Claude Code, Cline and more).
   - The window to own the topic is still open, but closing.
4. **Proof is the biggest gap, ahead of messaging.**
   - **Customers:** one named customer quote, and no numbers.
   - **Compliance:** "available on request", with no SOC 2 statement.
   - **Performance:** no latency or overhead figure. Bifrost and LiteLLM both lead with one.
   - **Release history and uptime:** no changelog and no status page.
   - **MCP:** mentioned on 1 of 91 product and docs pages, while every serious competitor sells an MCP gateway ("mcp gateway" has 2,400 US searches a month).
5. **The site is missing the page types that competitors use to win search and AI answers.** These include:
   - solution and use-case pages
   - pages per coding tool
   - "alternatives" and migration pages
   - calculators
   - original data reports
   - customer stories
   - a trust centre

   Nautili has 2 compare pages and 1 integration page. Non-brand search sent it **17 clicks in 5 weeks**.

---

## 1. The market

### Three product categories are converging

| Category | Who | What they sell | Where they're heading |
|---|---|---|---|
| **AI gateways** | OpenRouter, Requesty, LiteLLM, Bifrost (Maxim), TrueFoundry, Helicone, LLMGateway.io, Cloudflare, Vercel, Kong | One API for many models, with routing, failover, keys and logs | Upward into governance, spend and MCP: *"Know where every dollar goes"* (OpenRouter Enterprise), *"See where the money goes, then cap it"* (Requesty) |
| **AI security and governance** | Palo Alto (Prisma AIRS, formerly Portkey), Kong, nexos.ai | Policy, guardrails, discovery of unapproved AI use, audit | Buying gateways to sit in the request path |
| **AI FinOps** | CloudZero (*"The AI ROI Company"*), Revenium (*"AI Economic Control System"*), Vantage, Ascerta (formerly Pay-i) | Cost allocation and ROI for finance, from billing data | Moving closer to the request path; Revenium claims "transaction-level attribution" |

Nautili is one of the few products that is **in the request path and also does attribution down to the person**, which is the gap between gateways and FinOps tools. That is its natural position.

### Pricing: Nautili is cheaper than the marketplaces, not the cheapest overall

| Vendor | Model | BYOK |
|---|---|---|
| **Nautili** | 4% platform fee on inference | Free up to $50K/month, then 4% |
| OpenRouter | 5.5% (Standard), 8% (Business) | $25K/month free on Standard and Business |
| Requesty | 5% on credit top-ups | Yes |
| Cloudflare | 5% on Unified Billing credits; the gateway itself is free | Yes |
| Vercel | No markup on tokens | No markup |
| TrueFoundry | Charges for the gateway, never marks up tokens; free for 30k requests/month | Yes |
| LiteLLM, Bifrost, Helicone, LLMGateway.io | Open source, with paid enterprise tiers | Yes |

**What this means for the message:** "cheaper than OpenRouter" holds, and the $50K BYOK allowance is twice OpenRouter's. But Vercel and the open-source tools beat Nautili on price, so price cannot be the headline. The value story is the saving the product produces (routing and model trials), with the fee as a supporting point.

### How buyers search (US, monthly)

| What buyers type | Volume | What Google shows today | Fit for Nautili |
|---|---:|---|---|
| ai gateway / llm gateway / mcp gateway | 2,900 / 1,900 / 2,400 | Definitions ("What is an AI gateway") and vendor pages | Category terms; needs a definition page |
| claude code usage / cursor usage | 4,400 / 4,400 | Individuals checking their plan limits | Partial: a team-usage guide can rank, but most searchers are individuals |
| claude code team plan / enterprise / for teams | 720 / 720 / 170 | Plan comparisons, Reddit buying threads | **Strong:** the buyer is choosing a plan and needs controls |
| cursor enterprise / cursor team plan | 480 / 320 | Plan pages | Strong, same reason |
| shadow ai | 3,600 (CPC $39) | Security explainers | Good: the answer is "give people a sanctioned path", which is Harness plus the gateway |
| ai governance platform | 1,000 (CPC $131) | Listicles that split "program" governance from "runtime" governance | Good, positioned as runtime governance |
| llm evaluation / model evaluation | 1,000 / 480 | Eval tools (Langfuse, Maxim) | Medium: Nautili's trials are evaluation for cost decisions |
| token calculator | 1,300 | Token counters | Tool page |
| openrouter / litellm alternative | 880 / 390 | Vendor listicles; Nautili is absent | Strong |
| ai spend management / ai cost management / ai finops | 90 / 90 / 170 (CPC $50–65) | FinOps vendors | Small but expensive. **Buyers say "usage", "governance" and "control", not "spend attribution".** |

Nautili's own feature page is titled "AI spend management and cost attribution", which targets phrases with almost no searches. People search for **usage, budgets per developer, team plans, governance and "shadow AI"**.

---

## 2. Competitor positioning

| Competitor | Headline | Main buyer | Wedge | Proof on the page |
|---|---|---|---|---|
| **OpenRouter** | "The future is multi-model" / Enterprise: "Your inference control plane" | Developers; now also finance, security and procurement | 600+ models, one contract, day-0 models | Volume, "Teams that build on OpenRouter" |
| **Prisma AIRS (Portkey)** | "The AI Control Plane for the Enterprise" | CISO | Security: runtime security, identity, coding assistants | Palo Alto brand, Fortune 500 logos |
| **LiteLLM** | "The AI Gateway for platform teams" | Platform team | Open source, self-host and air-gapped, "your keys, your infra, your audit trail" | AT&T 56% coding-cost cut, "sub-millisecond overhead", 1,892 models |
| **Bifrost (Maxim)** | "The Fastest Enterprise AI Gateway" | Platform team | Performance: "50x faster than LiteLLM" | P99, memory and throughput benchmarks; 14-day trial |
| **Requesty** | "The AI Gateway for Production" | Platform team plus procurement in the EU | EU residency, zero data retention, "built to survive procurement" | ZoomInfo (1,300+ engineers), anwalt.de; SOC 2 Type I; weekly public data |
| **TrueFoundry** | "AI Gateway: Built-in Governance & Monitoring for Enterprises" | Enterprise platform and CXO | Gateway plus serving self-hosted models | 99.99%, 10B+ requests, 30% cost reduction, 19 case studies |
| **Kong** | "Govern all AI traffic. Do it with one gateway." | Existing API-gateway buyers | APIs, LLMs and agents on one platform | 7 years as a Gartner Leader |
| **Cloudflare / Vercel** | "Intelligent control plane" / "The AI Gateway for developers" | Their existing developers | Bundled with the platform; no markup (Vercel) | Platform scale |
| **Not Diamond** | "Model routing for coding agents" | Engineering teams | Routing that predicts the best model per task; a savings calculator | Savings estimate |
| **Revenium / CloudZero** | "Track AI costs. Control agent spending. Prove ROI." / "Every AI dollar. Every outcome." | CFO, FinOps | ROI and allocation for finance | Board-ready reporting |
| **Nautili** | "Inference, under control." | Platform teams, engineering leaders, B2C teams | Unclear: eight equal features | One named quote (Codilas); "100% of responses carry a request ID" |

**The open position:** no one says *"we tell an engineering leader what each developer's AI costs, across seats and API, and cut it without losing quality."*
- Gateways talk about access and reliability.
- FinOps tools talk to finance after the money is spent.
- Not Diamond does routing only and sits behind someone else's gateway.

### How each competitor wins search

| Engine | Who uses it | Scale | Nautili today |
|---|---|---:|---|
| Model-vs-model and per-model cost pages | Helicone (3,460 comparisons, 1,125 cost pages), Requesty (2,900 model pages), OpenRouter | Thousands | 557 catalog pages, mostly under 200 words |
| Original public data | Requesty `/data/weekly/*`, `/rankings/latency` (CSV/JSON); Helicone `/stats` | Hundreds | None |
| Error library | Portkey: 563 LLM API error pages | 563 | None |
| Glossary | TrueFoundry 182, LLMGateway 17 | | None |
| Alternatives and migration | Bifrost `/alternatives/*`; Portkey `/alternatives/*` and `/buyers-guide/*`; LLMGateway `/migration/*` (LiteLLM, OpenRouter, Portkey, Vercel, Copilot) | 5–10 each | 2 compare pages |
| Pages per coding agent or tool | Requesty `/agents/*` (8), Portkey `/for/claude-code`, Vercel gateway docs (coding-agents section), Helicone 49 integration pages | | 1 (Claude Code) |
| Solution and role pages | TrueFoundry `/solutions/*` (25, including "VP of Platform", "CISOs"), Portkey `/for/*`, LLMGateway `/use-cases/*` | 10–25 | None |
| Case studies | TrueFoundry 19, Requesty 8, Portkey 8, nexos 8 | | None |
| Changelog and status | Langfuse 185, LLMGateway 128, Helicone 62 | | None |

---

## 3. Nautili's messaging today

**What works**
- The two-line change (base URL and key) is shown in code. It is the clearest "how hard is this" answer in the category.
- The spend-attribution page is the best page on the site. It explains how a request gets its owner, how provider-attested spend differs from gateway-reported spend, and how seat estimates work. No competitor explains attribution this concretely.
- The pricing page is specific: a plan table, the BYOK allowance, a credits programme, and answers on fallback billing and region pinning.
- The 13 guides are practical and long (1,500–5,500 words).

**What's holding it back**

| Issue | Where | Effect |
|---|---|---|
| The headline and subhead are generic: "one place to route, monitor, evaluate, and govern every model, agent, and person using AI" | Home, About | Indistinguishable from OpenRouter, Prisma, Cloudflare and Kong |
| Eight features shown as equals; three audiences in one block | Home | The visitor has to work out why it matters to them |
| Differentiators buried: seat and API spend together, trials on your own traffic, Harness, own GPUs, $50K BYOK | Feature and pricing pages | The things only Nautili does are below the fold or a click away |
| Harness is described as a "human interface to the same infrastructure" | `/harness` | It never says what problem it solves (unapproved AI tools, a sanctioned AI workspace for staff) |
| Proof: one named quote, no numbers, no case studies | Site-wide | Low trust for a new brand with no search presence |
| Compliance: "Available on request" for every item | `/security` | Fails a first-pass security review; Requesty lists SOC 2, GDPR, ZDR and EU residency up front |
| No performance claim | Site-wide | Platform teams compare overhead first (LiteLLM, Bifrost, Requesty) |
| MCP is barely mentioned | Site-wide | Shut out of "mcp gateway" (2,400/month) and agent-gateway evaluations |
| The compare pages don't reflect the market | `/compare/openrouter` has no mention of Stripe; `/compare/portkey` mentions Palo Alto once | Misses the "after the acquisition" angle buyers are searching for |
| The brand link to DevZero is a footer line | Site-wide | DevZero's customers, SOC 2 history and 526 referring domains don't transfer |

---

## 4. Recommended positioning

**Category (what we are, for search and AI answers):** AI gateway, and LLM gateway in developer contexts.

**Positioning (why us):** *the AI gateway that shows engineering leaders what each team and developer spends on AI, across coding tools and APIs, and lowers it without lowering quality.*

**Primary buyer:** VP Engineering or CTO at a 50–2,000-engineer company where Claude Code, Cursor and Codex are in use and the bill is rising.
**Implementer:** the platform team, who need self-hosting, BYOK, failover and no data retention.
**Secondary:** product teams shipping AI features who attribute cost per feature (today's "B2C / self-serve" block).

**Four message pillars** (the eight features map into these):

| Pillar | Claim | Features behind it | Proof needed |
|---|---|---|---|
| **See** | Every AI dollar has an owner: person, team, tool, service, seat or API | Attribution, seat estimates, provider-attested vs gateway-reported | A screenshot of a real spend screen; one customer number |
| **Control** | Budgets and model access per team and developer, enforced before the request runs | Budgets, ceilings, access rules, keys and scopes, guardrails | A "rolled out to N engineers in X days" story |
| **Cut** | Move work to cheaper models, and prove on your own traffic that quality holds | Routing profiles, Auto Mode, trials, experiments, caching | "% of spend moved / $ saved per developer" from 2–3 customers |
| **Own** | Runs in your network, on your keys and GPUs; prompts are not retained | Self-host (Helm/Compose), BYOK, own GPUs, region pinning | SOC 2 status, a latency overhead figure, a data-flow diagram |

**Homepage headline options (to test):**
- "Know what your AI costs. Per developer, per team, per tool."
- "AI spend, owned and under control."
- "Every AI request, attributed, governed and routed to the cheapest model that works."

**Messages to stop leading with:**
- "control plane" (owned by OpenRouter, Palo Alto and Cloudflare)
- "500+ models" (table stakes; OpenRouter and Requesty have 600+, and LiteLLM claims 1,892)
- "4 decisions on every request"

---

## 5. Revamps to existing pages

| Page | What changes | What goes in |
|---|---|---|
| **Home `/`** | New hero and structure built around the four pillars and the primary buyer | **Hero:** the positioning line, plus "Change two lines. Keep your tools." with the code block. **Proof bar:** logos plus 1–2 numbers. **"Where AI spend hides" strip:** Claude Code, Cursor and Codex seats; API keys; agent traffic. **Four pillars,** each with a product screenshot. **Role switcher:** Engineering leaders, Platform teams, Product teams, each linking to its solution page. **Deployment:** hosted, dedicated, self-hosted. **Customer story. Pricing teaser:** "4% or free BYOK to $50K/month". FAQ. |
| **`/features/spend-attribution`** | Retitle around buyer language; keep the depth | **Title:** "AI usage and cost tracking per developer and team". Add "Claude Code, Cursor and Codex in one report", the spend screen, a sample monthly report, and how the figures reconcile with provider invoices. Use "chargeback"/"showback" language for finance readers. |
| **`/how-it-works`** | Becomes the architecture page for the platform team | A request-lifecycle diagram (connect → attribute → govern → route → observe), what is stored and what isn't, **overhead per request in ms**, failure behaviour (what happens if Nautili is down), and deployment topologies. |
| **`/harness`** | Reframe as the answer to unapproved AI tools | **Lead:** "Give everyone a sanctioned AI workspace". Model choice, the company's budgets and guardrails apply automatically, and nothing leaves through personal accounts. Link to a new shadow-AI page. Desktop and terminal sections stay below. |
| **`/security` → Trust Center** | Replace "available on request" with stated facts | SOC 2 status (inherited from DevZero if that applies; Type I/II dates), sub-processors, data retention table, ZDR provider list, region pinning, encryption, SSO/SCIM, audit log, pen-test summary, DPA download, security contact. Add a "Questions security reviews ask" section in the style of LiteLLM's. |
| **`/pricing/inference`** | Add a calculator and the comparison | Fee calculator (spend × fee vs OpenRouter 5.5%/8%, Requesty 5%, Cloudflare 5%), a BYOK-allowance explainer, "what your $25K in credits covers", and a savings estimate ("typical routing saves X%") once customer data exists. |
| **`/integrations`** | Hub with one card per tool, each linking to its own page | Group into Coding agents, SDKs, Frameworks and Providers; show the setup line on each card; note what Nautili adds for each tool. |
| **`/compare/openrouter`, `/compare/portkey`** | Bring up to date and add migration steps | OpenRouter after Stripe; Portkey now part of Prisma AIRS and sold as a security product. Add "what changes for existing customers", a migration checklist, a fee table with current tiers (5.5%/8%), and a dated "last checked" note. |
| **`/compare`** | Turn into a buyer's guide | "How to choose an AI gateway": a criteria matrix (self-host, BYOK, attribution depth, coding-tool support, evals, MCP, pricing model) covering 10 vendors, Nautili included and assessed honestly. Competitors use this format for their category pages. |
| **`/models/*`, `/providers/*`** | From stub to useful page | Price per 1M tokens across every provider that serves the model, context window, cheaper alternatives of similar quality, a one-line routing snippet, and live latency/uptime once there is traffic. Plus model-vs-model pages for the top 50 pairs (see §6). |
| **`/about-us`** | Use DevZero as a trust asset | DevZero's history, investors, customer count and team. "Built by the team that cut Kubernetes and GPU costs for N companies" ties the inference-cost story to DevZero. |
| **devzero.io `/inference`, `/pricing/inference`** | Stop competing with Nautili | 301 to nautili.ai, plus a "Nautili by DevZero" module on the DevZero homepage. (Already in the SEO plan; this is also a positioning decision.) |

---

## 6. New pages

**Priority key:**
- **P1** = this quarter: it supports the positioning or answers a buyer question that is being searched now.
- **P2** = next quarter.
- **P3** = once there is product data or a product decision.

### Solutions (by buyer and by tool)

| Page | URL | Why | What goes in | Priority |
|---|---|---|---|---|
| For engineering leaders | `/solutions/engineering-leaders` | The primary buyer has no page | Per-developer AI cost, team budgets, sample monthly report, rollout plan, ROI estimate | P1 |
| For platform teams | `/solutions/platform-teams` | LiteLLM and TrueFoundry own this buyer | Self-host, BYOK, failover, overhead, SSO, audit, Helm in 10 minutes | P1 |
| For product teams | `/solutions/ai-product-teams` | Today's "B2C" block | Cost per feature and per customer, failover for customer traffic, evals before model swaps | P2 |
| For finance and FinOps | `/solutions/finance` | FinOps tools reach this reader; Nautili already has the data | Chargeback/showback by team, provider-reconciled figures, CSV/API export, budgets as policy | P2 |
| Claude Code for teams | `/ai-coding/claude-code` (move `/integrations/claude-code` here and 301 the old URL) | 720 searches for "claude code team plan" and 720 for "enterprise"; Portkey and Requesty have pages | Team/Enterprise plan versus API through Nautili, per-developer budgets, model routing for Claude Code, setup | P1 |
| Cursor for teams | `/ai-coding/cursor` | "cursor enterprise" 480, "cursor team plan" 320 | Seat versus usage-based cost, attribution, BYOK setup | P1 |
| Codex for teams | `/ai-coding/codex` | "codex enterprise" 260; codex pricing 8,100 | Same template | P1 |
| Gemini CLI, Copilot, Continue, Cline, Windsurf | `/ai-coding/*` | Requesty has 8 such pages; Vercel documents them in its gateway docs | Same template; only for tools that allow a custom endpoint | P2 |
| AI coding cost hub | `/ai-coding` | Ties the coding-agent cluster together (≈101k searches/month across tool pricing terms) | Cost per developer by tool, a comparison table, links to tool pages and blog posts | P1 |

### Features (one page per pillar feature, each matched to search terms)

| Page | URL | Why | Priority |
|---|---|---|---|
| Budgets and limits | `/features/budgets` | Every competitor lists budgets; Nautili's are per person, key and workspace | P1 |
| Routing and Auto Mode | `/features/routing` | "llm router" 720, "model routing" 320 | P1 |
| Model trials and evaluations | `/features/evaluations` | "llm evaluation" 1,000; the "Cut" proof | P1 |
| Failover and model health | `/features/failover` | Reliability is a top-3 buying criterion on every competitor's homepage | P2 |
| Guardrails (PII and secrets) | `/features/guardrails` | "ai guardrails" 1,000 | P2 |
| Self-hosted gateway | `/features/self-hosted` | "on prem llm" 2,900 (KD 1), "self hosted ai gateway" | P1 |
| Bring your own GPUs | `/features/own-gpus` | The DevZero-only angle; links into DevZero's GPU content | P2 |
| MCP gateway | `/features/mcp` | "mcp gateway" 2,400; every major competitor has one. **Only if the product supports MCP, or it is on the roadmap with a date.** | P3 (product decision) |

### Category, alternatives and migration

| Page | URL | Why | Priority |
|---|---|---|---|
| What is an AI gateway | `/ai-gateway` | "ai gateway" 2,900 + "llm gateway" 1,900; the results are definition pages | P1 |
| Best AI gateways 2026 | `/blog/best-ai-gateways` | Listicles decide which vendors get named in search and AI answers, and Nautili is in none | P1 |
| OpenRouter alternatives | `/alternatives/openrouter` | 880/month, growing; Stripe acquisition | P1 |
| LiteLLM alternatives | `/alternatives/litellm` | 390/month; "litellm enterprise" 140 at a $54 CPC | P1 |
| Portkey alternatives (after Palo Alto) | `/alternatives/portkey` | Buyers who don't want a security-vendor product | P1 |
| Compare: LiteLLM, Helicone, Requesty, TrueFoundry, Bifrost, Cloudflare, Vercel, Kong | `/compare/*` | 8 pages using the existing compare template | P2 |
| Migrate from OpenRouter, LiteLLM, Portkey | `/migrate/*` | LLMGateway runs this playbook; Nautili's compare pages already contain the steps | P2 |
| Shadow AI | `/shadow-ai` | 3,600/month at a $39 CPC; the answer is Harness plus the gateway | P2 |
| AI governance (runtime) | `/ai-governance` | "ai governance platform" 1,000 at a $131 CPC; position Nautili as runtime governance, not a compliance program | P2 |

### Tools and data

| Page | URL | Why | Priority |
|---|---|---|---|
| AI gateway fee calculator | `/tools/gateway-fee-calculator` | Already built inside the OpenRouter compare page; make it a standalone page | P1 |
| LLM price calculator / token calculator | `/tools/llm-cost-calculator` | "token calculator" 1,300; the catalog already has the prices | P1 |
| AI coding spend report | `/reports/ai-coding-spend` | Original data is what Requesty and Helicone use for links and citations; Nautili can publish per-developer spend and model mix from anonymised traffic | P2 (needs data) |
| Model leaderboard: price, latency, uptime | `/models/leaderboard` | Requesty `/rankings`, Helicone `/stats`; feeds the catalog pages | P3 (needs traffic) |
| Model-vs-model pages, top 50 pairs | `/models/compare/*` | Helicone has 3,460; "haiku vs sonnet" 1,000, "fable vs opus" 1,000 (KD 0) | P2 |
| LLM API error library | `/errors/*` | Portkey's 563 pages; useful to developers in the moment of failure, which is when failover sells itself | P3 |
| Glossary | `/glossary/*` | TrueFoundry has 182 entries; feeds AI answers | P3 |

### Trust and proof

| Page | URL | Why | Priority |
|---|---|---|---|
| Customer stories, 3 to start | `/customers/*` | Every competitor has 8–19; Nautili has one quote | P1 |
| Trust Center | `/trust` | See the revamp above | P1 |
| Changelog | `/changelog` | Shows the product is moving; Langfuse, LLMGateway and Helicone publish weekly | P2 |
| Status page | `status.nautili.ai` | Expected for anything in the request path | P2 |
| Benchmarks | `/benchmarks` | Overhead and latency under load; Bifrost and LiteLLM lead with these | P2 |

---

## 7. Sequencing

| When | Messaging | Pages | Proof |
|---|---|---|---|
| **Weeks 1–4** | Agree the positioning line and four pillars; rewrite the home hero, spend-attribution page and Harness page | `/ai-gateway`, `/ai-coding` hub plus Claude Code, Cursor and Codex pages, OpenRouter/LiteLLM/Portkey alternatives, fee calculator | Collect numbers from Codilas and Opsee; write the SOC 2 and data-handling facts into `/trust` |
| **Weeks 5–8** | New homepage; solution pages for engineering leaders and platform teams; pricing calculator | Feature pages (budgets, routing, evaluations, self-hosted), LLM cost calculator, "Best AI gateways 2026" | First 2–3 customer stories; overhead benchmark |
| **Weeks 9–12** | Updated compare pages; finance and product-team pages | 8 compare pages, migration guides, shadow AI, AI governance, model-vs-model pages | Changelog, status page, first AI coding spend report |

**Decisions needed from DevZero/Nautili before starting:**
1. **Confirm the primary buyer.** This plan assumes the engineering leader with an AI coding bill.
2. **SOC 2:** can Nautili state DevZero's SOC 2, or does it need its own report?
3. **MCP:** is it supported, or on the roadmap?
4. **Customers:** which ones can be named, and with what numbers?
5. **devzero.io inference pages:** confirm they will be retired in favour of nautili.ai.

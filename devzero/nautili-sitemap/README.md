# nautili.ai sitemap rebuild

The live sitemap (`/sitemap-index.xml` → `pages.xml`, `blog.xml`, `catalog.xml`) lists **721 URLs**.
After cleanup the proposed sitemap lists **639 URLs** in four files. Of those, 382 are thin catalog pages to enrich.
The full keep/remove decision for every URL is in `../data/nautili-sitemap/url-decisions.csv`.

## What is redundant today

| Problem | URLs | Fix |
|---|---|---|
| Blog posts that are also live on devzero.io (Kubernetes / GPU / cloud-cost topics) | 39 | Remove from Nautili, 301 to the devzero.io copy |
| Blog category archives (`/blog/category/GPU` etc.). Each one also answers in lowercase, so it exists twice, and they will be empty once the posts above move | 6 (×2) | 301 to `/blog` |
| Model version/preview variants (`gpt-4o-2024-08-06`, `gemini-2.5-pro-preview`, `deepseek-r1-0528`…) | 20 | Out of sitemap, canonical → main model page |
| Single-endpoint API reference stubs, under 250 words | 13 | Out of sitemap, stay live under `/docs/api-reference` |
| Form and legal pages: `/book-a-meeting`, `/careers/talent-pool`, `/privacy-policy`, `/terms-and-conditions` | 4 | Out of sitemap; noindex on the two form pages |
| `changefreq` and `priority` on every URL; `lastmod` on only 16 of 91 pages; blog `lastmod` is one batch date | – | Drop `changefreq`/`priority` (Google ignores them). Only emit `lastmod` from a real published/updated date |
| `robots.txt`: two identical rule groups (`*` plus a list of AI bots), and `/studio`, which 404s (left over from DevZero) | – | One `*` group. AI bots already fall under it |

Not redundant, but needs work:
- `/models` returns 4 words of server HTML. The model list is built in the browser, so crawlers see no links to the 495 model pages. Render it server-side.
- 382 model and provider pages have under 200 words of unique text. They stay in the sitemap but need more on the template: price table, context window, which providers serve the model, fallback suggestions and an FAQ.
- `www.nautili.dev` and `www.nautir.ai` serve full copies of the site with a canonical to nautili.ai. Replace those copies with a 301 at the domain level.
- No sitemap is submitted in Search Console. Submit `https://www.nautili.ai/sitemap-index.xml` once deployed.

Two removed URLs had impressions in the last 5 weeks. `/blog/aws-azure-google-price-comparison` had 554 and keeps them through its 301 to devzero.io. `/models/google/gemini-3.1-flash-lite-preview` had 111 and passes them through its canonical.

Check before shipping: some dated model slugs are separate releases with their own price, not aliases. For example, `deepseek-r1-0528`, `mistral-large-2512` and `kimi-k2-0905` may differ from their base page. If a dated page has its own price or benchmark data, keep it in `catalog.xml` and give it a self-canonical.

## New structure

```
/sitemap-index.xml
  /pages.xml     20   home, product, compare, integrations, pricing, company, open roles
  /content.xml   21   /blog + 7 Nautili posts + 13 guides   (lastmod from article dates)
  /docs.xml      40   docs, minus API stubs
  /catalog.xml  558   475 model pages (one per model) + 82 providers
```

Content is split from the catalog so Search Console reports indexing for each file separately. You can then see whether the posts and guides get indexed without the 558 catalog pages drowning them out.

## Files

- `build_sitemap.py`: classifies the crawl and writes `out/` and the decisions CSV. Run it with `python3 build_sitemap.py`.
- `out/`: the static sitemaps and `robots.txt` as they should look today (reference / one-off upload).
- `nextjs/`: drop-in code for the Next.js App Router site, so the sitemap stays correct as content changes:
  - `lib/sitemap.ts`: holds the rules (exclusions, moved posts, variant filter, real `lastmod`). Wire its imports to the site's existing content loaders.
  - `app/sitemap-index.xml/route.ts` and `app/[sitemap]/route.ts`: serve the same root-level URLs as today.
  - `app/robots.ts`: the cleaned robots file. It blocks everything on preview deploys.
  - `redirects.ts`: 40 permanent redirects (39 posts + one category rule). Spread them into `next.config` `redirects()`.

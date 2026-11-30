// Single source of truth for nautili.ai sitemaps.
// Wire the three `load*` functions to the existing MDX / catalog loaders.
import { getAllPosts, getAllGuides, getAllDocs, getAllModels, getAllProviders, getOpenJobs } from './content'; // existing loaders

export const SITE = 'https://www.nautili.ai';

type Entry = { path: string; lastmod?: string };

// Pages that stay live but are not search targets
const EXCLUDE = new Set([
  '/book-a-meeting',
  '/careers/talent-pool',
  '/privacy-policy',
  '/terms-and-conditions',
]);

// Blog posts that now live on devzero.io (also listed in next.config redirects)
const MOVED_TO_DEVZERO = new Set<string>(require('./moved-to-devzero.json'));

const STATIC_PAGES = [
  '/', '/how-it-works', '/harness', '/pricing/inference', '/security', '/about-us', '/contact-us',
  '/download', '/careers', '/compare', '/compare/openrouter', '/compare/portkey', '/integrations',
  '/integrations/claude-code', '/features/spend-attribution', '/guides', '/providers', '/models', '/docs',
];

export async function pagesSitemap(): Promise<Entry[]> {
  const jobs = await getOpenJobs(); // open roles only; drop a role's page from here when it closes
  return [...STATIC_PAGES, ...jobs.map((j) => `/careers/${j.slug}`)]
    .filter((p) => !EXCLUDE.has(p))
    .map((path) => ({ path }));
}

export async function contentSitemap(): Promise<Entry[]> {
  const posts = (await getAllPosts()).filter((p) => !MOVED_TO_DEVZERO.has(p.slug) && !p.draft);
  const guides = await getAllGuides();
  const newest = posts.map((p) => p.updated ?? p.date).sort().at(-1);
  return [
    { path: '/blog', lastmod: newest },
    ...posts.map((p) => ({ path: `/blog/${p.slug}`, lastmod: p.updated ?? p.date })),
    ...guides.map((g) => ({ path: `/guides/${g.slug}`, lastmod: g.updated ?? g.date })),
  ];
  // No /blog/category/* pages: they are 301'd to /blog.
}

export async function docsSitemap(): Promise<Entry[]> {
  const docs = await getAllDocs();
  return docs
    // single-endpoint API stubs stay live but are not submitted
    .filter((d) => !(d.slug.startsWith('api-reference/') && d.wordCount < 250))
    .map((d) => ({ path: `/docs/${d.slug}`, lastmod: d.updated }));
}

export async function catalogSitemap(): Promise<Entry[]> {
  const models = await getAllModels();
  const providers = await getAllProviders();
  return [
    // a model whose canonicalSlug differs is a version/preview variant: canonical points to the main page
    ...models.filter((m) => !m.canonicalSlug || m.canonicalSlug === m.slug)
      .map((m) => ({ path: `/models/${m.org}/${m.slug}`, lastmod: m.updatedAt })),
    ...providers.map((p) => ({ path: `/providers/${p.slug}`, lastmod: p.updatedAt })),
  ];
}

export const SITEMAPS = {
  'pages.xml': pagesSitemap,
  'content.xml': contentSitemap,
  'docs.xml': docsSitemap,
  'catalog.xml': catalogSitemap,
} as const;

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');

export function urlset(entries: Entry[]) {
  const body = entries
    .map((e) => `  <url><loc>${esc(SITE + (e.path === '/' ? '' : e.path))}</loc>${e.lastmod ? `<lastmod>${e.lastmod.slice(0, 10)}</lastmod>` : ''}</url>`)
    .join('\n');
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${body}\n</urlset>\n`;
}

export const xml = (body: string) =>
  new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8', 'Cache-Control': 'public, max-age=3600' } });

import { SITE, SITEMAPS, xml } from '@/lib/sitemap';

export const revalidate = 3600;

export async function GET() {
  const parts = await Promise.all(
    Object.entries(SITEMAPS).map(async ([name, load]) => {
      const newest = (await load()).map((e) => e.lastmod).filter(Boolean).sort().at(-1);
      return `  <sitemap><loc>${SITE}/${name}</loc>${newest ? `<lastmod>${newest.slice(0, 10)}</lastmod>` : ''}</sitemap>`;
    }),
  );
  return xml(`<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${parts.join('\n')}\n</sitemapindex>\n`);
}

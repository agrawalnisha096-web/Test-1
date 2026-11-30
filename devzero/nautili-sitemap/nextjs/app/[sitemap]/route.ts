// Serves /pages.xml, /content.xml, /docs.xml, /catalog.xml (same root-level URLs as today).
// If a root dynamic segment clashes with existing routes, create four folders instead
// (app/pages.xml/route.ts etc.), each calling the matching loader.
import { notFound } from 'next/navigation';
import { SITEMAPS, urlset, xml } from '@/lib/sitemap';

export const revalidate = 3600;
export const generateStaticParams = () => Object.keys(SITEMAPS).map((sitemap) => ({ sitemap }));
export const dynamicParams = false;

export async function GET(_req: Request, { params }: { params: Promise<{ sitemap: string }> }) {
  const { sitemap } = await params;
  const load = SITEMAPS[sitemap as keyof typeof SITEMAPS];
  if (!load) notFound();
  return xml(urlset(await load()));
}

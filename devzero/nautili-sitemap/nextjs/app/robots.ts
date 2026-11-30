import type { MetadataRoute } from 'next';

// One group is enough: GPTBot, ClaudeBot, PerplexityBot etc. fall under "*".
// Delete public/robots.txt if it exists, or it wins over this file.
export default function robots(): MetadataRoute.Robots {
  const host = process.env.VERCEL_PROJECT_PRODUCTION_URL ?? '';
  const isProd = process.env.VERCEL_ENV === 'production' && host.endsWith('nautili.ai');
  if (!isProd) return { rules: [{ userAgent: '*', disallow: '/' }] };
  return {
    rules: [{ userAgent: '*', allow: '/', disallow: ['/api/', '/auth/', '/dashboard', '/settings'] }],
    sitemap: 'https://www.nautili.ai/sitemap-index.xml',
  };
}

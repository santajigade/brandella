import type { APIContext } from 'astro';
import { getPosts, postUrl } from '../lib/site';
import { SITE } from '../config';

// Google News sitemap: news articles published in the last 48 hours (the site rebuilds with every news run).
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

export async function GET(_ctx: APIContext) {
  const cutoff = Date.now() - 48 * 3600 * 1000;
  const news = (await getPosts()).filter(
    (p) => p.data.format === 'md' && p.data.kind !== 'guide' && p.data.date.getTime() >= cutoff,
  );
  const items = news.map((p) => `  <url>
    <loc>${SITE.url}${postUrl(p)}</loc>
    <news:news>
      <news:publication><news:name>${esc(SITE.name)}</news:name><news:language>en</news:language></news:publication>
      <news:publication_date>${p.data.date.toISOString()}</news:publication_date>
      <news:title>${esc(p.data.title)}</news:title>
    </news:news>
  </url>`).join('\n');
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">
${items}
</urlset>
`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
}

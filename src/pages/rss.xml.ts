import rss from '@astrojs/rss';
import type { APIContext } from 'astro';
import fs from 'node:fs';
import path from 'node:path';
import { getPosts, postUrl, primaryCat } from '../lib/site';
import { SITE } from '../config';

// Each item carries its cover image (enclosure + media:content) so Pinterest and
// other feed readers can show a picture for every article.
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
// Ready made LinkedIn post text (Little Text Format: reserved characters escaped), read by the
// Make.com scenario that posts new articles to the Brandella Journal LinkedIn page.
const lt = (s: string) => s.replace(/\u2014/g, ', ').replace(/\u2013/g, ' to ').replace(/[|{}@\[\]()<>#\\*_~]/g, (c) => '\\' + c);
const TAGS: Record<string, string[]> = {
  seo: ['SEO', 'GoogleSearch'], 'technical-seo': ['TechnicalSEO', 'SEO'], 'seo-basics': ['SEO'],
  'google-ads': ['GoogleAds', 'PPC'], 'paid-media': ['PaidMedia', 'PPC'], 'meta-ads': ['MetaAds'],
  'linkedin-ads': ['LinkedInAds', 'B2BMarketing'], 'display-advertising': ['DisplayAds'],
  'artificial-intelligence': ['AI', 'AISearch'], social: ['SocialMedia'], content: ['ContentMarketing'],
  development: ['WebDevelopment'], javascript: ['JavaScript'], php: ['PHP'],
};
const linkedin = (p: any, url: string) => {
  const d = p.data;
  const tk = ((d.takeaways as string[] | undefined) ?? []).slice(0, 3).map((t) => '\u2705 ' + lt(t));
  const tags = [...(TAGS[d.primaryCategory] ?? []), 'DigitalMarketing', 'BrandellaJournal']
    .filter((v, i, a) => a.indexOf(v) === i).map((t) => `{hashtag|\\#|${t}}`).join(' ');
  return [lt(d.title), '', lt(d.description ?? ''), ...(tk.length ? ['', ...tk] : []), '', 'Read the full article: ' + url, '', tags].join('\n');
};
const typeOf = (u: string) => (/\.png$/i.test(u) ? 'image/png' : /\.jpe?g$/i.test(u) ? 'image/jpeg' : 'image/webp');

export async function GET(context: APIContext) {
  const posts = (await getPosts()).slice(0, 50);
  return rss({
    title: SITE.name,
    description: SITE.description,
    site: context.site!,
    xmlns: { media: 'http://search.yahoo.com/mrss/' },
    items: posts.map((p) => {
      const img = p.data.image as string | undefined;
      const abs = img ? new URL(img, context.site).href : undefined;
      let length = 0;
      if (img && img.startsWith('/')) {
        try { length = fs.statSync(path.join('public', img)).size; } catch { length = 0; }
      }
      // Make.com keeps only known namespaces, so the LinkedIn text and thumbnail use Media RSS tags.
      const li = `<media:description type="plain">${esc(linkedin(p, new URL(postUrl(p), context.site).href))}</media:description>`
        + `<media:thumbnail url="${esc(new URL('/ig/' + p.data.slug + '-li.jpg', context.site).href)}" width="1200" height="627"/>`;
      return {
        title: p.data.title,
        link: postUrl(p),
        pubDate: p.data.date,
        description: p.data.description,
        categories: [primaryCat(p).name],
        ...(abs ? {
          enclosure: { url: abs, length, type: typeOf(abs) },
          customData: li + `<media:content url="${esc(abs)}" medium="image" type="${typeOf(abs)}"><media:title>${esc(p.data.imageAlt || p.data.title)}</media:title></media:content>`,
        } : { customData: li }),
      };
    }),
    customData: '<language>en</language>',
  });
}

import { getCollection, type CollectionEntry } from 'astro:content';
import categoriesJson from '../data/categories.json';
import authorsJson from '../data/authors.json';
import { SITE } from '../config';
import { existsSync, readFileSync } from 'node:fs';

export type Post = CollectionEntry<'posts'>;
export interface Category {
  slug: string;
  name: string;
  parent: string | null;
  description: string;
  path: string;
  count: number;
}

export const categories: Category[] = categoriesJson as Category[];
export const authors = authorsJson as {
  slug: string; name: string; role: string; bio: string; linkedin: string;
  photo?: string; photoSmall?: string; expertise?: string[];
  education?: string; since?: string; about?: string[]; worksFor?: { name: string; url: string };
}[];

export const catBySlug = new Map(categories.map((c) => [c.slug, c]));
export const childrenOf = (slug: string) =>
  categories.filter((c) => c.parent === slug).sort((a, b) => a.name.localeCompare(b.name));

export const catUrl = (slug: string) => {
  const c = catBySlug.get(slug);
  return c ? `/category/${c.path}/` : '/';
};
export const postUrl = (p: Post) => `/${p.data.slug}/`;
export const authorOf = (p: Post) => authors.find((a) => a.slug === p.data.author) ?? authors[0];
export const authorUrl = (slug: string) => `/author/${slug}/`;

let cache: Post[] | null = null;
export async function getPosts(): Promise<Post[]> {
  if (cache) return cache;
  const all = await getCollection('posts', (p) => !p.data.draft);
  cache = all.sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());
  return cache;
}

/** Posts in a category, including posts filed only in its children (WordPress behaviour). */
export function inCategory(posts: Post[], slug: string) {
  const family = new Set([slug, ...childrenOf(slug).map((c) => c.slug)]);
  return posts.filter((p) => p.data.categories.some((c) => family.has(c)));
}

export function primaryCat(p: Post): Category {
  return (
    catBySlug.get(p.data.primaryCategory ?? '') ??
    catBySlug.get(p.data.categories[0]) ??
    catBySlug.get('uncategorized')!
  );
}

export function topCat(p: Post): Category {
  const c = primaryCat(p);
  return c.parent ? catBySlug.get(c.parent) ?? c : c;
}

export function readTime(p: Post) {
  const words = p.data.words ?? (p.body ?? '').replace(/<[^>]+>/g, ' ').split(/\s+/).length;
  return Math.max(1, Math.round(words / 220));
}

const fmt = new Intl.DateTimeFormat('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
export const formatDate = (d: Date) => fmt.format(d);

/** Small WebP thumbnail made by the image workflow, falls back to the original. */
export function thumb(src?: string) {
  if (!src) return '/og-default.png';
  if (src.startsWith('/wp-content/uploads/')) {
    const t = '/thumbs/' + src.slice('/wp-content/uploads/'.length).replace(/\.[a-z0-9]+$/i, '.webp');
    // thumbnails are made by the "Fetch WordPress images" workflow; use the original until then
    return existsSync(`public${t}`) ? t : src;
  }
  return src;
}

export const absolute = (path: string) => new URL(path, SITE.url).toString();

export function popular(posts: Post[], n: number) {
  return [...posts].sort((a, b) => b.data.views - a.data.views).slice(0, n);
}

export function related(posts: Post[], p: Post, n: number) {
  const cat = primaryCat(p).slug;
  const top = topCat(p).slug;
  const same = posts.filter((x) => x.id !== p.id && x.data.categories.includes(cat));
  const near = inCategory(posts, top).filter((x) => x.id !== p.id && !same.includes(x));
  return [...same, ...near].slice(0, n);
}

/** Next articles for infinite scroll: older posts in the same section first. */
export function nextUp(posts: Post[], p: Post, n: number) {
  const top = topCat(p).slug;
  const idx = posts.findIndex((x) => x.id === p.id);
  const older = posts.slice(idx + 1);
  const newer = posts.slice(0, idx);
  const pool = [...older, ...newer];
  const sameTop = pool.filter((x) => inCategory([x], top).length);
  const rest = pool.filter((x) => !sameTop.includes(x));
  return [...sameTop, ...rest].slice(0, n);
}

export function headings(html: string) {
  const out: { id: string; text: string }[] = [];
  const clean = html.replace(/<(script|style)\b[\s\S]*?<\/\1>/gi, '');
  for (const m of clean.matchAll(/<h2\b[^>]*\bid="([^"]+)"[^>]*>([\s\S]*?)<\/h2>/gi)) {
    const text = m[2].replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&#0?39;|&rsquo;/g, '’').replace(/&nbsp;/g, ' ').trim();
    if (text) out.push({ id: m[1], text });
  }
  return out;
}

export function paginate<T>(items: T[], size: number) {
  const pages: T[][] = [];
  for (let i = 0; i < items.length; i += size) pages.push(items.slice(i, i + size));
  return pages.length ? pages : [[]];
}

const plain = (s: string) => s
  .replace(/<[^>]+>/g, ' ')
  .replace(/&amp;/g, '&').replace(/&#0?39;|&rsquo;|&#8217;/g, "'").replace(/&quot;|&#8220;|&#8221;|&ldquo;|&rdquo;/g, '"')
  .replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&[a-z0-9#]+;/gi, ' ')
  .replace(/\s+/g, ' ').trim();

/** Question and answer pairs from a post's visible FAQ section (BX accordion or h2 FAQ + h3 questions). */
export function faqs(html: string) {
  const out: { q: string; a: string }[] = [];
  const clean = html.replace(/<(script|style)\b[\s\S]*?<\/\1>/gi, '');
  for (const m of clean.matchAll(/<button\b[^>]*class="bx-(?:faq-)?q"[^>]*>([\s\S]*?)<\/button>\s*<div\b[^>]*class="bx-(?:faq-)?a"[^>]*>([\s\S]*?)<\/div>/gi)) {
    const q = plain(m[1].replace(/<span\b[^>]*class="(?:ic|bx-faq-num)"[^>]*>[\s\S]*?<\/span>/gi, ''));
    const a = plain(m[2]);
    if (q && a) out.push({ q, a });
  }
  if (!out.length) {
    const sec = clean.match(/<h2\b[^>]*>(?:(?!<\/h2>)[\s\S])*?(?:faq|frequently asked)[\s\S]*?<\/h2>([\s\S]*?)(?=<h2\b|$)/i);
    if (sec) {
      for (const m of sec[1].matchAll(/<h3\b[^>]*>([\s\S]*?)<\/h3>([\s\S]*?)(?=<h3\b|$)/gi)) {
        const q = plain(m[1]).replace(/^(Q\s*)?\d+[.):]\s*/i, '');
        const paras = [...m[2].matchAll(/<p\b[^>]*>([\s\S]*?)<\/p>/gi)].map((x) => plain(x[1]))
          .filter((t) => t && !/^thank you for reading/i.test(t));
        if (q.endsWith('?') && paras.length) out.push({ q, a: paras.join(' ') });
      }
    }
  }
  return out;
}

/**
 * In-article AdSense units: one before the 3rd main section of articles with 1,000+ words,
 * and a second about two thirds through articles with 2,000+ words. Never inside FAQ,
 * tables or code, because ads are only placed directly before a top level section heading.
 */
export function withInArticleAds(html: string, words: number, client: string, slot: string) {
  if (!words) words = html.replace(/<(script|style)\b[\s\S]*?<\/\1>/gi, ' ').replace(/<[^>]+>/g, ' ').split(/\s+/).filter(Boolean).length;
  if (!client || !slot || words < 400) return html;
  // Older migrated posts already carry their own ad blocks inside the text: never add more there
  if (html.includes('adsbygoogle')) return html;
  const heads: number[] = [];
  const re = /<h2\b[^>]*>([\s\S]*?)<\/h2>/gi;
  let m: RegExpExecArray | null;
  while ((m = re.exec(html))) {
    const text = m[1].replace(/<[^>]+>/g, ' ');
    if (/faq|frequently asked|learn today|key terms/i.test(text) || /^\s*(sources|references)\b/i.test(text)) break;
    let at = m.index;
    // BX posts wrap the heading in a section head block: insert before the whole block
    const before = html.slice(Math.max(0, at - 160), at);
    const k = before.lastIndexOf('<div class="bx-section-head"');
    if (k >= 0) at = at - before.length + k;
    heads.push(at);
  }
  let picks: number[];
  if (words < 1000) {
    // short posts (mostly daily news): one ad before the 2nd main section
    if (heads.length < 2) return html;
    picks = [heads[1]];
  } else {
    if (heads.length < 3) return html;
    picks = [heads[2]];
  }
  if (words >= 2000 && heads.length >= 6) picks.push(heads[Math.round((heads.length * 2) / 3)]);
  const ad = `<div class="ad-slot ad-in-article"><span class="ad-label">Advertisement</span><ins class="adsbygoogle" style="display:block" data-ad-client="${client}" data-ad-slot="${slot}" data-ad-format="auto" data-full-width-responsive="true"></ins><script>if (window.self === window.top) { (adsbygoogle = window.adsbygoogle || []).push({}); }</script></div>\n`;
  let out = html;
  for (const at of [...new Set(picks)].sort((a, b) => b - a)) out = out.slice(0, at) + ad + out.slice(at);
  return out;
}

/** Read width and height of a local image in public/ (webp, png, jpeg, gif) without extra packages. */
const sizeCache = new Map<string, [number, number] | null>();
function imageSize(src: string): [number, number] | null {
  if (sizeCache.has(src)) return sizeCache.get(src)!;
  let out: [number, number] | null = null;
  try {
    const file = 'public' + decodeURI(src.split(/[?#]/)[0]);
    const b = readFileSync(file);
    if (b.toString('ascii', 1, 4) === 'PNG') out = [b.readUInt32BE(16), b.readUInt32BE(20)];
    else if (b.toString('ascii', 0, 3) === 'GIF') out = [b.readUInt16LE(6), b.readUInt16LE(8)];
    else if (b.toString('ascii', 0, 4) === 'RIFF' && b.toString('ascii', 8, 12) === 'WEBP') {
      const kind = b.toString('ascii', 12, 16);
      if (kind === 'VP8X') out = [1 + b.readUIntLE(24, 3), 1 + b.readUIntLE(27, 3)];
      else if (kind === 'VP8 ') out = [b.readUInt16LE(26) & 0x3fff, b.readUInt16LE(28) & 0x3fff];
      else if (kind === 'VP8L') { const n = b.readUInt32LE(21); out = [1 + (n & 0x3fff), 1 + ((n >> 14) & 0x3fff)]; }
    } else if (b[0] === 0xff && b[1] === 0xd8) {
      let i = 2;
      while (i < b.length) {
        if (b[i] !== 0xff) { i++; continue; }
        const m = b[i + 1];
        if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) { out = [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)]; break; }
        i += 2 + b.readUInt16BE(i + 2);
      }
    }
  } catch { out = null; }
  if (out && !(out[0] > 0 && out[1] > 0)) out = null;
  sizeCache.set(src, out);
  return out;
}

/** Add width and height to local <img> tags that lack them, so the page does not jump while loading (CLS). */
export function withImageSizes(html: string) {
  // Official source images are downloaded at deploy time; if one failed, drop its whole figure instead of showing a broken image.
  html = html.replace(/<figure\b[^>]*>(?:(?!<\/figure>)[\s\S])*?<img\b[^>]*\ssrc="(\/images\/source\/[^"]+)"[\s\S]*?<\/figure>/gi, (fig, src) =>
    existsSync('public' + decodeURI(src)) ? fig : '');
  return html.replace(/<img\b[^>]*>/gi, (tag) => {
    if (/\swidth=/i.test(tag)) return tag;
    const src = (tag.match(/\ssrc="([^"]+)"/i) || [])[1];
    if (!src || src.startsWith('//')) return tag;
    let s: [number, number] | null = null;
    if (src.startsWith('data:image/png;base64,')) {
      const b = Buffer.from(src.slice(22, 22 + 40), 'base64');
      if (b.length >= 24 && b.toString('ascii', 1, 4) === 'PNG') s = [b.readUInt32BE(16), b.readUInt32BE(20)];
    } else if (src.startsWith('/')) s = imageSize(src);
    if (!s) return tag;
    const lazy = /\sloading=/i.test(tag) ? '' : ' loading="lazy" decoding="async"';
    return tag.replace(/^<img\b/i, `<img width="${s[0]}" height="${s[1]}"${lazy}`);
  });
}

/** Keep meta descriptions within about 158 characters, cut at a word boundary. */
export function clipDescription(d: string, max = 158) {
  d = (d || '').replace(/\s+/g, ' ').trim();
  if (d.length <= max) return d;
  let cut = d.slice(0, max - 1);
  cut = cut.slice(0, cut.lastIndexOf(' ')).replace(/[\s,;:.(]+$/, '');
  return cut + '.';
}

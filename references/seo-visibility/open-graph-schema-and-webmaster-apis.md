# Open Graph, Schema.org, GEO & Webmaster API Integration

Implementation standards distilled from `Next SEO`, `Next Sitemap`, `Sitemap.js`, `Metascraper`, `Advertools`, `Spatie Schema.org`, `Ultimate SEO GEO` (`MIT`), `AnswerDotAI/llms-txt`, `Schema.org`, `Google API Node.js Client`, `Google Site Kit` (`Apache-2.0`), and `digitalbazaar/jsonld.js` (`BSD`).

## 1. Social & Open Graph Metadata Hygiene
- **Core Open Graph & Social Tags:** Set canonical `og:title`, `og:description`, `og:type`, `og:url`, `og:image` (absolute HTTPS URL, verified dimensions/alt text), and `twitter:card` consistently with `<title>` and `<link rel="canonical">`.
- **Safe OG Image Generation:** When dynamically rendering social preview images (`@vercel/og` in `vercel/next.js`), sanitize query inputs, avoid fetching arbitrary user-supplied URLs inside the image renderer (SSRF risk), and cache generated images safely.
- **Link Accuracy:** Note `medialize/ally.js` (`MIT`) is a web accessibility/focus management library (not a Share API polyfill), and `@vercel/og` lives inside `vercel/next.js` (the standalone `vercel/og` repo link is unavailable).

## 2. Structured Data (Schema.org / JSON-LD) & Deprecation Hygiene
- Serialize JSON-LD strictly from server-verified data (escape `<` as `\u003c` in inline `<script type="application/ld+json">` blocks to prevent XSS).
- Track active vs. deprecated rich-result schemas (e.g., avoid relying on deprecated `HowTo` or `SpecialAnnouncement` assumptions without checking current Google Search Central docs).
- Syntax validity (`jsonld.js`) does **not** guarantee rich-result eligibility or search appearance.

## 3. GEO, AI Crawlers & `/llms.txt`
- Separate AI crawler controls in `robots.txt` intentionally by role (search/citation bots vs. model-training bots) rather than treating `robots.txt` as security access control.
- Treat `/llms.txt` (`AnswerDotAI/llms-txt`) as an optional, concise Markdown index for AI readers—never expose private routes or internal endpoints there.

## 4. Search Console & IndexNow Security
- Store Search Console OAuth/service-account credentials and IndexNow verification keys strictly on the backend or in secret managers (`scripts/secret_scan.py`).
- Verify actual indexing via authorized Search Console / Bing Webmaster APIs rather than assuming sitemap or IndexNow submission guarantees indexing (`Unknown / Not verified` offline).

Query all 27 cataloged SEO/GEO/OpenGraph repositories offline via:
```bash
python scripts/engineering_tooling_catalog.py --pillar seo_geo_and_discovery --verified-only
```

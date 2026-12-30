# InkGrid website

Zero-dependency static site for **InkGrid (墨格)**, ready for GitHub Pages. Each language has its own URL (English at the root, Simplified Chinese under `/zh/`, Traditional Chinese under `/zh-Hant/`, Japanese under `/ja/`, Korean under `/ko/`), with canonical + `hreflang` alternates, Open Graph / Twitter cards, JSON-LD structured data, `robots.txt`, `sitemap.xml` and `llms.txt` for search and AI answer engines.

## Structure

| File | URL | Language |
| --- | --- | --- |
| `index.html` | `/` | English |
| `privacy.html` | `/privacy.html` | English |
| `support.html` | `/support.html` | English |
| `licenses.html` | `/licenses.html` | English |
| `zh/index.html` | `/zh/` | 简体中文 |
| `zh/privacy.html` | `/zh/privacy.html` | 简体中文 |
| `zh/support.html` | `/zh/support.html` | 简体中文 |
| `zh/licenses.html` | `/zh/licenses.html` | 简体中文 |
| `zh-Hant/index.html` | `/zh-Hant/` | 繁體中文 |
| `ja/index.html` | `/ja/` | 日本語 |
| `ko/index.html` | `/ko/` | 한국어 |

Support / privacy / licenses pages exist in English and Simplified Chinese only; the Traditional Chinese, Japanese and Korean home pages link to the English legal pages. Their language menu (header) switches between all five home pages.

Shared assets live in `assets/` (`styles.css`, `app.js`, `icon.svg`, `icon-1024.png`, `og-en.png`, `og-zh.png`, `og-zh-hant.png`, `og-ja.png`, `og-ko.png`). No build step, no CDN, no external fonts required.

### SEO / GEO files

- `robots.txt` — allows all crawlers and explicitly welcomes AI search bots (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, …); points to the sitemap.
- `sitemap.xml` — all 11 URLs with `xhtml:link` `hreflang` alternates (5 home locales: `en`, `zh-CN`, `zh-Hant`, `ja`, `ko`; support/privacy/licenses: `en`, `zh-CN`).
- `llms.txt` — concise, citable summary of the product, key facts, pages, FAQ and contact for LLMs.
- `llms-full.txt` — plain-text copy of every page in all five languages (regenerate with `python3 website/tools/build_llms_full.py`).
- JSON-LD in each page: `SoftwareApplication` + `WebSite` + `Organization` (home), `FAQPage` + `HowTo` + `BreadcrumbList` (support), `WebPage` + `BreadcrumbList` (privacy, licenses).
- `assets/og-*.png` — 1200×630 social preview images (regenerate all 5 with `swift website/tools/generate_og_images.swift "$PWD"`).

## Canonical base URL (`__SITE_BASE__`)

Absolute URLs in `<link rel="canonical">`, `hreflang`, Open Graph, JSON-LD, `robots.txt`, `sitemap.xml` and `llms*.txt` are written with the placeholder `__SITE_BASE__` so the same files work on any domain or sub-path.

The deploy workflow replaces it automatically with the base URL reported by `actions/configure-pages` (for example `https://<user>.github.io/<repo>` or a custom domain). For a manual deploy, run before uploading:

```bash
python3 website/tools/stamp_base_url.py https://your.domain
```

The placeholder is harmless for local preview; relative links and assets work as-is.

## Editing copy

The English and Simplified Chinese pages are edited directly; the Traditional Chinese, Japanese and Korean home pages are generated from `index.html` with `python3 website/tools/build_locale_pages.py` (translations live in that script — edit them there and re-run, do not hand-edit the generated pages). When you add or change facts, keep these in sync:

- `llms.txt` (key facts, FAQ) and regenerate `llms-full.txt` with `python3 website/tools/build_llms_full.py`
- the JSON-LD blocks embedded in the pages (FAQ / HowTo entries mirror the visible support page)
- `<link rel="alternate" hreflang>` pairs if you add a new page

## App Store link

`assets/app.js` sets `APP_STORE_URL` to the live App Store listing:

```js
var APP_STORE_URL = 'https://apps.apple.com/app/id6851988059';
```

Apple redirects that generic link to the visitor's storefront. InkGrid 1.0.1 is currently live in the US, UK, Canada, Australia, Japan, Korea, Hong Kong, Taiwan and Singapore; mainland China is not live yet (the link falls back to the China storefront home there). If the link is ever cleared, every `[data-app-store]` button shows a “Coming soon to the App Store” / “即将上架 App Store，敬请期待” toast instead of navigating.

## Local preview

```bash
cd website
python3 -m http.server 8080
# English: http://localhost:8080/   ·   中文: http://localhost:8080/zh/
```

## Deploy to GitHub Pages

1. Push the repository to GitHub.
2. Repo → **Settings → Pages → Build and deployment → Source**: choose **GitHub Actions**.
3. Push to `main` (touching `website/`) or run the **Deploy website to GitHub Pages** workflow manually (`.github/workflows/pages.yml`).
4. The site is served at `https://<user>.github.io/<repo>/` (or at your custom domain). The workflow stamps the base URL before uploading, so canonical, hreflang, sitemap and JSON-LD all point to the live address.

### App Store Connect URLs

- Privacy Policy URL: `https://<base>/privacy.html`
- Support URL: `https://<base>/support.html`
- Marketing URL (optional): `https://<base>/`

Chinese equivalents: `https://<base>/zh/privacy.html`, `https://<base>/zh/support.html`.

### After launch

- `APP_STORE_URL` in `assets/app.js` and `installUrl` in the JSON-LD blocks are set to `https://apps.apple.com/app/id6851988059`.
- Submit `sitemap.xml` in Google Search Console and Bing Webmaster Tools; request indexing for `/` and `/zh/`.
- A custom domain can be added via Settings → Pages → Custom domain (add a `CNAME` file to `website/`); the workflow picks up the new base URL automatically.

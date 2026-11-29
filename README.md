# coolwebsite

Personal blog built with Pelican and deployed to https://johntitorr.org.

## Local run

```powershell
python -m venv .venv
\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pelican -s pelicanconf.py -o output
cd output
python -m http.server 8000
```

Open http://localhost:8000 in your browser.

## Content

- Pages live in `content/pages/`
- Posts live in `content/posts/`
- Templates live in `theme/templates/`
- Static assets (images, CSS, fonts, `robots.txt`) live in `content/`
- Images are served as WebP; originals are kept for reference but excluded from the build
- `sitemap.xml` is generated from `theme/templates/sitemap.html`, so new posts are listed automatically
- Add `Image: /images/...` to a post or page frontmatter to set its Open Graph/Twitter image; `DEFAULT_OG_IMAGE` is used otherwise

## Content editing (Sveltia CMS)

The CMS is served at `/admin/` (for example https://johntitorr.org/admin/).
It is configured in `content/admin/config.yml` and loaded by
`content/admin/index.html`; Pelican copies both files to `output/admin/`
through `STATIC_PATHS`.

- **Sign in:** use the "Sign In with Token" button and a GitHub personal
  access token with **Contents: Read and write** access to this repository
  (a classic token needs the `repo` scope). The token is stored only in the
  browser.
- **Posts:** managed in `content/posts/`. The editor writes the same
  frontmatter fields Pelican already uses (`Title`, `Date`, `Category`,
  `Slug`, `Summary`, `Image`, `Tags`), so URLs, feeds and SEO tags keep
  working.
- **Pages:** managed in `content/pages/` with the `Template` field used to
  pick the Pelican layout (`page`, `museum` or `404`).
- **Images:** uploads are saved to `content/images/content/` and referenced
  as `/images/content/...`. New uploads are served as uploaded; convert them
  to WebP and add the original to `IGNORE_FILES` if you want the same
  optimization as the existing assets.
- All posts and pages use standard YAML frontmatter delimited by `---`, so
  Sveltia can read and edit their fields. Keep that block when adding files
  manually, and keep the field names exactly as configured (including the
  uppercase ones such as `Title` and `Slug`).
- The `pelican-yaml-metadata` plugin (listed in `requirements.txt`) teaches
  Pelican to read that frontmatter. Do not remove that plugin.

Every save creates a commit on `main`, which triggers the GitHub Actions
deploy to GitHub Pages and the Cloudflare Pages build.

## Build for publish

The production site is deployed to `https://johntitorr.org` from `publishconf.py`.

```powershell
pelican -s publishconf.py -o output
```

Production enables:

- absolute canonical, feed and sitemap URLs (`RELATIVE_URLS = False`)
- RSS and Atom feeds under `feeds/`

## Deploy

- **GitHub Actions** builds with `publishconf.py` and deploys `output/` to the `gh-pages` branch.
- **Cloudflare Pages** builds with `pelican content` and the `output` directory. During that build `CF_PAGES=1` is set, so `pelicanconf.py` switches to `https://johntitorr.org` and enables the feeds automatically. This keeps `/feeds/all.rss.xml` and `/feeds/all.atom.xml` available on the custom domain.

## Quality checks

`.github/workflows/quality.yml` runs on pull requests and before every deploy:

- `pelican --fatal=warnings` (production build)
- `html-validate` on the generated HTML
- XML validation for `sitemap.xml` and the RSS/Atom feeds
- a simulated Cloudflare Pages build (`CF_PAGES=1 pelican content`) that must emit the feeds
- `lychee` offline link checking against a relative-URL build

Run the main checks locally:

```bash
.venv/bin/pelican --fatal=warnings -o output -s publishconf.py
npx --yes html-validate@11.23.0 "output/**/*.html"
```

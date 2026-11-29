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

## Build for publish

The production site is deployed to `https://johntitorr.org` from `publishconf.py`.

```powershell
pelican -s publishconf.py -o output
```

Production enables:

- absolute canonical, feed and sitemap URLs (`RELATIVE_URLS = False`)
- Atom feeds under `feeds/`
- privacy-friendly Plausible analytics (`PLAUSIBLE_DOMAIN`), disabled in local builds

## Quality checks

`.github/workflows/quality.yml` runs on pull requests and before every deploy:

- `pelican --fatal=warnings` (production build)
- `html-validate` on the generated HTML
- XML validation for `sitemap.xml` and the Atom feed
- `lychee` offline link checking against a relative-URL build

Run the main checks locally:

```bash
.venv/bin/pelican --fatal=warnings -o output -s publishconf.py
npx --yes html-validate@11.23.0 "output/**/*.html"
```

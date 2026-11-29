# coolwebsite

Personal blog built with Pelican.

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
- Static assets (images, CSS, fonts, `sitemap.xml`, `robots.txt`) live in `content/`
- Images are served as WebP; originals are kept for reference but excluded from the build

## Build for publish

The production site is deployed to `https://johntitorr.org` from `publishconf.py`.

```powershell
pelican -s publishconf.py -o output
```

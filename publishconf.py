from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pelicanconf import *

SITEURL = "https://johntitorr.org"
# Production needs absolute URLs for canonical links, feeds and sitemap.
RELATIVE_URLS = False

# Privacy-friendly, cookieless analytics (only enabled in production).
PLAUSIBLE_DOMAIN = "johntitorr.org"

FEED_ALL_ATOM = "feeds/all.atom.xml"
CATEGORY_FEED_ATOM = "feeds/{slug}.atom.xml"

DELETE_OUTPUT_DIRECTORY = True

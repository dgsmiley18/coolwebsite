AUTHOR = 'John'
SITENAME = 'Johnblog'
SITEURL = ''
DEFAULT_DESCRIPTION = 'A personal blog by John about tech, games and life.'
DEFAULT_OG_IMAGE = '/images/og-default.jpg'

PATH = 'content'
TIMEZONE = 'America/Sao_Paulo'
DEFAULT_LANG = 'en'

PAGE_PATHS = ['pages']
ARTICLE_PATHS = ['posts']

PAGE_URL = '{slug}/'
PAGE_SAVE_AS = '{slug}/index.html'
ARTICLE_URL = 'blog/{date:%Y}/{slug}/'
ARTICLE_SAVE_AS = 'blog/{date:%Y}/{slug}/index.html'
TAG_URL = 'tag/{slug}/'
TAG_SAVE_AS = 'tag/{slug}/index.html'
CATEGORY_URL = 'category/{slug}/'
CATEGORY_SAVE_AS = 'category/{slug}/index.html'
AUTHOR_URL = 'author/{slug}/'
AUTHOR_SAVE_AS = 'author/{slug}/index.html'
INDEX_SAVE_AS = 'index.html'
BLOG_URL = 'blog/'
BLOG_SAVE_AS = 'blog/index.html'
SITEMAP_URL = 'sitemap.xml'
SITEMAP_SAVE_AS = 'sitemap.xml'

DIRECT_TEMPLATES = ['index', 'blog', 'tags', 'categories', 'authors', 'archives', 'sitemap']

# Feed generation requires SITEURL (configured in publishconf.py).
FEED_ALL_ATOM = None
FEED_ALL_RSS = None
CATEGORY_FEED_ATOM = None
CATEGORY_FEED_RSS = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

STATIC_PATHS = ['images', 'assets', 'fonts', 'robots.txt']
STATIC_EXCLUDES = [
    # Only Verdana is used by the theme.
    'fonts/apple',
    'fonts/chicago',
]

# Originals are kept in the repository, but the deployed site serves the
# optimized WebP versions. Unreferenced files are skipped too.
IGNORE_FILES = [
    '**/.*',
    '2500110-4k-amazing-wallpaper-hd.jpg',
    '2500110-4k-amazing-wallpaper-hd.webp',
    '2500110-4k-amazing-wallpaper-hd-480.webp',
    '404.jpg',
    'girl_knife.jpg',
    'archivism-catbox.jpg',
    'Fq_u92PaEAAETCZ.jpg',
    'vladimir-motsar-1.jpg',
    'vladimir-motsar-1.jpeg',
    'vladimir-motsar-2.jpeg',
    'vladimir-motsar-dsdasdas.jpeg',
    'vladimir-motsar-untitledssx-1dsd.jpeg',
    'vladimir-motsar-vladimir-motsar-1.jpeg',
    'vladimir-motsar-y888.jpeg',
    'wallpaper.jpg',
    '1630635753832.png',
    '1648215850338.jpg',
    '1648215850338.webp',
    '34107.gif',
    '4k.jpg',
    'Purifieur.jpg',
    'aimlink.gif',
    'landchad.gif',
    'vladimir-motsar-.jpeg',
    'wallhaven-q65dol.jpg',
]

DEFAULT_PAGINATION = 10
PAGINATED_TEMPLATES = {
    'blog': None,
    'tag': None,
    'category': None,
    'author': None,
}
PAGINATION_PATTERNS = [
    (1, '{base_name}/', '{base_name}/index.html'),
    (2, '{base_name}/page/{number}/', '{base_name}/page/{number}/index.html'),
]
DELETE_OUTPUT_DIRECTORY = True

# Use document-relative URLs only when developing locally.
#RELATIVE_URLS = True

# Use local theme folder with your custom templates
THEME = 'theme'

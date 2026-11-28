AUTHOR = 'Tucker Sylvia'
SITENAME = 'Proceptive Insights'
SITEURL = ''  # The public URL is set in publishconf.py.

PATH = 'content'

TIMEZONE = 'America/New_York'

DEFAULT_LANG = 'en'

# URL settings to match old Jekyll permalinks
ARTICLE_URL = '{date:%Y}/{date:%m}/{date:%d}/{slug}/'
ARTICLE_SAVE_AS = '{date:%Y}/{date:%m}/{date:%d}/{slug}/index.html'

# Keep old public asset URLs and publish the GitHub Pages support files.
STATIC_PATHS = ['assets', 'extra']
ARTICLE_EXCLUDES = ['assets', 'extra', 'pages']
EXTRA_PATH_METADATA = {
    f'extra/{name}': {'path': name}
    for name in ('CNAME', 'favicon.ico', 'robots.txt', 'google5e1f8ff61149fb76.html')
}

PAGE_URL = '{slug}/'
PAGE_SAVE_AS = '{slug}/index.html'
DISPLAY_PAGES_ON_MENU = False
DISPLAY_CATEGORIES_ON_MENU = False
MENUITEMS = (
    ('Home', '/'), ('Blog', '/blog/'), ('Tags', '/blog/tags/'),
    ('About', '/about/'), ('Contact', '/contact/'), ('CV', '/cv/'),
)
THEME = 'themes/bootstrap2-dark'
THEME_TEMPLATES_OVERRIDES = ['templates']
TEMPLATE_PAGES = {
    'blog.html': 'blog/index.html',
    'blog-posts.html': 'blog/posts/index.html',
    'blog-tags.html': 'blog/tags/index.html',
}

# Clean up categorization paths if necessary (Jekyll defaults)
CATEGORY_URL = 'category/{slug}/'
CATEGORY_SAVE_AS = 'category/{slug}/index.html'
TAG_URL = 'tag/{slug}/'
TAG_SAVE_AS = 'tag/{slug}/index.html'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

SOCIAL = (('GitHub', 'https://github.com/tuckersylvia'),)

DEFAULT_PAGINATION = 10

# Uncomment following line if you want document-relative URLs when developing
#RELATIVE_URLS = True

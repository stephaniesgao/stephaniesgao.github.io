"""Generate GitHub Pages entry points after changing the app shell or adding routes."""
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://stephaniesgao.github.io/'
SHELL_TITLE = 'Stephanie Gao'
SHELL_DESCRIPTION = 'Stephanie Gao: projects and experiences.'


def with_post_meta(shell, post):
    """Same app shell (same layout), but with the essay's own title and link preview."""
    title, description = escape(post['title']), escape(post.get('subtitle') or SHELL_DESCRIPTION)
    page = shell.replace(f'<title>{SHELL_TITLE}</title>', f'<title>{title} | Stephanie Gao</title>', 1)
    page = page.replace(f'<meta name="description" content="{SHELL_DESCRIPTION}">',
                        f'<meta name="description" content="{description}">', 1)
    page = page.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">', 1)
    for key in ('property="og:title"', 'name="twitter:title"'):
        page = page.replace(f'<meta {key} content="{SHELL_TITLE}">', f'<meta {key} content="{title}">', 1)
    for key in ('property="og:description"', 'name="twitter:description"'):
        page = page.replace(f'<meta {key} content="{SHELL_DESCRIPTION}">', f'<meta {key} content="{description}">', 1)
    page = page.replace(f'<meta property="og:url" content="{SITE}">',
                        f'<meta property="og:url" content="{SITE}blog/{post["id"]}/">', 1)
    return page


def build():
    shell = (ROOT / 'index.html').read_text()
    source = (ROOT / 'simple.js').read_text()
    entries = source.split('const projectEntries=[', 1)[1].split('];', 1)[0]
    groups = source.split('const computerGroups=[', 1)[1].split('];', 1)[0]
    projects = set(re.findall(r"\bid:'([a-z0-9-]+)'", entries))
    projects.update(re.findall(r"\['[^']*','([a-z0-9-]+)'\]", groups))
    pages = {route: shell for route in ['home', 'projects', 'experiences', 'blog', 'places', 'hobbies']}
    pages.update({'projects/' + slug: shell for slug in projects})
    for post in json.loads((ROOT / 'blog-posts.json').read_text()):
        pages['blog/' + post['id']] = with_post_meta(shell, post)
    for route, page in pages.items():
        target = ROOT / route / 'index.html'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page)
    # Newly added blog slugs can still load the app before routes are regenerated.
    (ROOT / '404.html').write_text(shell)
    print(f'Generated {len(pages)} route entry points and the fallback.')


if __name__ == '__main__':
    build()

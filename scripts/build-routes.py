"""Generate GitHub Pages entry points after changing the app shell or adding routes."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def build():
    shell = (ROOT / 'index.html').read_text()
    source = (ROOT / 'simple.js').read_text()
    entries = source.split('const projectEntries=[', 1)[1].split('];', 1)[0]
    groups = source.split('const computerGroups=[', 1)[1].split('];', 1)[0]
    projects = set(re.findall(r"\bid:'([a-z0-9-]+)'", entries))
    projects.update(re.findall(r"\['[^']*','([a-z0-9-]+)'\]", groups))
    paths = ['home', 'projects', 'experiences', 'blog', 'places', 'hobbies']
    paths += ['projects/' + slug for slug in projects]
    paths += ['blog/' + post['id'] for post in json.loads((ROOT / 'blog-posts.json').read_text())]
    for route in paths:
        # This essay already has a complete, crawlable document.
        if route == 'blog/was-lady-gagas-meat-dress-a-warning-about-ai':
            continue
        target = ROOT / route / 'index.html'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(shell)
    # Newly added blog slugs can still load the app before routes are regenerated.
    (ROOT / '404.html').write_text(shell)
    print(f'Generated {len(paths) - 1} route entry points and the fallback.')


if __name__ == '__main__':
    build()

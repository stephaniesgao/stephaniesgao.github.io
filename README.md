# stephaniesgao.github.io
Stephanie Gao’s personal portfolio


Page navigation uses clean paths (`/projects/`, `/blog/`, and `/blog/<slug>/`).
GitHub Pages serves checked-in `index.html` entry points; no server rewrite is required.
The app upgrades old hash page links to the corresponding path and preserves essay section anchors.

After changing `index.html`, project routes, or importing blog slugs directly, run:

```sh
python3 scripts/build-routes.py
node scripts/routing.test.mjs
```

New posts created through the admin get a route entry point automatically. Every blog post
uses the same app shell, with its own title and link-preview tags.

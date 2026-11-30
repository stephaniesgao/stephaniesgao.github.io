"""Rebuild the crawlable essay page after editing blog-posts.json."""
import json
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent.parent
slug = 'was-lady-gagas-meat-dress-a-warning-about-ai'
post = next(p for p in json.loads((root / 'blog-posts.json').read_text()) if p['id'] == slug)
url = f'https://stephaniesgao.github.io/blog/{slug}/'
e = escape
title, description = e(post['title']), e(post['subtitle'])
contents = ''.join(f'<li><a href="#{e(s["id"])}">{e(s["title"])}</a></li>' for s in post['sections'])
page = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Stephanie Gao</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Stephanie Gao">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://stephaniesgao.github.io/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Stephanie Gao's portfolio">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="https://stephaniesgao.github.io/og-image.png">
<link rel="icon" href="/favicon.svg"><link rel="stylesheet" href="/simple.css?v=111">
<style>html,body{{height:auto;overflow:auto}}.site{{display:block;height:auto;max-width:750px;margin:52px auto 70px;padding:0 25px}}main{{overflow:visible;height:auto;max-height:none;padding:0}}nav{{position:static}}audio{{width:100%}}</style>
</head><body><div class="site">
<a class="skip" href="#main">Skip to content</a>
<nav aria-label="Main navigation"><a href="/#home">home</a><a href="/#projects">projects</a><a href="/#experiences">experiences</a><a href="/#blog" aria-current="page">blog</a></nav>
<main id="main" tabindex="-1"><article class="blog-article">
<p class="back"><a href="/#blog">← Writing</a></p>
<header class="blog-header"><h1>{title}</h1><p class="blog-deck">{description}</p>
<div class="blog-audio"><p>Listen to the essay</p><audio controls preload="none" src="/{e(post['audio'])}" aria-label="Listen to the essay"></audio></div>
<p class="blog-byline">{e(post['byline'])} · {e(post['date'])}</p></header>
<details class="blog-contents"><summary>Contents</summary><ol>{contents}</ol></details>
<div class="blog-body">{post['body']}</div><p class="blog-end"><a href="/#blog">← Back to writing</a></p>
</article></main></div></body></html>
'''
target = root / 'blog' / slug / 'index.html'
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(page)
print(target.relative_to(root))

import assert from 'node:assert/strict';
import {readFileSync, existsSync} from 'node:fs';
import {routeParts, legacyPath, isPortfolioPath} from '../routing.mjs';

assert.deepEqual(routeParts('/'), ['home']);
assert.deepEqual(routeParts('/blog/an-essay/'), ['blog', 'an-essay']);
assert.deepEqual(routeParts('/projects/nfa'), ['projects', 'nfa']);
assert.equal(legacyPath('#home'), '/');
assert.equal(legacyPath('#blog/an-essay'), '/blog/an-essay/');
assert.equal(legacyPath('#projects/nfa'), '/projects/nfa/');
for (const anchor of ['#main', '#ref-1', '#the-first-proof-can-be-narrow']) {
  assert.equal(legacyPath(anchor), null);
}
for (const path of ['/projects', '/experiences/', '/blog/example/', '/places/', '/hobbies/']) {
  assert.equal(isPortfolioPath(path), true);
}
for (const path of ['/admin', '/stemina-content-planner/', '/audio/essay.mp3', '/projects/nfa/extra']) {
  assert.equal(isPortfolioPath(path), false);
}
const root = new URL('../', import.meta.url);
for (const path of ['projects/', 'projects/nfa/', 'experiences/', 'blog/', 'places/', 'hobbies/', 'blog/instinct-and-the-internet-we-built-for-ourselves/']) {
  const page = readFileSync(new URL(path + 'index.html', root), 'utf8');
  assert.ok(page.includes('<base href="/">'), path + ' must load assets from the site root');
}
const posts = JSON.parse(readFileSync(new URL('blog-posts.json', root)));
for (const post of posts) assert.ok(existsSync(new URL('blog/' + post.id + '/index.html', root)));
console.log('Clean routes, legacy links, section anchors, and static entry points passed.');

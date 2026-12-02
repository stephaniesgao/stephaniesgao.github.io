const sections = new Set(['home', 'projects', 'experiences', 'blog', 'places', 'hobbies']);

export function routeParts(pathname) {
  const parts = pathname.split('/').filter(Boolean);
  return parts.length ? parts : ['home'];
}

export function isPortfolioPath(pathname) {
  const [section, slug, extra] = routeParts(pathname);
  return sections.has(section) && !extra && (!slug || section === 'projects' || section === 'blog');
}

export function legacyPath(hash) {
  const value = hash.replace(/^#/, '');
  if (!value || !isPortfolioPath('/' + value)) return null;
  return value === 'home' ? '/' : '/' + value.replace(/\/$/, '') + '/';
}

export function migrateLegacyRoute() {
  const path = legacyPath(location.hash);
  if (!path) return false;
  history.replaceState(null, '', path + location.search);
  return true;
}

"use strict";
function createDirectory(data) {
  const groups = ["Job sources", "Hiring tools", "Public portals", "Guides & tools"];
  const normalize = (s) =>
    s
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "");
  const slug = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, "-");
  const unique = (items) => [...new Set(items)].sort();
  const markets = data.countries;
  const rows = data.resources.map((r) => {
    const { group, audience } = data.categories[r.type];
    const locations = r.markets.map((code) => markets[code]);
    const search = normalize(
      [
        r.name,
        r.url,
        r.summary,
        r.type,
        r.access,
        group,
        audience,
        ...r.tags,
        ...r.aliases,
        ...(r.board_hosts || []),
        ...r.languages,
        ...r.markets,
        ...locations.flatMap((c) => [c.name, c.region, ...c.aliases]),
      ].join(" "),
    );
    return { ...r, group, audience, search, market: locations.map((c) => c.name).join(", ") };
  });
  const options = {
    type: unique(rows.map((r) => r.type)),
    country: Object.keys(markets).sort((a, b) => markets[a].name.localeCompare(markets[b].name)),
    lang: unique(rows.flatMap((r) => r.languages)),
    access: unique(rows.map((r) => r.access)),
    audience: unique(rows.map((r) => r.audience)),
    collection: unique(rows.flatMap((r) => r.tags)),
    group: groups,
    sort: ["base", "asc", "desc", "type"],
    open: rows.map((r) => r.id),
  };
  function read(query) {
    const decoded = new URLSearchParams(query);
    const state = {
      q: (decoded.get("q") || "").slice(0, 120),
      page: Math.max(1, parseInt(decoded.get("page"), 10) || 1),
    };
    for (const [key, allowed] of Object.entries(options)) {
      const requested = decoded.get(key);
      state[key] = allowed.find((s) => requested === s || requested === slug(s)) || "";
    }
    state.sort ||= "base";
    return state;
  }
  function encode(state) {
    const params = new URLSearchParams();
    for (const [key, value] of Object.entries(state)) {
      if (!value || (key === "page" && value === 1) || (key === "sort" && value === "base")) continue;
      params.set(key, key === "country" || key === "q" || key === "page" ? value : slug(value));
    }
    return params.toString();
  }
  function filter(s, saved) {
    // A standalone uppercase market code must not match another market’s domain.
    const query = s.q.trim();
    const code = /^[A-Z]{2}$/.test(query) && markets[query] ? query : "";
    const terms = code ? [] : normalize(query).split(/\s+/).filter(Boolean);
    const list = rows.filter(
      (r) =>
        (!saved || saved.has(r.id)) &&
        (!s.type || r.type === s.type) &&
        (!s.country || r.markets.includes(s.country)) &&
        (!code || r.markets.includes(code)) &&
        (!s.group || s.group === r.group) &&
        (!s.lang || r.languages.includes(s.lang)) &&
        (!s.access || r.access === s.access) &&
        (!s.audience || r.audience === s.audience) &&
        (!s.collection || r.tags.includes(s.collection)) &&
        terms.every((q) =>
          /^[a-z]{2}$/.test(q) ? r.search.split(/[^a-z0-9]+/).includes(q) : r.search.includes(q),
        ),
    );
    const alpha = (a, b) => a.name.localeCompare(b.name, "en");
    if (s.sort === "asc") list.sort(alpha);
    if (s.sort === "desc") list.sort((a, b) => alpha(b, a));
    if (s.sort === "type") list.sort((a, b) => a.type.localeCompare(b.type) || alpha(a, b));
    return list;
  }
  function identify(input) {
    const raw = input.trim();
    if (!raw || /\s|\\/.test(raw)) return null;
    try {
      const url = new URL(/^https?:\/\//i.test(raw) ? raw : "https://" + raw);
      if (url.username || url.password || url.port) return null;
      return rows.find((r) => r.board_hosts?.includes(url.hostname)) || null;
    } catch {
      return null;
    }
  }
  return { rows, groups, options, markets, read, encode, filter, identify };
}
if (typeof module !== "undefined") module.exports = { createDirectory };

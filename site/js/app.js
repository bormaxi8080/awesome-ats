"use strict";
(() => {
  const root = document.getElementById("atsAtlas");
  const el = (id) => document.getElementById("ats" + id);
  const data = window.catalog;
  const directory = createDirectory(data);
  const { rows, groups: families, options, markets } = directory;
  const byId = new Map(rows.map((r) => [r.id, r]));
  const references = new Map(data.references.map((r) => [r.id, r]));
  const repo = "https://github.com/bormaxi8080/awesome-ats/blob/main/";
  const esc = (s) =>
    String(s)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");
  const link = (href, text) =>
    `<a href="${esc(href)}" target="_blank" rel="noopener noreferrer">${esc(text)} ↗</a>`;
  const tones = ["var(--lime)", "var(--sky)", "var(--apricot)", "var(--lilac)"];
  const icon = (d, w = 16, fill = "none") =>
    '<svg aria-hidden="true" width="' +
    w +
    '" height="' +
    w +
    '" viewBox="0 0 24 24" fill="' +
    fill +
    '" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8"><path d="' +
    d +
    '"/></svg>';
  const down = icon("M6 9l6 6 6-6", 15);
  root.querySelectorAll(".picker").forEach((node) => node.insertAdjacentHTML("beforeend", down));
  const counts = families.map((_, i) => rows.filter((r) => r.group === families[i]).length);
  el("Total").textContent = rows.length;
  let angle = 0;
  const ticks = Array.from(
    { length: 80 },
    (_, i) =>
      '<path d="M100 2v' +
      (i % 5 === 0 ? 7 : 3) +
      '" stroke="var(--edge)" stroke-width="' +
      (i % 5 === 0 ? 1.6 : 1) +
      '" transform="rotate(' +
      4.5 * i +
      ' 100 100)"/>',
  ).join("");
  const arcs = counts
    .map((n, i) => {
      const len = (n / rows.length) * 100;
      const arc =
        '<circle data-arc="' +
        i +
        '" cx="100" cy="100" r="78" fill="none" stroke="' +
        tones[i] +
        '" stroke-width="12" pathLength="100" stroke-dasharray="' +
        (len - 0.85) +
        " " +
        (100 - len + 0.85) +
        '" transform="rotate(' +
        (angle - 88.47) +
        ' 100 100)"/>';
      angle += len * 3.6;
      return arc;
    })
    .join("");
  el("Wheel").innerHTML =
    ticks + '<circle cx="100" cy="100" r="64" stroke="var(--rule)" fill="none"/>' + arcs;
  el("Legend").innerHTML = families
    .map(
      (f, i) =>
        '<button data-cat="' +
        i +
        '" style="--tone:' +
        tones[i] +
        '"><span>' +
        esc(f) +
        "</span><b>" +
        counts[i] +
        "</b></button>",
    )
    .join("");

  let state = directory.read(location.search);
  let only = false;
  let saved = new Set();
  const storageKey = "awesome-ats:saved:v1";
  try {
    saved = new Set(JSON.parse(localStorage.getItem(storageKey) || "[]").filter((id) => byId.has(id)));
  } catch {}
  const controls = {
    Market: "country",
    Kind: "type",
    Lang: "lang",
    Access: "access",
    Audience: "audience",
  };
  const label = (v) =>
    ({
      "ats-portals": "ATS & portals",
      "osint-media": "OSINT & media",
      "start-me": "Start.me",
      "central-asia": "Central Asia",
      "telegram": "Telegram jobs",
      "ru-regions": "Russia · Regions",
      "ru-internships-abroad": "Стажировки вне РФ",
      "ru-remote-abroad": "Удалёнка вне РФ",
      "ru-cities-abroad": "Города вне РФ",
      "ru-specialties-abroad": "Отрасли вне РФ",
      "ru-world": "Русский · Мир",
      "russian-abroad": "Russian outside RU",
      "russian-language": "Russian · Русский",
      "browse-without-login": "Public browsing",
      "on-site": "On-site",
      "public-sector": "Public sector",
    })[v] || v[0].toUpperCase() + v.slice(1).replaceAll("-", " ");
  for (const [id, key] of Object.entries(controls)) {
    el(id).innerHTML =
      '<option value="">All ' +
      {
        country: "markets",
        type: "types",
        lang: "languages",
        access: "access levels",
        audience: "audiences",
      }[key] +
      "</option>" +
      options[key]
        .map(
          (v) =>
            `<option value="${esc(v)}">${esc(key === "country" ? markets[v].name : label(v))}</option>`,
        )
        .join("");
    el(id).onchange = (e) => change({ [key]: e.target.value });
  }
  const picks = options.collection;
  el("Picks").innerHTML = picks
    .map(
      (p) =>
        `<button class="shortcut" data-pick="${esc(p)}"><i></i>${esc(label(p))}<b>${rows.filter((r) => r.tags.includes(p)).length}</b></button>`,
    )
    .join("");
  const size = 12;
  function connection(r) {
    const links = data.relationships
      .filter((e) => e.from === r.id || e.to === r.id)
      .map((e) => {
        const forward = e.from === r.id;
        const key = forward ? e.to : e.from;
        if (references.has(key)) {
          const ref = references.get(key);
          return link(ref.url, ref.name);
        }
        return `<button data-related="${key}">${esc(forward ? e.label : "Related")} → ${esc(byId.get(key).name)}</button>`;
      });
    if (r.source) {
      const ref = references.get(r.source);
      links.push(link(ref.url, ref.name));
    }
    return links.join(" ");
  }
  const comparison = new Set();
  function panel(mode) {
    const p = el("Panel");
    if (mode === p.dataset.mode && !p.hidden) mode = "";
    p.hidden = !mode;
    p.dataset.mode = mode;
    p.replaceChildren();
    if (mode === "map") {
      showMap(
        p,
        directory,
        esc,
        (country) => {
          clear();
          change({ country });
          panel("");
          el("Count").scrollIntoView({ block: "start" });
        },
        state.country,
      );
    }
    if (mode === "trace") {
      p.innerHTML = `<div class="line"><h2>Identify a hosting platform</h2><button class="textlink" data-close="panel">Close</button></div>
       <p>Use a public listing URL or hostname. The lookup stays on this device. A host match cannot verify a job or employer.</p>
       <label class="lookup"><input id="atsTrace" type="text" autocomplete="off" spellcheck="false" autocapitalize="none" aria-label="Public job board URL or host" placeholder="jobs.ashbyhq.com" maxlength="2048"></label>
       <div id="atsTraceResult" class="journeys" aria-live="polite"></div>
       ${link(repo + "catalog/career-pages.md#identify-a-hosted-board", "Known hosts and examples")}`;
      const input = el("Trace");
      input.focus();
      input.oninput = () => {
        const result = directory.identify(input.value);
        el("TraceResult").innerHTML = !input.value.trim()
          ? ""
          : result
            ? `<button data-related="${result.id}">View ${esc(result.name)} →</button>`
            : "No exact match. Check the employer’s careers page.";
      };
    }
    if (mode === "news") {
      p.innerHTML =
        '<div class="line"><h2>What’s new</h2><button class="textlink" data-close="panel">Close</button></div>' +
        data.changes
          .map(
            (c) =>
              `<article><h3>${esc(c.date)} · ${esc(c.title)}</h3><p>${esc(c.text)}</p><div class="journeys">${c.ids.map((id) => `<button data-related="${id}">${esc(byId.get(id).name)}</button>`).join("")}</div></article>`,
          )
          .join("");
    }
  }
  function details(r) {
    const status = data.observations?.destinations[r.url.split("#")[0]];
    const observation = {
      ok: "Reachable",
      redirect: "Redirected",
      review: "Needs browser review",
      broken: "Check failed",
    }[status];
    return `<div class="details"><p>${esc(r.summary)}</p>
 <div class="address">${link(r.url, r.url)}</div>
 <div class="meta">${esc([r.audience, r.market, ...r.languages, "Access · " + r.access].filter(Boolean).join(" · "))}</div>
 ${r.aliases.length ? "<div>Also indexed as " + esc(r.aliases.join(", ")) + "</div>" : ""}
 ${r.notes ? '<div class="caution">' + esc(r.notes) + "</div>" : ""}
 ${r.board_hosts ? "<div>Public hosts · " + esc(r.board_hosts.join(", ")) + "</div>" : ""}
 <div class="related">${connection(r)}</div>
 <div class="meta">HTTP · ${observation ? observation + " · " + esc(data.observations.checked_at.slice(0, 10)) + " UTC" : "No recorded check"}</div>
 <div class="meta">${r.review ? esc(r.review.date + " · " + r.review.scope) : "Editorial review date unrecorded"}</div>
 <div class="related"><button data-compare="${r.id}" ${comparison.size === 4 && !comparison.has(r.id) ? "disabled" : ""}>${comparison.has(r.id) ? "Remove from comparison" : comparison.size === 4 ? "Comparison full" : "+ Compare"}</button>${link(repo + "catalog/" + r.section + ".md", "Read section")} <a href="./resources/${r.id}/">Profile</a> <a href="?open=${r.id}">Permalink</a></div></div>`;
  }
  function item(r) {
    const open = state.open === r.id,
      marked = saved.has(r.id);
    return `<div class="item" data-open="${open}"><div class="entry">
 <button class="expand" data-openid="${r.id}" aria-expanded="${open}">
 <span class="tag" style="--tone:${tones[families.indexOf(r.group)]}">${esc(r.type)}</span>
 <span class="identity"><span class="rname">${esc(r.name)}</span><span class="host">${esc(new URL(r.url).hostname.replace(/^www[.]/, ""))}</span></span>
 <span class="where">${esc(r.market)}</span><span class="chev">${down}</span></button>
 <button class="ico save" aria-label="${marked ? "Unsave" : "Save"} ${esc(r.name)}" aria-pressed="${marked}" data-save="${r.id}">${icon("M6 4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17l-6-4-6 4z", 17, marked ? "currentColor" : "none")}</button>
 </div>${open ? details(r) : ""}</div>`;
  }
  function draw() {
    const list = directory.filter(state, only ? saved : null);
    const n = list.length,
      max = Math.max(1, Math.ceil(n / size));
    if (state.open) {
      const index = list.findIndex((r) => r.id === state.open);
      if (index >= 0) state.page = Math.floor(index / size) + 1;
      else state.open = "";
    }
    state.page = Math.min(max, Math.max(state.page, 1));
    const start = (state.page - 1) * size;
    el("Query").value = state.q;
    el("Sort").value = state.sort;
    for (const [id, key] of Object.entries(controls)) el(id).value = state[key];
    el("All").setAttribute("aria-pressed", !only);
    el("Fav").setAttribute("aria-pressed", only);
    el("NSaved").textContent = saved.size;
    for (const b of root.querySelectorAll("[data-cat]"))
      b.setAttribute("aria-pressed", families[b.dataset.cat] === state.group);
    for (const b of root.querySelectorAll("[data-arc]"))
      b.style.opacity = !state.group || families[b.dataset.arc] === state.group ? "1" : ".2";
    for (const b of root.querySelectorAll("[data-view]"))
      b.setAttribute("aria-pressed", b.dataset.view === (root.dataset.density || "normal"));
    for (const b of root.querySelectorAll("[data-pick]")) {
      const active = b.dataset.pick === state.collection;
      b.setAttribute("aria-pressed", active);
      b.querySelector("i").innerHTML = active ? icon("M5 12l5 5 9-10", 13) : "";
    }
    root.querySelector(".export").hidden = !n;
    showComparison(
      el("Compare"),
      [...comparison].map((id) => byId.get(id)),
      esc,
      link,
    );
    el("Count").textContent = n + (only ? " saved" : "") + (n === 1 ? " resource" : " resources");
    el("Chips").innerHTML = ["group", "collection", ...Object.values(controls)]
      .filter((k) => state[k])
      .map((k) => {
        const title = esc(k === "country" ? markets[state[k]].name : label(state[k]));
        return `<button data-remove="${k}" aria-label="Clear ${title}">${title}${icon("M6 6l12 12M18 6 6 18", 12)}</button>`;
      })
      .join("");
    const empty = only && !saved.size;
    el("Matches").innerHTML = n
      ? list
          .slice(start, start + size)
          .map(item)
          .join("")
      : `<div class="empty">${empty ? "Your saved list is empty." : "No matches with recorded metadata."}<button class="textlink" data-empty="yes">${empty ? "Browse catalogue" : "Clear filters"}</button></div>`;
    el("Page").hidden = !n;
    el("Index").textContent = state.page + " / " + max;
    el("Range").textContent = start + 1 + "–" + Math.min(start + size, n) + " of " + n;
    el("Prev").disabled = state.page === 1;
    el("Next").disabled = state.page === max;
    const query = only ? "" : directory.encode(state);
    if (location.protocol !== "file:")
      history.replaceState(null, "", location.pathname + (query ? "?" + query : ""));
  }
  function change(patch) {
    Object.assign(state, { page: 1, open: "" }, patch);
    draw();
  }
  function clear(showSaved = false) {
    state = directory.read("");
    only = showSaved;
  }
  el("Query").oninput = (e) => change({ q: e.target.value });
  el("Sort").onchange = (e) => change({ sort: e.target.value });
  root.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b || b.disabled) return;
    const d = b.dataset;
    if (d.export) {
      download(directory.filter(state, only ? saved : null), d.export);
      root.querySelector(".export").open = false;
      return;
    }
    if (d.close === "panel") return panel("");
    if (b === el("News")) return panel("news");
    if (d.go === "country") return panel("map");
    if (d.go === "trace") return panel("trace");
    if (d.close === "comparison") comparison.clear();
    else if (d.compare) {
      if (comparison.has(d.compare)) comparison.delete(d.compare);
      else if (comparison.size < 4) comparison.add(d.compare);
      draw();
      if (comparison.size) el("Compare").scrollIntoView({ block: "nearest" });
      return;
    } else if (b === el("Clear")) clear(only);
    else if (b === el("All")) clear();
    else if (b === el("Fav")) clear(true);
    else if (d.empty) clear(only && saved.size > 0);
    else if (b === el("Next") || b === el("Prev")) {
      change({ page: state.page + (b === el("Next") ? 1 : -1) });
      el("Count").scrollIntoView({ block: "start" });
      return;
    } else if (d.go) {
      clear();
      change(
        {
          jobs: { audience: "Candidates" },
          ats: { type: "ATS" },

          guides: { type: "Directory" },
        }[d.go],
      );
      return;
    } else if (d.view) root.dataset.density = d.view;
    else if (d.cat !== undefined)
      return change({ group: families[d.cat] === state.group ? "" : families[d.cat] });
    else if (d.pick) return change({ collection: state.collection === d.pick ? "" : d.pick });
    else if (d.remove) return change({ [d.remove]: "" });
    else if (d.openid) state.open = state.open === d.openid ? "" : d.openid;
    else if (d.save) {
      if (saved.has(d.save)) saved.delete(d.save);
      else saved.add(d.save);
      try {
        localStorage.setItem(storageKey, JSON.stringify([...saved]));
      } catch {
        el("NSaved").title = "Saved for this session only";
      }
    } else if (d.related) {
      panel("");
      clear();
      state.open = d.related;
    } else return;
    draw();
    for (const key of ["openid", "save", "related"]) {
      if (!d[key]) continue;
      const button = root.querySelector(`[data-${key === "save" ? "save" : "openid"}="${d[key]}"]`);
      button?.focus({ preventScroll: key !== "related" });
      if (key === "related") button?.scrollIntoView({ block: "center" });
    }
  });
  document.addEventListener("click", (e) => {
    if (!e.target.closest(".export")) root.querySelector(".export").open = false;
  });
  document.addEventListener("keydown", (e) => {
    if (
      e.key === "/" &&
      !e.ctrlKey &&
      !e.metaKey &&
      !e.altKey &&
      !["INPUT", "SELECT", "TEXTAREA"].includes(e.target.tagName)
    ) {
      e.preventDefault();
      el("Query").focus();
    }
  });
  draw();
  if (state.open) root.querySelector('[data-open="true"]')?.scrollIntoView({ block: "center" });
})();

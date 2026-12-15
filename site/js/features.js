"use strict";
function serialize(rows, format) {
  const clean = rows.map(({ search, ...record }) => record);
  if (format === "json") return JSON.stringify(clean, null, 2);
  if (format === "md")
    return (
      clean.map((r) => "- [" + r.name.replace(/[\[\]<>\\]/g, "\\$&") + "](" + r.url + ")").join("\n") + "\n"
    );
  const headers = [
    "id",
    "name",
    "url",
    "type",
    "audience",
    "market",
    "languages",
    "tags",
    "access",
    "summary",
  ];
  const csv = (value) => {
    let text = String(value ?? "");
    if (/^\s*[=+@-]/.test(text)) text = "'" + text;
    return '"' + text.replaceAll('"', '""') + '"';
  };
  return (
    [headers.join(","), ...clean.map((r) => headers.map((key) => csv(r[key])).join(","))].join("\r\n") +
    "\r\n"
  );
}
function download(rows, format) {
  const type = { md: "text/markdown", csv: "text/csv", json: "application/json" }[format];
  const blob = new Blob([serialize(rows, format)], { type: type + ";charset=utf-8" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "awesome-ats." + format;
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 5000);
}
function showMap(panel, directory, esc, onSelect, selected) {
  const { markets, options, rows } = directory;
  const countries = options.country.filter((k) => k.length === 2);
  const count = (code) => rows.filter((r) => r.markets.includes(code)).length;
  const label = (code) => markets[code].name + " · " + count(code);
  const shape = (code, tag) => {
    if (!countries.includes(code)) return "<" + tag + "/>";
    return `<${tag} data-market="${code}" data-level="${Math.min(count(code), 3)}" data-selected="${selected === code}"><title>${esc(label(code))}</title></${tag.split(" ")[0]}>`;
  };
  const land = Object.entries(window.world)
    .map(([code, d]) => shape(code, 'path d="' + d + '"'))
    .join("");
  const islands = [
    ["SG", 851.5, 251],
    ["MU", 712.7, 315.6],
    ["HK", 882.5, 188],
  ];
  const pins = islands.map(([code, x, y]) => shape(code, `circle cx="${x}" cy="${y}" r="5"`)).join("");
  panel.innerHTML = `<div class="line"><h2>Country coverage</h2><button class="textlink" data-close="panel">Close</button></div>
 <div class="map-grid"><div><svg class="world" role="img" aria-label="Resource counts by market. Use the country menu for keyboard access." viewBox="0 0 1080 433">${land}${pins}</svg>
 <div class="legend-row"><span style="--strength:.55">1 resource</span><span style="--strength:.78">2</span><span style="--strength:1">3+</span>Map data · Natural Earth</div></div>
 <div><div id="atsLand" aria-live="polite">Individual markets · ${countries.length}</div>
 <p>Counts cover all resources tagged to each market. A regional listing can cover several countries. Grey areas have no individual tag.</p>
 <select id="atsMarketJump" aria-label="Select a market"><option value="">Choose a market…</option>${countries.map((k) => `<option value="${k}">${esc(label(k))}</option>`).join("")}</select>
 <p>Small markers show Hong Kong, Mauritius and Singapore. Boundaries are illustrative.</p></div></div>`;
  const menu = panel.querySelector("select");
  menu.value = selected || "";
  menu.onchange = () => onSelect(menu.value);
  const map = panel.querySelector("svg");
  map.onmouseover = (e) => {
    const code = e.target.dataset.market;
    if (code) panel.querySelector("#atsLand").textContent = label(code);
  };
  map.onclick = (e) => {
    if (e.target.dataset.market) onSelect(e.target.dataset.market);
  };
}
function showComparison(panel, items, esc, link) {
  panel.hidden = !items.length;
  if (!items.length) {
    panel.innerHTML = "";
    return;
  }
  const cards = items
    .map((r) => {
      const fields = [
        ["Type", r.type],
        ["Audience", r.audience],
        ["Market", r.market],
        ["Language", r.languages.join(", ")],
        ["Access", r.access],
        ["Focus", r.summary],
        ["Review", r.review?.date],
      ];
      return `<article><h3>${esc(r.name)}</h3><dl>${fields.map(([k, v]) => `<dt>${k}</dt><dd>${esc(v || "Unrecorded")}</dd>`).join("")}</dl>${link(r.url, "Official page")}<br><button class="textlink" data-compare="${r.id}">Remove</button></article>`;
    })
    .join("");
  panel.innerHTML = `<div class="line"><h2>Compare · ${items.length} / 4</h2><button class="textlink" data-close="comparison">Clear</button></div><p>${items.length === 4 ? "Remove a selection to add another." : "Add resources from their expanded entries."}</p><div class="compare-grid">${cards}</div>`;
}
if (typeof module !== "undefined") module.exports = { serialize };

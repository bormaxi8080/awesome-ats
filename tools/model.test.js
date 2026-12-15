const assert = require("node:assert/strict");
const test = require("node:test");
const { createDirectory } = require("../site/js/model.js");
const data = require("../_site/catalog.json");
const model = createDirectory(data);
test("curated routes include their primary sources", () => {
  for (const [query, id] of [
    ["country=UG", "fuzu"],
    ["country=SE", "platsbanken"],
    ["collection=start-me", "osintech"],
    ["collection=graduates", "unicef-internships"],
    ["collection=visa-sponsorship", "arbeitnow-sponsorship"],
  ]) {
    assert.ok(model.filter(model.read(query)).some((r) => r.id === id));
  }
});
const hits = (q, saved) => model.filter(model.read(q), saved).map((r) => r.id);
test("search, former names and native scripts", () => {
  for (const q of ["Казахстан", "Қазақстан", "KZ", "Kazakhstan"])
    assert.deepEqual(hits("q=" + q), hits("country=KZ"));
  assert.ok(hits("q=RecruiterBox").includes("trakstar-hire"));
  assert.ok(hits("q=採用").includes("hrmos"));
  assert.ok(hits("q=Start.me").includes("osintech"));
});
test("combine independent filters and saved IDs", () => {
  assert.deepEqual(hits("country=KZ&group=public-portals"), ["enbek"]);
  assert.deepEqual(hits("country=KZ", new Set(["workable"])), []);
  assert.equal(hits("type=aggregator").includes("hiringcafe"), true);
  assert.equal(hits("collection=osint-media").includes("osint-jobs"), true);
});
test("share stable filtered links and drop unknown parameters", () => {
  for (const [key, values] of Object.entries(model.options)) {
    for (const value of values) {
      const state = model.read(new URLSearchParams({ [key]: value }));
      assert.equal(state[key], value);
      assert.deepEqual(model.read(model.encode(state)), state);
    }
  }
  assert.equal(model.encode(model.read("type=xxx&page=-1&open=bogus")), "");
});

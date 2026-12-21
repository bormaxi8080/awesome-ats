const assert = require("node:assert/strict");
const test = require("node:test");
const { createDirectory } = require("../site/js/model.js");
const data = require("../_site/catalog.json");
const model = createDirectory(data);
test("curated routes include their primary sources", () => {
  for (const [query, id] of [
    ["collection=russian-language&type=recruiting-agency", "digitalhr"],
    ["country=RU&type=job-board", "ancor-jobs"],
    ["country=RU&type=job-board", "headhunter-russia"],
    ["country=RU&type=aggregator", "gorodrabot"],
    ["country=RU&type=employer-careers", "vk-careers"],
    ["q=Норильский+никель", "nornickel-careers"],
    ["collection=russian-language", "habr"],
    ["collection=russian-language", "newhr"],
    ["collection=russian-language&type=remote", "remote-job-ru"],
    ["collection=russian-language&type=freelance", "freelance-ru"],
    ["collection=ru-regions&q=Тюмень", "rabota72"],
    ["collection=ru-regions&q=Tyumen", "rabota72"],
    ["collection=ru-regions&type=public", "spb-employment"],
    ["collection=telegram&q=@product_jobs", "tg-product-jobs"],
    ["type=telegram-channel&lang=Russian", "tg-textodromo"],
    ["collection=remote&type=telegram-channel", "tg-python-vakansii-jobs"],
    ["collection=russian-abroad&country=BY", "praca-by"],
    ["collection=russian-abroad&country=MD", "delucru"],
    ["collection=russian-abroad&country=KG", "headhunter-kyrgyzstan"],
    ["collection=russian-abroad&country=TJ", "korgar"],
    ["collection=russian-abroad&country=TM", "flagma-tm"],
    ["collection=russian-abroad&country=GE", "hr-ge"],
    ["collection=russian-abroad&country=AM", "staff-am"],
    ["collection=russian-abroad&country=AZ", "headhunter-azerbaijan"],
    ["collection=russian-abroad&country=KZ", "enbek"],
    ["collection=russian-abroad&country=UZ", "ish-uz"],
    ["country=GE&type=aggregator", "findjobs-ge"],
    ["country=KG&type=aggregator", "staffing-kg"],
    ["collection=russian-abroad&type=aggregator", "belmeta"],
    ["q=staffing.kz/kg", "staffing-kg"],
    ["collection=russian-abroad&type=recruiting-agency&country=GE", "ecom-group-ge"],
    ["collection=russian-abroad&type=recruiting-agency&country=TJ", "branson-central-asia"],
    ["collection=russian-abroad&type=telegram-channel&country=GE", "tg-gruziabat-vakansii"],
    ["collection=telegram&q=@tashjobs", "tg-tashjobs"],
    ["collection=telegram&q=Кишинев", "tg-muncainchisinau"],
    ["country=TM&type=employer-careers", "telecom-tm"],
    ["country=GE&type=employer-careers", "andersen-ge"],
    ["collection=russian-abroad&type=employer-careers", "uzum-uz"],
    ["collection=graduates&country=GE", "andersen-trainee"],
    ["collection=ru-internships-abroad&country=KG", "dcb-bilim"],
    ["collection=graduates&country=TM", "nexia-intern"],
    ["collection=ru-remote-abroad&country=GE", "findjobs-ge"],
    ["collection=russian-abroad&type=freelance&country=AM", "anqello-am"],
    ["collection=ru-remote-abroad&country=TM", "hh-remote-tm"],
    ["collection=ru-cities-abroad&q=Гродно", "myjob-grodno"],
    ["collection=ru-cities-abroad&q=Bălți", "zarplata-md"],
    ["collection=ru-cities-abroad&q=Гянджа", "headhunter-azerbaijan"],
    ["collection=ru-cities-abroad&q=Batumi", "jobox-ge"],
    ["collection=ru-cities-abroad&q=Қарағанды", "kaspi-jumys"],
    ["collection=ru-specialties-abroad&q=туризм", "findjobs-ge"],
    ["collection=ru-specialties-abroad&q=банки", "banks-kg"],
    ["collection=ru-specialties-abroad&q=медицина", "hrx-az"],
    ["collection=ru-world&q=ОАЭ", "friends-dubai"],
    ["collection=ru-world&q=Белград", "radim-rs"],
    ["collection=ru-world&q=Пхукет", "gogo-phuket"],
    ["collection=ru-world&q=@cyithr", "tg-cyithr"],
    ["collection=ru-world&q=Черногория", "monte-work"],
    ["collection=ru-world&q=Việt Nam", "eno-vn"],
    ["country=UG", "fuzu"],
    ["country=SE", "platsbanken"],
    ["collection=start-me", "osintech"],
    ["collection=graduates", "unicef-internships"],
    ["collection=graduates&lang=Russian", "futuretoday"],
    ["collection=graduates&country=RU", "vk-internships"],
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

const { serialize } = require("../site/js/features.js");
test("exports use filtered resources, remove internal search fields and quote cells", () => {
  const selected = model.filter(model.read("country=KZ"));
  const json = JSON.parse(serialize(selected, "json"));
  assert.deepEqual(json.map((r) => r.id), [
    "enbek",
    "headhunter-kazakhstan",
    "tg-it-vacancy-relocation",
    "rabota-kz",
    "qyzmet",
    "finder-kz",
    "staffing-kz",
    "ancor-kz",
    "ancor-kz-jobs",
    "branson-central-asia",
    "tg-jobkz-1",
    "tg-alajob",
    "kaspi-kz",
    "kolesa-kz",
    "baiterek-kz",
    "alina-kz",
    "efes-kz",
    "andersen-trainee",
    "kolesa-academy",
    "baiterek-practice",
    "alina-talent-lab",
    "efes-students",
    "freelance-kz",
    "erkin-work",
    "chikchirik",
    "ekaraganda",
    "kaspi-jumys",
    "fssa-rotations",
    "workbench-kz",
    "taylor-kz",
  ]);
  assert.ok(!("search" in json[0]));
  assert.match(serialize(selected, "md"), /\[Enbek\]/);
  assert.ok(serialize([{ name: '=SUM(1,2)"' }], "csv").includes('"\'=SUM(1,2)"""'));
});
test("all countries have geometry or labelled marker coordinates", () => {
  global.window = {};
  require("../site/assets/world.js");
  const missing = model.options.country.filter((code) => code.length === 2 && !window.world[code]);
  assert.deepEqual(missing.sort(), ["HK", "MU", "SG"]);
});

test("work settings and access flags describe recorded features", () => {
  assert.ok(hits("collection=hybrid&access=paid").includes("flexjobs"));
  assert.ok(hits("collection=on-site&access=free").includes("hiringcafe"));
  assert.ok(!hits("access=free").includes("zeroghostjobs"));
});

test("exact public hosting domains only", () => {
  assert.equal(model.identify("https://JOBS.ASHBYHQ.COM/org/?id=123").id, "ashby");
  assert.equal(model.identify("jobs.eu.lever.co").id, "lever");
  for (const raw of [
    "jobs.lever.co.example.org",
    "https://other.example@jobs.lever.co",
    "invalid input",
    "ftp://jobs.lever.co",
    "jobs.lever.co:8888",
  ])
    assert.equal(model.identify(raw), null);
});

test("Russian editions and the Russian market filter independently", () => {
  const editions = hits("collection=russian-language");
  assert.deepEqual(editions, hits("lang=Russian"));
  assert.ok(editions.includes("enbek"));
  assert.ok(!hits("country=RU").includes("enbek"));
  assert.ok(hits("country=RU").includes("habr-career"));
  assert.ok(hits("q=Россия").includes("huntflow"));
  assert.deepEqual(hits("q=huntflow.ai"), ["huntflow"]);
});

test("Russian-language sources outside Russia have explicit market coverage", () => {
  const sources = model.filter(model.read("collection=russian-abroad"));
  for (const row of sources) {
    assert.ok(row.languages.includes("Russian"), row.id);
    assert.ok(row.markets.length && !row.markets.includes("RU"), row.id);
  }
  assert.ok(hits("q=KG").includes("staffing-kg"));
  assert.ok(!hits("q=KZ").includes("staffing-kg"));
  assert.ok(hits("q=staffing.kz").includes("staffing-kg"));
});

test("student programs have market coverage and employer links stay local", () => {
  const programs = model.filter(model.read("collection=ru-internships-abroad"));
  const markets = new Set(programs.flatMap((r) => r.markets));
  for (const code of ["AM", "AZ", "BY", "GE", "KG", "KZ", "MD", "TJ", "TM", "UZ"]) {
    assert.ok(markets.has(code), code);
    assert.ok(hits("country=" + code + "&type=employer-careers").length, code);
  }
  for (const program of programs) {
    assert.ok(program.tags.includes("graduates") && program.tags.includes("russian-abroad"));
    for (const link of data.relationships.filter((e) => e.to === program.id)) {
      const source = data.resources.find((r) => r.id === link.from);
      if (source.type === "Employer careers") {
        assert.ok(source.markets.some((c) => program.markets.includes(c)), program.id);
      }
    }
  }
});

test("remote, freelance, city and sector searches cover all ten markets", () => {
  for (const query of [
    "collection=ru-remote-abroad",
    "collection=russian-abroad&type=freelance",
    "collection=ru-cities-abroad",
    "collection=ru-specialties-abroad",
  ]) {
    const sources = model.filter(model.read(query));
    assert.ok(sources.every((r) => r.tags.includes("russian-abroad")), query);
    for (const code of ["AM", "AZ", "BY", "GE", "KG", "KZ", "MD", "TJ", "TM", "UZ"]) {
      assert.ok(hits(query + "&country=" + code).length, query + " " + code);
    }
  }
});

test("Russian-language world collection supports country and source filters", () => {
  const query = "collection=ru-world";
  const countries = "RS ME BG PL CZ RO LV LT EE DE NL PT ES CY TR IL AE TH ID VN US CA";
  for (const code of countries.split(" ")) {
    assert.ok(hits(query + "&country=" + code).length, code);
  }
  for (const row of model.filter(model.read(query))) {
    assert.ok(row.tags.includes("russian-abroad"), row.id);
    assert.ok(row.languages.includes("Russian"), row.id);
    assert.ok(row.markets.every((c) => countries.split(" ").includes(c)), row.id);
  }
  assert.ok(hits(query + "&country=NL&type=recruiting-agency").includes("nieuwe-werkers"));
  assert.ok(hits(query + "&country=CA&type=telegram-channel").includes("tg-vacanciesincanada"));
});

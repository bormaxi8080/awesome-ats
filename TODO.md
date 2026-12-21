# Research backlog

Record evidence and date before changing market, language or access fields. Leave unsupported fields unknown. Keep the historical archive intact.

## Roadmap after stage 7

The baseline at `2026-12-21.21` is 443 resources across 62 markets. Of the 278 Russian-language resources, 191 cover 32 markets outside Russia. Stage 7 added 50 resources across 22 countries. Keep reviewing the deferred links below.

Start the critical link checks from stage 14 before the next expansion. Keep the stage numbers for tracking. The estimates below count new resources after verification and deduplication. Use 500+, 750+ and eventually 1,000+ as planning milestones. Never fill a quota with duplicates or unverified entries.

### Collections

- [ ] **8 · International remote work and freelance** (+35–50). Build a Global Remote collection. Separate worldwide roles from EMEA, EU, APAC and Americas restrictions. Cover contracting, freelance, part-time, project work, asynchronous teams and published pay. Record eligible locations, time zones and required overlap only when stated.
- [ ] **9 · Direct employer portals** (+50–80). Find official careers pages for major technology companies, banks, fintech, telecom, cybersecurity, e-commerce, AI and data science, consulting, industry and energy. Connect each employer to verified ATS listings. Distinguish office locations from hiring markets. Use the employer research below to identify candidates.
- [ ] **10 · Specialist boards** (+40–60). Cover cybersecurity, OSINT and threat intelligence, digital forensics, AI, ML and data science, finance, AML, KYC and compliance, law and LegalTech, game development, design and creative work, marketing, PR and sales, medicine and pharmaceuticals, research and education, engineering and manufacturing, NGOs and international organizations.
- [ ] **11 · Relocation and visa sponsorship** (+25–40). Track sponsorship, relocation packages, work permit assistance, remote-first teams, English-speaking and Russian-speaking roles, and acceptance of international applicants separately. Cite the scope and date of each benefit. Check whether it applies to a specific vacancy or the whole employer.
- [ ] **12 · Candidate tools and AI services** (+30–50). Include résumé builders, ATS compatibility checks, résumé tailoring, cover letters, application trackers, interview preparation, salary research, employer reviews and fraud checks. Describe cost, account requirements and document uploads for each feature.
- [ ] **13 · OSINT and hard-to-find vacancies** (+20–35). Document public ATS searches, reusable Google, Bing and DuckDuckGo queries, discovery of employer career pages and RSS monitoring. Cover public company records, legal entity checks, name changes, acquisitions and warning signs of recruitment fraud.

### Engineering and product priorities

- [ ] **14 · Critical** — Review existing link-check workflows and schedule recurring checks for every active destination. Record last check date, scope, final URL and result per card. Distinguish timeouts, rate limits, login walls, empty results and redirects to unrelated markets. Queue uncertain results for manual review and retain verification history.
- [ ] **14 · High** — Detect duplicates, aliases, domain changes and broken relationships. Compare normalized URLs and product identity. Review matches before merging, preserve stable IDs and keep an audit trail.
- [ ] **15 · High** — Localize the complete web interface in Russian and English. Add country and profession pages and filters for vacancy language and eligibility by country. Distinguish interface language, posting language and working language. Keep unknown values visible.
- [ ] **15 · Medium** — Extend saved items into user collections. Add RSS for new resources, market coverage statistics and a documented public JSON API. Reuse existing exports and test saved links and filter combinations.
- [ ] **15 · Low** — Evaluate an installable PWA and offline browsing with a visible snapshot date and refresh behavior.

### Requirements for every implementation stage

- [ ] Check the current branch, release convention and CodeBase Memory index before structural work. Connect or refresh the index as needed. Keep local graph files out of the repository.
- [ ] Follow [contribution rules](CONTRIBUTING.md) and [data conventions](data/README.md). Audit existing cards, earlier names and domains first. Keep one primary entry per product and link alternate editions, filtered searches and related services from it.
- [ ] Verify every destination before inclusion and recheck the built URLs. Inspect content, language, location, restrictions and recent postings. For Telegram, review the public feed and ownership. Record evidence and date, preserve unknowns and put blocked or stale candidates in the manual queue.
- [ ] If interactive browsing is needed, use a separate DuckDuckGo window on the secondary monitor. Leave existing windows and tabs untouched and close the work window when finished.
- [ ] Follow the OSINTech brand guide in `bormaxi8080/osintech-brand` for web, documentation and visual changes. Check responsive layouts, keyboard navigation, search aliases, map coverage and exports where affected.
- [ ] Follow project versioning. Update VERSION, CHANGELOG, web history, README counts and this backlog for each release. Rebuild generated pages from source. Preserve the archive and migration ledger.
- [ ] Run validation, link checks, Python and JavaScript tests, WebKit and brand checks. Commit and push each completed stage to GitHub. Confirm Actions succeeded and compare the published catalogue with the local build.

## Research leads for future review

These links come from a submitted research note. Dates, sizes, access conditions and selection criteria below are claims to verify. On 2026-12-21 all 21 submitted URLs returned HTTP 200. This check covered page responses only. Table rows, form availability and post contents remain unverified.

### Standalone Airtable review

- [ ] Inspect the [separately submitted Airtable view](https://airtable.com/appQWRUJA8s7JBJHn/shrMHsqzD0ZqyPEk1/tbl1pl43Iie3wA76Z/viw6F0Nb6DOmFq8mP). Record the table name, purpose, available fields, row access, filters, update date and unique resources. Compare it with the 900-resource view below. They share a base and share ID but have different table and view IDs. Keep both tasks open until the contents are compared.

### NEWHR and Hello New Job employer research

- [ ] Review the supplied account of Kira Kuzmenko’s research into international technology companies with Russian-speaking or Eastern European roots. Start with the [400-company project page](https://hellonewjob.org/post/400-companies-from-hellonewjob). Compare the editions below, document additions and removals and verify whether the rows are readable beyond the title or embed.

| Reported release | Reported size | Source to inspect |
| --- | ---: | --- |
| March 2023 | 50 | [Airtable](https://airtable.com/shr79MvPTcBBOmNaM/tbl7NmlBT3u4aOseY/viwnKTrMx76CTLXC7) |
| April 2023 | 200 | [Airtable](https://airtable.com/apprBJ9l2CVkioJ8I/shr1aPoPcWthHqCxB/tblk3YFaWOqtMnb7R/viwA0vLlAS21vkGv0) |
| September 2023 | 300 | [Airtable](https://airtable.com/appd3bITXfTJ1Dg81/shrIzetdwN2GQZ5dJ/tbl6vqeIRroSvCI7a/viwmsXkTvv0qezdvj) |
| January 2024 | 400 | [Airtable embed](https://airtable.com/embed/appeUaq03QhH6Nx3v/shrUNL8lG6zekaNqi) |
| October 2024 | 500+ | [Email request page](https://hellonewjob.org/#500companies) |

- [ ] Look for an official public link to the 500+ edition and any later release. The submitted note did not confirm full row access for the four earlier editions, a public URL for the 500+ table or the Facebook source. Record access limits without submitting contact details.
- [ ] Cross-check Kira’s posts against the release dates and counts. Review [18 April 2023, 200 companies](https://t.me/kirafound/1009), the [LinkedIn post](https://ru.linkedin.com/posts/kirakuzmenko_200-русскоязычных-компаний-вышедших-на-мировой-activity-7054102285273939968-u2wt), [15 September 2023, 300 companies](https://t.me/kirafound/1276), [18 December 2023, project overview](https://t.me/kirafound/1441), [1 July 2024, global tech jobs](https://t.me/kirafound/1699), [13 August 2024, 400 companies](https://t.me/kirafound/1765) and [24 July 2025, 500 companies](https://t.me/kirafound/2088).
- [ ] Read the [NEWHR methodology on VC.ru, 19 April 2023](https://vc.ru/hr/670182-spisok-200-russkoyazychnyh-kompaniy-vyshedshih-na-mirovoy-rynok-opisanie-rynkov-produktov-i-napravleniy) and team announcements for [50](https://t.me/hellonewjob/11), [200](https://t.me/newhr/233) and [500+ employers](https://t.me/hellonewjob/590). Check how public sources, founder or management background and the share of Russian-speaking staff informed selection. Verify working language independently.
- [ ] For each candidate, compare company and product names, markets, countries, industries, business lines, technology stack, hiring specialties, remote policies and current vacancies with official sources. Find the direct careers page and ATS, check for rebrands and duplicates, and record evidence before stage 9.

### Hello New Job worldwide job search directory

- [ ] Review the [900-resource Airtable view](https://airtable.com/appQWRUJA8s7JBJHn/shrMHsqzD0ZqyPEk1/tblvIBp9Y86Xae4k5/viwpcGOZ7CoxupF7B), [project description](https://hellonewjob.org/post/900job-boards-by-hello-new-job) and [collection methodology](https://t.me/kirafound/1082). Compare with the standalone view and existing catalogue. Group unique candidates by market, occupation, language and work arrangement for stages 8–13. Check reuse terms and verify each original destination before proposing additions.

## Open investigations

- [x] 2026-12-21 — Verify 35 websites, 15 public Telegram feeds and the Russian edition of CV.ee. All 51 URLs returned HTTP 200 without redirects. Check vacancy language separately from navigation.
- [ ] Revisit the Montenegro and Bali HeadHunter routes if they stop redirecting to Moscow. Keep the deleted Montework Telegram feed separate from the active Monte.work board.
- [ ] Recheck the Workmarket.cz Russian edition after the TLS error and look for additional local boards in Romania and Montenegro.

- [x] 2026-12-21 — Recheck 41 new resources and 20 related URLs from the built catalogue. All 61 returned HTTP 200 without redirects. Availability of individual jobs varies.

- [x] 2026-12-21 — Verify 21 specialist destinations and test Russian sector searches. Check market coverage for remote, freelance, city and sector collections.
- [ ] Review language requirements in new UN notices and check FSSA rotation schedules when listings change.

- [x] 2026-12-21 — Check 17 regional destinations. Distinguish city filters, regional searches and the Osh municipal archive.
- [ ] Recheck the Osh archive for new competitions and review city filters after board redirects.

- [x] 2026-12-21 — Verify ten remote search destinations and 13 freelance platforms. Check city defaults, closed projects and onsite service categories.
- [ ] Revisit Mezgil Kyzmat when active projects appear. Jobber.md dropped its remote filter, so confirm a stable search URL before adding it.

- [x] 2026-12-21 — Repeat the HTTPS check using the 52 new URLs from the built catalogue. All returned HTTP 200. A successful request does not establish that an intake or vacancy remains open.
- [x] 2026-12-21 — Check program descriptions and locations for 16 Russian-language destinations. Verify Tbilisi and Batumi on the Andersen trainee page and the university route at Converse Bank.
- [ ] Revisit maib’s student portal for a new intake. Its internship page showed a closed program. Recheck Ipoteka Bank when the 2026 campaign ends.

- [x] 2026-12-21 — Check 23 Russian-language employer destinations across ten markets. Use the local country page when an international employer operates several offices.
- [ ] Recheck the student and career pages of Eldik Bank after the access restriction. Check Air Astana’s rendered language selector before adding its careers portal.

- [x] 2026-12-21 — Check 13 public Telegram feeds for recent Russian-language job posts. Keep one of two Tbilisi feeds that repeat the same ads.
- [ ] Find a current Russian-language vacancy feed for Turkmenistan. The ORLAN preview showed an earlier job fair. A similarly named test channel did not establish local coverage.

- [x] 2026-12-21 — Recheck the built collection. All 47 entries and six related links returned HTTP 200. hh.kz selected Almaty.
- [x] 2026-12-21 — Check 13 agency pages and three vacancy boards. Branson lists Tajikistan as a sourcing market for European roles.
- [ ] Find a dedicated agency with a Russian-language page for domestic hiring in Tajikistan. Check Orlan’s vacancy list again when listings appear. Keep its recruitment service searchable.

- [x] 2026-12-21 — Check nine aggregators against their descriptions of listing sources. Link the source policies of Belmeta, FindJobs.ge, Qyzmet and Ishkop.
- [ ] Recheck local Jooble and Careerjet editions and JobSpider Armenia when public previews are accessible. Verify the actual interface language before inclusion.

- [x] 2026-12-21 — Check Russian pages across ten markets and preserve the original staff.am and HR.ge destinations.
- [ ] Revisit Joblist.md after maintenance. Verify a Russian search experience on Boss.az before assigning a language. Confirm each posting’s language independently.

- [x] 2026-12-21 — Read public previews of 12 Telegram channels and confirm December job posts. The IT Digital relocation channel names Russia and Kazakhstan and also lists openings in Tashkent. Exclude dormant feeds and channels that have stopped accepting vacancies.
- [ ] Recheck channel names, recent job posts and links to original employers during the next review. Flag repurposed handles even when HTTP still returns 200.

- [x] 2026-12-21 — Check five local boards, the St Petersburg employment service and Зарплата.ру. Keep national boards outside the regional collection.
- [ ] Revisit FarPost after the verification screen and check rendered listings on Ykt.ru. Recheck posting volume on Работа Град.

- [x] 2026-12-21 — Check six remote and freelance destinations, three search links and the Habr Freelance closure notice. SuperJob may ask for a CAPTCHA.
- [ ] Recheck Weblancer, YouDo and Freelancehunt after HTTP 403 responses. Verify contractor fees and residency limits separately.

- [ ] Retry UNITY from another network. On 2026-12-21 the Russian page returned HTTP 200 during initial checks and was readable via web search. Later direct requests timed out. The other 32 new destinations returned HTTP 200 on the final pass.

- [x] 2026-12-21 — Check 12 employer destinations and connect five employer portals to student programs. Keep Avito’s corporate portal separate from its classifieds.

- [x] 2026-12-21 — Check HTTPS destinations for two student boards and six employer programs. Use the final VK internship URL.
- [ ] Revisit intake dates before each recruitment season. Retry Grintern after certificate renewal and check whether SberGraduate redirects to the Sber student portal.

- [x] 2026-12-21 — Verify eight agency sites and five distinct job searches over HTTPS. Follow the links from the agency sites to the candidate pages.
- [ ] Check whether DigitalHR, UNITY and StaffLine offer dedicated client vacancy searches separate from their internal hiring.

- [x] 2026-12-21 — Check HTTPS destinations and page titles for 22 new resources. Confirm the Habr feed redirect and Avito’s all-regions destination. Работа.ру selected Almaty in one location. SuperJob sometimes returned a CAPTCHA.
- [x] 2026-12-21 — Retest all five deferred destinations. Replace the old VK 404 with team.vk.company/vacancy/ and link its internship program.
- [ ] Recheck trudvsem.ru (TLS handshake), www.tbank.ru/career/ (untrusted certificate chain) and huntica.ru (DNS failure). Keep certificate validation enabled.
- [ ] Confirm career.ozon.ru in an ordinary browser. Search could read the page, but direct requests looped or returned an HTTP 403 challenge with session cookies.
- [ ] Check individual NEWHR searches and freelance payment eligibility before adding country filters to those resources.

- [x] 2026-12-21 — Check seven existing Russian-language entries, both Huntflow editions and the Russian landing pages of hh.kz and hh.uz. Historical cautions remain open.

- [ ] Check the current coverage, filtering claims and privacy terms for ZeroGhostJobs using a small sample of original postings. Preserve the PR attribution. Avoid personal data.
- [ ] Revisit the historical cautions for E-Staff, SberPodbor and Talantix. Find original sources and dates before changing the wording.
- [ ] Check the YC company directory and jobs.ac.uk in an interactive browser. Verify useful outbound destinations before inclusion.
- [ ] Sample outbound job links on each Start.me board. Distinguish sourcing tutorials from vacancy directories. Check curator, date, language and sign-in requirements.
- [ ] Confirm the difference between free browsing, application accounts and paid plans. Record evidence before tagging hybrid or on-site coverage, sponsored roles and supported languages.
- [ ] Seek national sources for the Caribbean, Pacific islands, Central Asia and francophone Africa. Review local names and geographic labels with contributors.
- [ ] Verify additional public board domains, including regional variations and apply.workable.com. Recheck salary sources by market. Investigate additional open-source ATS deployment requirements.
- [ ] Confirm a public license for original text and metadata before offering third-party reuse terms. Check upstream rights separately.

## Manual link queue

Last active catalogue pass on 2026-12-15 UTC. Recheck in an ordinary browser. A timeout or access restriction is inconclusive. Mark completed observations with dates. These entries do not assert a closure. BLS, ILOSTAT, Fuzu and the FTC pages were readable in a separate web review. Confirm the direct browser route when following up.

- [ ] `https://consumer.ftc.gov/articles/job-scams` — HTTP 403
- [ ] `https://duunitori.fi/` — HTTP 403
- [ ] `https://gijn.org/jobs/` — HTTP 403
- [ ] `https://glints.com/` — HTTP 403
- [ ] `https://himalayas.app/jobs` — HTTP 403
- [ ] `https://hiringcafe.com/` — HTTP 403
- [ ] `https://ilostat.ilo.org/data/` — HTTP 403
- [ ] `https://jobs.govt.nz/` — connection inconclusive
- [ ] `https://jooble.org/` — HTTP 403
- [ ] `https://nationalnonprofits.org/` — HTTP 403
- [ ] `https://start.me/p/4KYxN5/the-sourcing-content-creator-s-toolbox` — HTTP 403
- [ ] `https://start.me/p/b5NvQR/freelancer-thingy` — HTTP 403
- [ ] `https://start.me/p/nRgAej/tech-sourcing-essentials` — HTTP 403
- [ ] `https://start.me/p/nRz81L/osintech-dashboard` — HTTP 403
- [ ] `https://start.me/p/w96m85/job-search` — HTTP 403
- [ ] `https://wellfound.com/jobs` — HTTP 403
- [ ] `https://weworkremotely.com/` — HTTP 403
- [ ] `https://workforgood.org/` — HTTP 403
- [ ] `https://wuzzuf.net/jobs/egypt` — HTTP 403
- [ ] `https://www.104.com.tw/` — HTTP 403
- [ ] `https://www.adzuna.co.uk/` — HTTP 403
- [ ] `https://www.bayt.com/` — HTTP 403
- [ ] `https://www.bls.gov/oes/` — HTTP 403
- [ ] `https://www.charityvillage.com/` — connection inconclusive
- [ ] `https://www.devex.com/jobs` — HTTP 403
- [ ] `https://www.flexjobs.com/` — connection inconclusive
- [ ] `https://www.fuzu.com/` — HTTP 403
- [ ] `https://www.getwork.com/` — HTTP 403
- [ ] `https://www.glassdoor.com/Job/` — HTTP 403
- [ ] `https://www.impactpool.org/` — HTTP 403
- [ ] `https://www.indeed.com/` — HTTP 401
- [ ] `https://www.jobillico.com/en` — HTTP 403
- [ ] `https://www.jobs.cz/` — HTTP 403
- [ ] `https://www.jobscan.co/` — HTTP 403
- [ ] `https://www.jobsdb.com/` — HTTP 403
- [ ] `https://www.jobstreet.com/` — HTTP 403
- [ ] `https://www.jora.com/` — HTTP 403
- [ ] `https://www.naukri.com/` — connection inconclusive
- [ ] `https://www.naukri.com/faq/job-seeker-search` — connection inconclusive
- [ ] `https://www.naukrigulf.com/` — connection inconclusive
- [ ] `https://www.personio.com/product/recruiting/` — HTTP 429
- [ ] `https://www.pracuj.pl/` — HTTP 403
- [ ] `https://www.remoterocketship.com/` — HTTP 403
- [ ] `https://www.sap.com/products/hcm/recruiting-software.html` — HTTP 403
- [ ] `https://www.seek.co.nz/` — HTTP 403
- [ ] `https://www.seek.com.au/` — HTTP 403
- [ ] `https://www.stepstone.de/` — HTTP 403
- [ ] `https://www.tealhq.com/` — HTTP 403
- [ ] `https://www.upwork.com/freelance-jobs/` — HTTP 403
- [ ] `https://www.welcometothejungle.com/en/jobs` — HTTP 403
- [ ] `https://www.work.ua/` — HTTP 403
- [ ] `https://www.workana.com/` — HTTP 403
- [ ] `https://jobboardfinder.com/` — intermittent timeout on the latest check

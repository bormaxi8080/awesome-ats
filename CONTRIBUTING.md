# Contributing to Awesome ATS

[Directory](README.md) · [Changes and historical names](catalog/history.md)

Suggest one resource per pull request. Corrections, translations of local names and reports of broken links are welcome. If you have a commercial or personal connection to a product, say so in the submission.

## Pick a home for the link

| What opens at the destination? | Section |
| --- | --- |
| A hiring team manages vacancies and applications | [ATS](catalog/ats.md) or [open-source systems](catalog/open-source.md) |
| A recruiter finds prospects or manages relationships | [Sourcing](catalog/sourcing.md) |
| An ATS shows an employer’s openings or a candidate portal | [Career pages](catalog/career-pages.md) |
| A search engine collects postings from many sources | [Job search](catalog/search.md) |
| A government agency or national job board serves a particular market | [Public services](catalog/public.md) or [regions](catalog/regions.md) |
| A board specializes in an industry or type of employment | [Specialties](catalog/specialties.md) or [remote work](catalog/remote.md) |
| A curator points readers to other sites | [Directories](catalog/directories.md) |
| A candidate researches employers or organizes applications | [Research](catalog/research.md) |

Keep one primary entry per product. Use a cross-reference when the same provider has another audience. For example, [Workable](https://www.workable.com/) sells recruiting software and [Jobs by Workable](https://jobs.workable.com/) lets candidates search vacancies.

## Edit the source

1. Edit [resources.json](data/resources.json) and assign a stable, lowercase identifier. Preserve existing IDs when a brand moves. Cross-link roles in [relationships.json](data/relationships.json). Keep uncertain research in [TODO](TODO.md).
2. Insert a link in the appropriate [editorial template](data/README.md). Markdown pages under `catalog/` are generated. Change their sources before rebuilding.
3. Update the snapshot date and add a short entry in [changes.json](data/changes.json) for significant changes. Include a specific check date and scope only for information you have verified.
4. Run the [build and tests](site-guide.md). Commit sources and regenerated Markdown together. Leave `archive/` and the original migration ledger unchanged.

## Write a useful entry

1. Search for the product, previous names and domain before adding it.
2. Use the direct HTTPS destination with no referrals, tracking parameters, URL shorteners or temporary session links. Prefer a durable board over a single posting.
3. Match the surrounding table or list. Use the local brand spelling and plain English. Include the market, audience, main task and any material access restriction.
4. Distinguish public browsing from account creation, paid applications, document uploads and employer contact. Mark unknowns in the PR.
5. Avoid slogans, unverified coverage figures and undated prices. Attribute any material warning to dated evidence. Keep historical context in the [change index](catalog/history.md) and leave the [snapshot](archive/README.md) intact.

Example of a rendered regional entry

| Market | Sources | Distinction |
| --- | --- | --- |
| Canada | [Job Bank](https://www.jobbank.gc.ca/home) | Public employment service. |

## Check before submitting

- **ATS** — confirm the product manages applicants and distinguish a dedicated system from a module in an HR suite.
- **Aggregator** — follow three representative listings when possible. Compare the role, location and closing date with the employer’s page. Report any mismatch and the sample size.
- **Directory** — check the curator, topic and several outbound links. Report dated or inaccessible sections.
- **Regional board** — identify local language and any known residence, phone or account requirements. Avoid inferring eligibility from a country domain.
- **Remote board** — distinguish worldwide roles, country-limited remote work and freelance projects.

Run the [standalone link validator](tools/README.md) before submitting. Review any warnings for changed entries.

Record the date and scope of the check in the PR. A link that loads can still lead to an expired listing, a parked domain or a misleading form. No payment or real application is needed to suggest a resource.

## Maintenance

Review one category each quarter, starting with recent reports. If automated access is blocked, check the public landing page in a browser. On a confirmed move, update the active URL and preserve significant name changes. On closure, add a dated source and a successor if known. Do not delete an entry solely because of a timeout.

For geographic coverage, prioritize markets without a local entry. Contributions for the Caribbean, Pacific islands, francophone Africa and underrepresented Central Asian markets are particularly useful.

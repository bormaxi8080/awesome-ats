# Directory data

Edit `resources.json` for products and references. Reuse identifiers in `relationships.json` to connect a vendor with a portal or evidence. Use `categories.json` for audience and group names. In `countries.json`, uppercase two-letter codes represent individual markets and lowercase codes denote broader regions. Do not infer the right to work from a market tag.

The editorial source for each Markdown page is `pages/<section>.md.in`. Write `{{id}}` for a linked name, `{{id:summary}}` for its description or `[contextual label]({{id:url}})` for a custom link. Place each primary link in its assigned section. Keep special checks, historical caveats and examples in the surrounding prose.

After installing the [tools](../tools/README.md), run `python tools/build_catalog.py`. Commit the generated pages together with their sources. Run `python tools/build_catalog.py --check` and `python -m unittest discover -s tools` before submitting.

The migration ledger records all distinct external destinations by section at commit `62613f0`. A product, its jobs portal and the documentation explaining the portal can have three different URLs. The first two can be resources. Supporting evidence is a reference.

Keep the ledger as a historical fixture. Document an intentional retirement or move before adjusting the migration test. Never refresh the fixture just to make a test pass. Reproduce the URL inventory with `python tools/inventory.py`.

The schema reserves stable resource identifiers for links between products. An empty list means the metadata is unknown or unassigned. An unknown market does not imply worldwide availability. Review dates describe an explicit editorial check with a limited scope.

## Field conventions

- Use `board_hosts` for exact, verified public job board domains. List them in the editorial guide with `{{id:hosts}}`. Avoid wildcard matches, personal application URLs and guesswork.
- Use a portal as its own record when visitors have a different task from visitors to the vendor. Keep supporting help pages, provenance and retirement notices in `references`. Use `source` for a reference to the submission and `review` only for a recorded human check.
- `access` describes the specified feature. Values are `free`, `paid`, `freemium`, `account` and `unknown`. Record whether this covers browsing, applying or a subscription in `review.scope`. An account or upload for a later step may still be required.
- Languages indicate observed editions. Include confirmed Russian editions in the `russian-language` collection regardless of market. Use `russian-abroad` for Russian-language destinations dedicated to a known market outside Russia. Leave unassigned and mixed Russia listings out of this collection. Assign `RU` separately for products serving Russia. Topical tags power collections. Use `browse-without-login` for a verified public entry point, `on-site` or `hybrid` for a relevant search route, and `remote` for remote discovery. Validate the role with the employer.
- For Russian-language student programs in markets covered by `russian-abroad`, include both `graduates` and `ru-internships-abroad`. Check the program’s locations separately from its employer’s office list. Use one record for a shared application page.
- Use `ru-world` for the Russian-language selection beyond the CIS and Georgia. Include it in `russian-abroad`. A Russian interface or a post in Russian does not establish the working language. Link an alternate edition from the existing card.
- For Telegram channels, check the public `https://t.me/s/<handle>` feed for recent job posts. Include the handle with `@` in aliases. Skip redirects to accounts, empty previews and retired feeds. Check for ownership changes before refreshing a link.
- The [country map](../site-guide.md#map-provenance) uses [market codes](countries.json). Broad regions remain filterable even without a shape. Check aliases and the missing-geometry test on additions.
- Update the [web history](changes.json) and [changelog](../CHANGELOG.md) together. Keep machine reports out of source control except for reviewed, compact snapshots.

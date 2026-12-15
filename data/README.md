# Directory data

Edit `resources.json` for products and references. Reuse identifiers in `relationships.json` to connect a vendor with a portal or evidence. Use `categories.json` for audience and group names. In `countries.json`, uppercase two-letter codes represent individual markets and lowercase codes denote broader regions. Do not infer the right to work from a market tag.

The editorial source for each Markdown page is `pages/<section>.md.in`. Write `{{id}}` for a linked name, `{{id:summary}}` for its description or `[contextual label]({{id:url}})` for a custom link. Place each primary link in its assigned section. Keep special checks, historical caveats and examples in the surrounding prose.

After installing the [tools](../tools/README.md), run `python tools/build_catalog.py`. Commit the generated pages together with their sources. Run `python tools/build_catalog.py --check` and `python -m unittest discover -s tools` before submitting.

The migration ledger records all distinct external destinations by section at commit `62613f0`. A product, its jobs portal and the documentation explaining the portal can have three different URLs. The first two can be resources. Supporting evidence is a reference.

Keep the ledger as a historical fixture. Document an intentional retirement or move before adjusting the migration test. Never refresh the fixture just to make a test pass. Reproduce the URL inventory with `python tools/inventory.py`.

The schema reserves stable resource identifiers for links between products. An empty list means the metadata is unknown or unassigned. An unknown market does not imply worldwide availability. Review dates describe an explicit editorial check with a limited scope.

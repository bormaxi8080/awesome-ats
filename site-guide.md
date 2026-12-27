# Publishing the directory

The [catalogue data](data/README.md) feeds both the Markdown pages and a static site. All scripts, styles and the search index ship in the output. Filters are applied in the browser. Only explicit external links take the reader to other sites.

## Local development

Use Python 3.10+, the [tool dependencies](tools/README.md) and Node 22+. No JavaScript packages are required.

```sh
python tools/validate_data.py
python tools/build_catalog.py --check
python -m unittest discover -s tools
python tools/check_links.py --offline
python tools/build_site.py
node --test tools/model.test.js
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open `http://127.0.0.1:8000/` or open `_site/index.html` with the adjacent folders intact. The builder refreshes files in `_site/`. For production use a clean checkout. Do not commit the generated site.

## Browser checks

```sh
python -m pip install playwright
python -m playwright install webkit
python tools/browser_test.py
```

The test runs a temporary loopback server and a disposable browser profile. It exercises search, relations, persistent bookmarks, deep links, narrow layouts and offline loading.

## Optional support

The repository’s [funding file](.github/FUNDING.yml) sets the GitHub Sponsor destination. Keep the two links in [README](README.md) and the header and footer links in [the site template](site/index.html) in sync. The builder copies the [local badge](img/buy-me-a-coffee.svg) into the published assets. Support links sit outside the resource data, filters and exports.

The WebKit test checks both themes, intercepts the outgoing links locally and verifies that the new tabs have no opener or referrer. The live profile can return HTTP 403 to the automated checker. On 16 December 2026 the OSINTech link opened Maxim Marshak’s support page in DuckDuckGo. Check the recipient in a browser before changing the destination.

## Reader controls

The **Directory** workflow runs checks on pull requests and pushes to `main`. Only a successful build of `main` can publish the `_site/` artifact. In Settings → Pages the source is GitHub Actions. Only the deployment job has Pages and identity token write permissions. To republish, use Run workflow on `main`. To roll back a content change, revert the offending change and let the workflow rebuild. For network observations see the [link review workflow](tools/README.md).

### Sharing and search

Type `/` to focus search. Select a group next to the dial or narrow results by metadata. Filters intersect. An empty language or market means coverage is unrecorded. A market indicates an entry point and does not guarantee eligibility. The four group counts describe the full collection.

On HTTP, copy the address bar to share filters such as `?country=KZ`, `?type=aggregator` and `?collection=osint-media`. Use the permalink inside a row to share a single record. Bookmarks stay in this browser on this origin. Private browsing or storage restrictions can limit persistence.

## Using the data

- **Explore a country** opens a map and a keyboard-accessible country selector. Selecting a country starts a fresh search. Counts use individually tagged destinations, including multi-market sites. The map excludes broad regions from totals and does not measure job volume.
- **Compare** inside a row adds it to a temporary two-to-four item comparison. Clear or remove items to replace them. Unknowns remain visible. Only the saved list persists across reloads.
- **Export** downloads every matching row, including results on subsequent pages, as CSV, JSON or Markdown. Use it in Saved to export a personal list. CSV cells that might be interpreted as formulas get a leading apostrophe. JSON preserves original values.
- **What’s new** comes from `data/changes.json`. Mention significant additions, closures and replacements there. Link affected records by stable ID.
- **Collections** include topical tags for remote, hybrid and on-site work, public browsing, sponsorship search, self-hosting and curated dashboards. A filter on a board indicates a discovery path. Confirm terms in the actual listing.

## Map provenance

The simplified geographic layer uses [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) public-domain cartography. Download the [1:110m admin 0 GeoJSON](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_admin_0_countries.geojson) and run `python tools/map_paths.py path/to/ne_110m_admin_0_countries.geojson` to regenerate `site/assets/world.js`. The equirectangular layer omits Antarctica. Three small markets use point markers. Recheck missing geometries when adding a country.

### Markets and comparisons

[Markets](https://ats.osintech.dev/markets/) groups records by explicit market codes from the directory. Lowercase source codes represent regions. Empty markets produce no pages. A market tag does not determine eligibility. Each page opens the same filter in the live catalog.

[Comparisons](https://ats.osintech.dev/compare/) use curated questions and stable resource IDs in `tools/directory.py`. Review the questions when changing records. Run `python tools/build_site.py` to refresh both sections and the sitemap.

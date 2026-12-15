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

## Reader controls

The **Directory** workflow runs checks on pull requests and pushes to `main`. Only a successful build of `main` can publish the `_site/` artifact. In Settings → Pages the source is GitHub Actions. Only the deployment job has Pages and identity token write permissions. To republish, use Run workflow on `main`. To roll back a content change, revert the offending change and let the workflow rebuild. For network observations see the [link review workflow](tools/README.md).

### Sharing and search

Type `/` to focus search. Select a group next to the dial or narrow results by metadata. Filters intersect. An empty language or market means coverage is unrecorded. A market indicates an entry point and does not guarantee eligibility. The four group counts describe the full collection.

On HTTP, copy the address bar to share filters such as `?country=KZ`, `?type=aggregator` and `?collection=osint-media`. Use the permalink inside a row to share a single record. Bookmarks stay in this browser on this origin. Private browsing or storage restrictions can limit persistence.

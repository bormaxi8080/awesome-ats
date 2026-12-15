# Link validator

The weekly **External link review** workflow uploads the full report as an Actions artifact. Review the results before running `python tools/link_snapshot.py link-report.json` on a complete online report. Commit only `data/link-status.json`. This compact snapshot associates a date and status with each checked URL. A new URL has no status until the next snapshot. The site keeps observations separate from human review metadata. The scheduled job never changes the repository.

[Awesome ATS](../README.md) · [Editorial checks](../CONTRIBUTING.md)

Run the checker separately from the catalog. No service, database, browser login or API token is required. The script reads Markdown and writes its results to standard output. It does not edit the catalog.

## Setup

Use Python 3.10 or newer from the repository root. These commands use a POSIX shell.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tools/requirements.txt
python -m unittest discover -s tools -v
```

On Windows, activate the environment with `.venv\Scripts\Activate.ps1` in PowerShell.

## Checks

| Command | Scope |
| --- | --- |
| `python tools/check_links.py --offline` | Resolve local files, images and Markdown headings. Check external URL syntax without network requests. |
| `python tools/check_links.py` | Include public HTTP and HTTPS destinations, including archived links. |
| `python tools/check_links.py --active-only` | Skip links originating in the archive. A current link into the archive must still resolve. |
| `python tools/check_links.py --strict` | Also return a failing exit code for items requiring manual review. |
| `python tools/check_links.py --json > link-report.json` | Save the full report with source files, line numbers and redirect chains. |

Use `--workers 3 --timeout 20` for slower connections. The default is six concurrent checks and a 12-second socket timeout. Requests go directly to public addresses on standard ports. The checker does not use proxy credentials, cookies or an authenticated browser session. It follows at most five redirects and stops on HTTPS downgrades.

## Interpret the results

- **ok** — a local destination resolved or the server returned a successful response.
- **redirect** — a destination was reached after a redirect. Inspect domain changes and prefer the canonical destination for stable moves.
- **review** — check in a browser. Examples include 403, 429, timeouts, TLS errors, apparent challenge pages and deep links that end at the homepage.
- **broken** — a missing local file or heading, invalid or disallowed destination, HTTP 404 or HTTP 410. Confirm before editing.
- **skipped** — an external target in offline mode.

Exit code 0 means no reported failures in the selected mode. Code 1 means at least one broken link, or a review item in strict mode. Invalid command-line arguments return 2.

The checker parses GitHub-style Markdown tables, inline and reference links, plain HTTP(S) URLs, images and simple HTML links. It ignores examples in code spans and fenced blocks. Counts use individual local references and deduplicated external URLs without fragments. Source locations identify the Markdown block or link line. Remote fragments, JavaScript navigation, page ownership, current openings and application forms require human review. A successful HTTP response does not certify the destination.

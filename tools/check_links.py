#!/usr/bin/env python3
"""Check this directory's Markdown links and images without changing any files."""

import argparse
import http.client
import ipaddress
import json
import re
import socket
import ssl
import sys
import unicodedata
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urldefrag, urljoin, urlsplit

import certifi
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".venv", "venv", "node_modules", "__pycache__", ".tox"}
MD = MarkdownIt("gfm-like")
MD.linkify.set({"fuzzy_link": False, "fuzzy_email": False})
# Parse even unsupported destinations so the checker can report them.
MD.validateLink = lambda _: True
TLS = ssl.create_default_context()
TLS.load_verify_locations(certifi.where())
REDIRECTS = {301, 302, 303, 307, 308}
GATE = re.compile(rb"<title[^>]*>\s*(just a moment|access denied|security check|"
                  rb"attention required|verify (you|that)|request blocked|captcha|"
                  rb"page not found|404\b)", re.I)


class HTMLLinks(HTMLParser):
    def __init__(self, start, links, anchors):
        super().__init__()
        self.start = start
        self.links = links
        self.anchors = anchors

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        anchor = attrs.get("id") or (tag == "a" and attrs.get("name"))
        if anchor:
            self.anchors.add(anchor)
        key = {"a": "href", "img": "src", "source": "src"}.get(tag)
        if key and key in attrs:
            self.links.append((self.start + self.getpos()[0] - 1, attrs[key] or ""))


def parse(text):
    """Return (source line, target) pairs and GitHub-style local heading anchors."""
    links, anchors = [], set()
    tokens = MD.parse(text)
    for index, block in enumerate(tokens):
        if block.type not in ("inline", "html_block"):
            continue
        line = block.map[0] + 1 if block.map else 1
        if block.type == "html_block":
            HTMLLinks(line, links, anchors).feed(block.content)
            continue
        children = block.children or []
        if index and tokens[index - 1].type == "heading_open":
            title = "".join(t.content for t in children if t.type in ("text", "code_inline"))
            slug = "".join(c for c in title.lower() if c in " -_" or
                           unicodedata.category(c)[0] in "LNM").replace(" ", "-")
            anchor = slug
            suffix = 0
            while anchor in anchors:
                suffix += 1
                anchor = f"{slug}-{suffix}"
            anchors.add(anchor)
        for token in children:
            if token.type in ("link_open", "image"):
                key = "href" if token.type == "link_open" else "src"
                links.append((line, token.attrGet(key) or ""))
            elif token.type == "html_inline":
                HTMLLinks(line, links, anchors).feed(token.content)
            line += token.content.count("\n") + int(token.type in ("softbreak", "hardbreak"))
    return links, anchors


def result(status, reason, **details):
    return {"status": status, "reason": reason, **details}


def local(root, source, target, documents):
    path, fragment = unquote(target.path), unquote(target.fragment)
    if "\\" in path or "\0" in path:
        return result("broken", "invalid local path")
    if path.startswith("/"):
        return result("broken", "use a repository-relative path")
    current = (source.parent / path if path else source).resolve()
    if not current.is_relative_to(root):
        return result("broken", "outside the repository")
    if current.is_dir() and (current / "README.md").is_file():
        current = (current / "README.md").resolve()
    if not current.is_relative_to(root) or not current.exists():
        return result("broken", "missing local destination")
    if fragment:
        if current not in documents:
            return result("review", "cannot verify fragment on this file type")
        if fragment not in documents[current][1]:
            return result("broken", "missing heading or HTML anchor")
    return result("ok", "local destination")


def endpoint(url):
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise ValueError("invalid HTTP(S) destination")
    if parts.username is not None or parts.password is not None:
        raise ValueError("embedded credentials are not allowed")
    if "\\" in parts.netloc or "%" in parts.netloc or any(c.isspace() for c in url):
        raise ValueError("invalid URL characters")
    port = 443 if parts.scheme == "https" else 80
    if parts.port is not None and parts.port != port:
        raise ValueError("nonstandard port")
    return parts, port


def public_address(host, port):
    """Only contact a public address, including after redirects."""
    infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    ips = [ipaddress.ip_address(info[4][0]) for info in infos]
    if not ips:
        raise OSError("no addresses")
    if any(not ip.is_global or ip.is_multicast for ip in ips):
        raise ValueError("non-public destination")
    return str(min(ips, key=lambda ip: ip.version))


def request(url, timeout):
    parts, port = endpoint(url)
    host = parts.hostname.encode("idna").decode("ascii")
    address = public_address(host, port)
    # Connect directly to the address we checked. Keep the original host for TLS.
    conn = http.client.HTTPConnection(host, port, timeout=timeout)
    try:
        conn.sock = socket.create_connection((address, port), timeout=timeout)
        if parts.scheme == "https":
            conn.sock = TLS.wrap_socket(conn.sock, server_hostname=host)
        path = parts.path or "/"
        if parts.query:
            path += "?" + parts.query
        conn.request("GET", path, headers={
            "Host": f"[{host}]" if ":" in host else host,
            "User-Agent": "awesome-ats-link-checker/1.0 (+https://github.com/bormaxi8080/awesome-ats)",
            "Connection": "close",
        })
        with conn.getresponse() as response:
            sample = b""
            if response.status == 200 and "html" in response.getheader("Content-Type", ""):
                sample = response.read1(8192)
            return response.status, response.getheader("Location"), sample
    finally:
        conn.close()


def check_web(url, timeout):
    current, chain = url, []
    try:
        while True:
            if current in chain or len(chain) > 5:
                return result("review", "redirect loop or limit", chain=chain)
            chain.append(current)
            code, location, sample = request(current, timeout)
            if code not in REDIRECTS:
                break
            if not location:
                return result("review", "redirect without a location", code=code, chain=chain)
            new = urldefrag(urljoin(current, location))[0]
            if urlsplit(current).scheme == "https" and urlsplit(new).scheme == "http":
                return result("review", "HTTPS downgrade stopped", code=code, chain=chain)
            current = new
    except ValueError as exc:
        return result("broken", str(exc), chain=chain)
    except (OSError, http.client.HTTPException) as exc:
        return result("review", f"{type(exc).__name__}: {exc}", chain=chain)

    if code in (404, 410):
        status, reason = "broken", "missing or gone"
    elif code in (401, 403, 405, 406, 429, 451, 999):
        status, reason = "review", "access restriction or rate limit"
    elif not 200 <= code < 300:
        status, reason = "review", "unexpected response"
    elif GATE.search(sample):
        status, reason = "review", "possible interstitial or error page"
    elif urlsplit(url).path.strip("/") and not urlsplit(current).path.strip("/"):
        status, reason = "review", "deep link redirected to homepage"
    elif len(chain) > 1:
        status, reason = "redirect", "reachable after redirect"
    else:
        status, reason = "ok", "reachable"
    return result(status, reason, code=code, chain=chain)

def audit(root, *, offline=False, active_only=False, workers=6, timeout=12):
    root = root.resolve()
    documents = {}
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if SKIP.intersection(rel.parts) or path.is_symlink():
            continue
        documents[path] = parse(path.read_text(encoding="utf-8"))

    local_results, remote = [], defaultdict(list)
    for source, (links, _) in documents.items():
        rel = source.relative_to(root)
        if active_only and rel.parts[0] == "archive":
            continue
        for line, url in links:
            ref = f"{rel.as_posix()}:{line}"
            try:
                target = urlsplit(url)
                if not url:
                    raise ValueError("empty destination")
                if target.scheme in ("http", "https"):
                    endpoint(url)
                    remote[urldefrag(url)[0]].append(ref)
                    continue
                if target.scheme or target.netloc:
                    raise ValueError("unsupported URL scheme or network path")
                data = local(root, source, target, documents)
            except (ValueError, OSError, RuntimeError) as exc:
                data = result("broken", str(exc))
            local_results.append(dict(url=url, sources=[ref], **data))

    def check(url):
        state = result("skipped", "offline") if offline else check_web(url, timeout)
        return dict(url=url, sources=remote[url], **state)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        web_results = list(pool.map(check, sorted(remote)))
    results = local_results + web_results
    return {
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "scope": "active" if active_only else "all",
        "local_references": len(local_results),
        "unique_web_urls": len(remote),
        "counts": dict(Counter(item["status"] for item in results)),
        "results": results,
    }


def exit_code(report, strict):
    counts = report["counts"]
    return int(bool(counts.get("broken") or (strict and counts.get("review"))))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--offline", action="store_true", help="check local links and URL syntax only")
    cli.add_argument("--active-only", action="store_true", help="skip outbound links from archive/")
    cli.add_argument("--strict", action="store_true", help="fail on manual review items too")
    cli.add_argument("--workers", type=int, default=6, help="concurrent checks, 1 to 12")
    cli.add_argument("--timeout", type=int, default=12, help="socket timeout in seconds, 1 to 60")
    cli.add_argument("--json", action="store_true", help="write the complete JSON report to stdout")
    args = cli.parse_args()
    if not 1 <= args.workers <= 12 or not 1 <= args.timeout <= 60:
        cli.error("use 1–12 workers and a timeout of 1–60 seconds")
    report = audit(ROOT, offline=args.offline, active_only=args.active_only,
                   workers=args.workers, timeout=args.timeout)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for item in report["results"]:
            if item["status"] in ("ok", "skipped"):
                continue
            places = ", ".join(item["sources"])
            code = item.get("code", "")
            chain = item.get("chain") or [item["url"]]
            print(f"{item['status'].upper()} {code} {item['reason']} | {places} | {' -> '.join(chain)}")
        print(f"{report['local_references']} local references, {report['unique_web_urls']} unique web URLs")
        print(" · ".join(f"{k} {v}" for k, v in sorted(report["counts"].items())))
    return exit_code(report, args.strict)


if __name__ == "__main__":
    sys.exit(main())

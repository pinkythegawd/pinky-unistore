#!/usr/bin/env python3
"""
Verify every download URL in the UniStore is live.

Usage:  python tools/check_urls.py [timeout_seconds]

Reads tools/download_urls.txt (regenerate with tools/build_store.py) and
does a HEAD request on each URL following redirects. GitHub release asset
links return 302 (redirect to the CDN) or 200 - both are OK. Anything else
is reported and the script exits non-zero.

Requires: requests  (pip install requests)
"""
import json
import os
import sys
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

try:
    from concurrent.futures import ThreadPoolExecutor
except ImportError:
    ThreadPoolExecutor = None

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# repo slug -> check its latest release on GitHub instead of a pinned asset
URLS_FILE = os.path.join(ROOT, "tools", "download_urls.txt")


def check(url, timeout):
    try:
        req = Request(url, headers={"User-Agent": "pinky-unistore-check/1.0"})
        req.get_method = lambda: "HEAD"
        with urlopen(req, timeout=timeout) as r:
            return url, r.status
    except HTTPError as e:
        return url, e.code
    except Exception as e:
        return url, "ERROR: %s" % e


def main():
    timeout = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    urls = [l.strip() for l in open(URLS_FILE, encoding="utf8") if l.strip()]
    if not urls:
        print("No URLs found - run tools/build_store.py first.")
        return 1

    results = []
    with ThreadPoolExecutor(10) as ex:
        results = list(ex.map(lambda u: check(u, timeout), urls))

    bad = 0
    for url, status in results:
        ok = status in (200, 302, 303)
        print("%-6s %s" % (status, url))
        if not ok:
            bad += 1
    print("\n%d/%d URLs OK" % (len(urls) - bad, len(urls)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

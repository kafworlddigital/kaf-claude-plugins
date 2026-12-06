#!/usr/bin/env python3
"""Passive check of a website YOU OWN for secrets exposed to visitors.

What it does (ordinary page requests only, the same a browser makes):
  - downloads the page and up to 30 JavaScript files it loads from the same site
  - looks for API keys and Supabase/Firebase settings in what any visitor can see
  - asks for a few well-known files that should never be public (/.env, /.git/HEAD)
  - notes JavaScript source maps, which expose your original source code
What it never does: log in, submit forms, guess passwords, scan ports, request any
other site (redirects and source maps on other hosts are not followed), or send
unusual payloads.

Usage: check_site.py <https://your-site> --i-own-this-site [--json]
Part of the small-business-ai-security-check plugin by KAF World Digital Ltd (MIT licence).
"""
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan_secrets import scan_text  # noqa: E402

UA = "small-business-ai-security-check/0.1 (owner self-check)"
MAX_SCRIPTS = 30
MAX_BYTES = 3_000_000
SENSITIVE_PATHS = [
    ("/.env", re.compile(r"(?m)^[A-Z][A-Z0-9_]+=")),
    ("/.git/HEAD", re.compile(r"^ref: refs/")),
    ("/.git/config", re.compile(r"\[core\]")),
]


ALLOWED_HOST = None
ALLOWED_SCHEME = "https"
DEFAULT_PORTS = {"http": 80, "https": 443}


def same_site(url):
    """True only for the site being checked: same host and port, never https to http.

    One deliberate exception: a site given as http:// on the default port may be
    followed to https:// on the default port, which is the normal secure redirect.
    """
    u = urllib.parse.urlparse(url)
    if u.hostname != ALLOWED_HOST or u.scheme not in DEFAULT_PORTS:
        return False
    if ALLOWED_SCHEME == "https" and u.scheme != "https":
        return False
    port = u.port or DEFAULT_PORTS[u.scheme]
    if ALLOWED_PORT:
        return port == ALLOWED_PORT
    return port == DEFAULT_PORTS[u.scheme]


ALLOWED_PORT = None


class SameHostRedirect(urllib.request.HTTPRedirectHandler):
    """Follow redirects only within the site being checked."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not same_site(newurl):
            raise urllib.error.HTTPError(newurl, code, "redirect to another site not followed", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OPENER = urllib.request.build_opener(SameHostRedirect)


def fetch(url):
    if not same_site(url):
        return None, None, "not fetched: different site"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with OPENER.open(req, timeout=20) as r:
            return r.status, r.headers, r.read(MAX_BYTES).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.headers, ""
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        return None, None, str(e)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if len(args) != 1:
        sys.stderr.write("Usage: check_site.py <https://your-site> --i-own-this-site [--json]\n")
        sys.exit(2)
    if "--i-own-this-site" not in flags:
        sys.stderr.write("Refusing to run: this check is only for sites you own or are authorised to test. "
                         "Re-run with --i-own-this-site once the owner has confirmed.\n")
        sys.exit(3)
    base = args[0] if "://" in args[0] else "https://" + args[0]
    parsed = urllib.parse.urlparse(base)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        sys.stderr.write("Give a full web address such as https://www.example.co.uk\n")
        sys.exit(2)
    host = parsed.hostname
    global ALLOWED_HOST, ALLOWED_SCHEME, ALLOWED_PORT
    ALLOWED_HOST, ALLOWED_SCHEME, ALLOWED_PORT = host, parsed.scheme, parsed.port
    origin = f"{parsed.scheme}://{parsed.netloc}"

    findings, seen, notes, checked = [], set(), [], []
    status, headers, page = fetch(base)
    if status is None:
        sys.stderr.write(f"Could not reach {base}: {page}\n")
        sys.exit(4)
    checked.append(base)
    if parsed.scheme == "http":
        notes.append("The site was given as http://. Make sure it redirects to https:// so logins and forms are encrypted.")
    scan_text(page, base, findings, seen)

    srcs = re.findall(r"<script[^>]+src=[\"']([^\"']+)[\"']", page, flags=re.I)
    scripts = []
    for s in srcs:
        u = urllib.parse.urljoin(base, s)
        if same_site(u) and u not in scripts:
            scripts.append(u)
    skipped_external = len({urllib.parse.urlparse(urllib.parse.urljoin(base, s)).hostname for s in srcs} - {host})
    for u in scripts[:MAX_SCRIPTS]:
        st, hd, body = fetch(u)
        if st == 200:
            checked.append(u)
            scan_text(body, u, findings, seen)
            if re.search(r"//[#@] sourceMappingURL=(?!data:)\S+\.map", body[-500:]):
                mp = urllib.parse.urljoin(u, re.search(r"sourceMappingURL=(\S+)", body[-500:]).group(1))
                ms, _, _ = fetch(mp)  # fetch() refuses any other host
                if ms == 200:
                    findings.append({"severity": "medium", "type": "JavaScript source map is public (shows your original source code to anyone)", "location": mp, "value_masked": ""})
    if len(scripts) > MAX_SCRIPTS:
        notes.append(f"Only the first {MAX_SCRIPTS} of {len(scripts)} scripts were checked.")
    if skipped_external:
        notes.append(f"Scripts from {skipped_external} other domain(s) were not checked (they are not your site).")

    for path, sig in SENSITIVE_PATHS:
        st, _, body = fetch(origin + path)
        if st == 200 and sig.search(body or ""):
            findings.append({"severity": "high", "type": f"{path} is publicly downloadable", "location": origin + path, "value_masked": ""})
            if path == "/.env":
                scan_text(body, origin + path, findings, seen)

    blob = page + " ".join(scripts)
    if re.search(r"https://[a-z0-9]{20}\.supabase\.co", page) or any(f["type"].startswith("Supabase") for f in findings):
        notes.append("This site uses Supabase. The public (anon) key is meant to be visible; safety depends on Row Level Security being on for every table. Run the Supabase check in the checklist.")
    if re.search(r"firebaseapp\.com|firebaseio\.com|firebasestorage", page) or "firebase" in blob.lower():
        notes.append("This site appears to use Firebase. Its web config is meant to be public; safety depends on your Firestore, Realtime Database and Storage security rules. Review them with the checklist.")

    for f in findings:
        f.pop("_value", None)
    order = {"high": 0, "check": 1, "medium": 2, "info": 3}
    findings.sort(key=lambda f: (order.get(f["severity"], 9), f["location"]))
    result = {"site": base, "urls_checked": checked, "findings": findings, "notes": notes}
    if "--json" in flags:
        print(json.dumps(result, indent=2))
        return
    print(f"Checked {len(checked)} URL(s) on {host}")
    if not findings:
        print("No exposed secrets found in what visitors can download. This does not prove there are none.")
    for f in findings:
        print(f"[{f['severity'].upper()}] {f['type']} at {f['location']} {f['value_masked']}".rstrip())
    for n in notes:
        print("Note: " + n)


if __name__ == "__main__":
    main()

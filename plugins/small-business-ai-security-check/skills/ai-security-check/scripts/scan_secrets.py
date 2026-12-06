#!/usr/bin/env python3
"""Scan a folder you own for exposed API keys and other secrets.

Read-only. Nothing is sent anywhere. Found values are masked in the output.
Usage: scan_secrets.py <folder> [--history] [--json]
  --history  also scan the git history of the folder (if it is a git repository)
Part of the small-business-ai-security-check plugin by KAF World Digital Ltd (MIT licence).
"""
import base64
import json
import os
import re
import subprocess
import sys

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".next/cache", ".cache"}
MAX_BYTES = 2_000_000

# (id, label, severity, regex). Severity: high = secret that gives access or costs money.
PATTERNS = [
    ("anthropic", "Anthropic API key", "high", r"sk-ant-(?:api|admin)\d{2}-[A-Za-z0-9_\-]{80,}"),
    ("openai", "OpenAI API key", "high", r"sk-(?:proj-|svcacct-|admin-)?[A-Za-z0-9_\-]{32,}"),
    ("google", "Google API key (Gemini, Maps, Firebase and others share this format)", "check", r"AIza[0-9A-Za-z_\-]{35}"),
    ("aws", "AWS access key ID", "high", r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    ("stripe", "Stripe live secret or restricted key", "high", r"\b(?:sk|rk)_live_[0-9A-Za-z]{20,}"),
    ("github", "GitHub token", "high", r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{50,})"),
    ("slack", "Slack token", "high", r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    ("huggingface", "Hugging Face token", "high", r"\bhf_[A-Za-z0-9]{34,}"),
    ("groq", "Groq API key", "high", r"\bgsk_[A-Za-z0-9]{40,}"),
    ("xai", "xAI API key", "high", r"\bxai-[A-Za-z0-9]{60,}"),
    ("replicate", "Replicate API token", "high", r"\br8_[A-Za-z0-9]{30,}"),
    ("private_key", "Private key block", "high", r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY(?: BLOCK)?-----"),
    ("jwt", "JSON Web Token", "jwt", r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    ("generic", "Hard-coded value named like a secret", "medium",
     r"(?i)\b[\w\-]*(?:api[_\-]?key|secret|password|passwd|token)[\w\-]*\s*[:=]\s*['\"]([^'\"\s]{16,})['\"]"),
]
COMPILED = [(i, l, s, re.compile(p)) for i, l, s, p in PATTERNS]
PLACEHOLDER = re.compile(r"(?i)(x{6,}|your[_\-]?|example|placeholder|changeme|dummy|<.*>|\$\{|process\.env|os\.environ|import\.meta\.env)")


def mask(v):
    v = v.strip()
    return v[:6] + "..." + v[-2:] if len(v) > 10 else "***"


def jwt_role(token):
    try:
        payload = token.split(".")[1]
        payload += "=" * (-len(payload) % 4)
        data = json.loads(base64.urlsafe_b64decode(payload))
        return data.get("role"), data.get("iss") or data.get("ref")
    except Exception:
        return None, None


def classify(pid, label, sev, value):
    if pid == "jwt":
        role, iss = jwt_role(value)
        if role == "service_role":
            return "high", "Supabase service_role key (bypasses all Row Level Security; must never be in client code or a repo)"
        if role == "anon":
            return "info", "Supabase anon (public) key: expected in web apps, but only safe if Row Level Security is on for every table"
        return "medium", "JSON Web Token (may be a session or API token; check what it grants)"
    if pid == "google":
        return "check", label + ": fine in a public web page only if restricted to your domain and to the APIs it needs; a key with the Gemini (Generative Language) API enabled is a secret"
    return sev, label


def scan_text(text, where, findings, seen, skip_values=None):
    for lineno, line in enumerate(text.splitlines(), 1):
        if len(line) > 5000:
            line = line[:5000]
        for pid, label, sev, rx in COMPILED:
            for m in rx.finditer(line):
                value = m.group(1) if m.groups() else m.group(0)
                if pid == "generic" and (PLACEHOLDER.search(value) or any(r.search(value) for _, _, _, r in COMPILED[:-1])):
                    continue
                if pid != "private_key" and PLACEHOLDER.search(value):
                    continue
                if pid == "openai" and value.startswith("sk-ant-"):
                    continue
                if skip_values and value in skip_values:
                    continue
                s, why = classify(pid, label, sev, value)
                key = (where, lineno, value)
                if key in seen:
                    continue
                seen.add(key)
                findings.append({"severity": s, "type": why, "location": f"{where}:{lineno}", "_value": value,
                                 "value_masked": mask(value) if pid != "private_key" else "(private key header)"})


def tracked_env_files(root):
    try:
        out = subprocess.run(["git", "-C", root, "ls-files"], capture_output=True, text=True, timeout=30)
        if out.returncode != 0:
            return None
        return [f for f in out.stdout.splitlines() if re.search(r"(^|/)\.env(\.|$)", f) and not f.endswith((".example", ".sample", ".template"))]
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if len(args) != 1 or not os.path.isdir(args[0]):
        sys.stderr.write("Usage: scan_secrets.py <folder> [--history] [--json]\n")
        sys.exit(2)
    root = os.path.abspath(args[0])
    findings, seen, files = [], set(), 0
    skipped_large, skipped_links = 0, 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = os.path.join(dirpath, name)
            try:
                if os.path.islink(path):
                    skipped_links += 1
                    continue
                if os.path.getsize(path) > MAX_BYTES:
                    skipped_large += 1
                    continue
                with open(path, "rb") as f:
                    data = f.read()
            except OSError:
                continue
            if b"\x00" in data[:4096]:
                continue
            files += 1
            scan_text(data.decode("utf-8", "replace"), os.path.relpath(path, root), findings, seen)

    notes = ["Coverage: skipped folders " + ", ".join(sorted(SKIP_DIRS)) + "; binary files; "
             f"{skipped_large} file(s) over 2 MB; {skipped_links} symbolic link(s)."]
    env_tracked = tracked_env_files(root)
    if env_tracked:
        for f in env_tracked:
            findings.append({"severity": "high", "type": ".env file is committed to git (anyone with the repository can read it)", "location": f, "value_masked": ""})
    if env_tracked is None:
        notes.append("Not a git repository, or git is not installed: committed-file and history checks skipped.")
    elif os.path.exists(os.path.join(root, ".env")):
        gi = os.path.join(root, ".gitignore")
        ignored = os.path.exists(gi) and re.search(r"(?m)^\s*/?\.env\*?\s*$|^\s*\.env\.\*?", open(gi, encoding="utf-8", errors="replace").read())
        if not ignored:
            findings.append({"severity": "medium", "type": ".env exists but is not listed in .gitignore, so it could be committed by mistake", "location": ".gitignore", "value_masked": ""})

    if "--history" in flags and env_tracked is not None:
        try:
            log = subprocess.run(["git", "-C", root, "log", "-p", "--all", "--no-color", "-U0", "--max-count=500"],
                                 capture_output=True, text=True, timeout=120, errors="replace")
            before = len(findings)
            added = "\n".join(l[1:] for l in log.stdout.splitlines() if l.startswith("+") and not l.startswith("+++"))
            current = {f.get("_value") for f in findings}
            scan_text(added, "git history", findings, seen, skip_values=current)
            notes.append(f"Scanned the last 500 commits; {len(findings) - before} item(s) found only in history. A key removed from the code is still exposed if it is in history: rotate it.")
        except subprocess.TimeoutExpired:
            notes.append("Git history scan timed out.")

    for f in findings:
        f.pop("_value", None)
    order = {"high": 0, "check": 1, "medium": 2, "info": 3}
    findings.sort(key=lambda f: (order.get(f["severity"], 9), f["location"]))
    result = {"folder": root, "files_scanned": files, "findings": findings, "notes": notes}
    if "--json" in flags:
        print(json.dumps(result, indent=2))
        return
    print(f"Scanned {files} files in {root}")
    if not findings:
        print("No exposed secrets found by pattern. This does not prove there are none.")
    for f in findings:
        print(f"[{f['severity'].upper()}] {f['type']} at {f['location']} {f['value_masked']}".rstrip())
    for n in notes:
        print("Note: " + n)


if __name__ == "__main__":
    main()

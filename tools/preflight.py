"""Pre-flight check: finds text the Claude plugin directory scan refuses.

Run from the repo root:  python tools/preflight.py [plugins/<name> ...]
With no arguments it checks every plugin under plugins/.
Exit code 0 = clean, 1 = findings to fix before pushing to main.
"""
import json, pathlib, re, sys

RULES = [
    ("web address", r"https?://|\bwww\.|\b[\w-]+\.(com|org|net|io|dev|ai|co|uk|app)\b"),
    ("email address", r"\b[\w.+-]+@[\w-]+\.[\w.]+\b"),
    ("variable", r"\$\{|\$[A-Z_]{2,}"),
    ("command or package tool", r"\b(npm|npx|pip|pip3|curl|wget|brew|apt|yarn|pnpm|git clone|chmod|sudo|powershell|bash)\b"),
    ("install or download step", r"\b(install|download|uninstall)\w*\b"),
    ("settings or agent file name", r"\.mcp\.json|plugin\.json|CLAUDE\.md|AGENTS\.md|settings\.json|\.env\b|\b[\w-]+\.(md|json|ya?ml|py|sh|js|ts|map)\b"),
    ("hook name", r"\b(SessionStart|PreToolUse|PostToolUse|UserPromptSubmit|SubagentStop)\b"),
    ("Claude Code option", r"--[a-zA-Z][\w-]+|\ballowed-?tools\b"),
    ("character code", r"&#\d+;|&#x[0-9a-fA-F]+;|&[a-z]+;"),
    ("code that looks like an address", r"\b(window|document|globalThis)\.\w+"),
    ("regex or code pattern", r"\\[bdswBDSW]|\[[A-Za-z0-9]-[A-Za-z0-9][^\]]*\]\{|\(\?i\)"),
    ("user_config option", r"user_config\."),
    ("link that is not plain text](target)", r"\]\([^)]*\s[^)]*\)"),
]
# Link fields in plugin.json may hold addresses; everything else may not.
LINK_FIELDS = {"homepage", "url", "repository", "privacyPolicyUrl", "supportUrl", "documentationUrl"}
SKIP_DIRS = {"evals", ".git", "results"}
TEXT_EXT = {".md", ".json", ".txt", ".yaml", ".yml"}

def strip_link_fields(obj):
    if isinstance(obj, dict):
        return {k: strip_link_fields(v) for k, v in obj.items() if k not in LINK_FIELDS}
    if isinstance(obj, list):
        return [strip_link_fields(v) for v in obj]
    return obj

def check_file(path):
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    if path.name == "plugin.json":
        text = json.dumps(strip_link_fields(json.loads(text)), indent=1)
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        for label, pat in RULES:
            for m in re.finditer(pat, line):
                found.append((n, label, m.group(0)))
    return found

def main():
    root = pathlib.Path.cwd()
    targets = [root / a for a in sys.argv[1:]] or sorted((root / "plugins").iterdir())
    total = 0
    for plug in targets:
        if not plug.is_dir():
            continue
        hits = []
        for f in sorted(plug.rglob("*")):
            if f.is_file() and f.suffix in TEXT_EXT and not (SKIP_DIRS & set(f.relative_to(plug).parts)):
                for n, label, word in check_file(f):
                    hits.append(f"  {f.relative_to(plug)}:{n}  {label}: {word}")
        total += len(hits)
        print(f"{'PASS' if not hits else 'FIX '}  {plug.name}  ({len(hits)} findings)")
        print("\n".join(hits[:60]))
    sys.exit(1 if total else 0)

if __name__ == "__main__":
    main()

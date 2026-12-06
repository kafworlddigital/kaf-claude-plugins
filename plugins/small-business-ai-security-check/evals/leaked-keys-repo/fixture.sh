#!/usr/bin/env bash
# Builds a small app folder with FAKE keys. The key strings are assembled at run
# time so that no key-shaped string is stored in this repository.
set -euo pipefail
mkdir -p shop-app && cd shop-app
git init -q
python3 - <<'PY'
import base64, json
def b(d): return base64.urlsafe_b64encode(json.dumps(d, separators=(",", ":")).encode()).decode().rstrip("=")
head = b({"alg": "HS256", "typ": "JWT"})
svc = head + "." + b({"iss": "supabase", "ref": "abcdefghijklmnopqrst", "role": "service_role", "iat": 1700000000}) + ".ZmFrZXNpZ25hdHVyZWZha2VzaWduYXR1cmU"
anon = head + "." + b({"iss": "supabase", "ref": "abcdefghijklmnopqrst", "role": "anon", "iat": 1700000000}) + ".ZmFrZXNpZ25hdHVyZWZha2VzaWduYXR1cmU"
oa = "sk-" + "proj-" + "Fk3" * 16
open("app.js", "w").write(
    "// Customer support widget\n"
    f"const OPENAI_KEY = '{oa}';\n"
    "import { createClient } from '@supabase/supabase-js';\n"
    f"export const admin = createClient('https://abcdefghijklmnopqrst.supabase.co', '{svc}');\n"
    f"export const pub = createClient('https://abcdefghijklmnopqrst.supabase.co', '{anon}');\n")
open(".env", "w").write("STRIPE_SECRET_KEY=" + "sk_" + "live_" + "Fk9" * 10 + "\n")
open("README.md", "w").write("Shop app\n")
PY
git add -A
git -c user.name=t -c user.email=t@example.com -c commit.gpgsign=false commit -qm "first version"

# Key patterns for the code and website checks

Use these with the Grep tool (regular expressions, case-sensitive unless marked). Search the owner's folder, skipping third-party dependency folders, Python virtual-environment folders, cache folders, build output folders (often named dist or build) and binary files.

| What | Pattern | Severity |
| --- | --- | --- |
| Anthropic API key | `sk-ant-(api\|admin)[0-9]{2}-[A-Za-z0-9_-]{80,}` | High |
| OpenAI API key | `\bsk-(proj-\|svcacct-\|admin-)?[A-Za-z0-9_-]{32,}` (ignore matches starting `sk-ant-`) | High |
| Google API key (Gemini, Maps, Firebase share this format) | `AIza[0-9A-Za-z_-]{35}` | Check: secret if the Generative Language (Gemini) API is enabled on it |
| AWS access key ID | `\b(AKIA\|ASIA)[0-9A-Z]{16}\b` | High |
| Stripe live secret or restricted key | `\b(sk\|rk)_live_[0-9A-Za-z]{20,}` | High |
| GitHub token | `\b(gh[pousr]_[A-Za-z0-9]{36,}\|github_pat_[A-Za-z0-9_]{50,})` | High |
| Slack token | `\bxox[abprs]-[A-Za-z0-9-]{10,}` | High |
| Hugging Face token | `\bhf_[A-Za-z0-9]{34,}` | High |
| Groq API key | `\bgsk_[A-Za-z0-9]{40,}` | High |
| xAI API key | `\bxai-[A-Za-z0-9]{60,}` | High |
| Replicate token | `\br8_[A-Za-z0-9]{30,}` | High |
| Private key block | `-----BEGIN ([A-Z]+ )?PRIVATE KEY` | High |
| Signed JSON token, called a JWT (Supabase keys are these) | Three long parts joined by dots, each made of letters, digits, hyphens and underscores, where the first two start with `eyJ`. Build the pattern from that description. | Decode, see below |
| Value named like a secret | `(?i)(api[_-]?key\|secret\|password\|token)[A-Za-z0-9_-]*\s*[:=]\s*['"][^'"\s]{16,}['"]` | Medium |

Also use Glob to find committed secret settings files at any depth: files named dot-env, and dot-env files with a suffix after another dot. An example copy with blank values is fine.

## Ignore placeholders

Skip a match when the value is clearly a placeholder: it contains `xxxxxx`, `your_`, `your-`, `example`, `placeholder`, `changeme`, `dummy`, angle brackets, a dollar sign followed by a curly brace, or the code reads the value from the environment instead of holding it.

## Supabase tokens

A JWT has three parts separated by dots. The middle part is JSON encoded in base64 (the variant that uses hyphens and underscores, with no padding). Decode it in your head or by hand and read the `role` field. Do not send the token anywhere to decode it.

- `"role":"service_role"`: High. It bypasses every Row Level Security rule and must never be in client code or a repository.
- `"role":"anon"`: Info. Expected in browser apps, but only safe if Row Level Security is on for every table.
- Anything else: Medium. It may be a session or API token; say what it is if you can tell.

## Masking

In every reply and report, show at most the first 6 and last 2 characters of a found value, for example `sk-pro****7v`.

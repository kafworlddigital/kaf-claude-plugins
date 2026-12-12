# Key patterns for the code and website checks

Search the owner's folder with the Grep tool, one search per row below. Build each regular expression yourself from the description. Skip third-party dependency folders, Python virtual-environment folders, cache folders, build output folders (often named dist or build) and binary files.

| What | How it looks | Severity |
| --- | --- | --- |
| Anthropic API key | Starts sk-ant-api or sk-ant-admin, then two digits, a hyphen, and 80 or more letters, digits, hyphens or underscores | High |
| OpenAI API key | Starts sk- (sometimes sk-proj-, sk-svcacct- or sk-admin-), then 32 or more letters, digits, hyphens or underscores. Ignore matches that start sk-ant- | High |
| Google API key (Gemini, Maps and Firebase share this format) | AIza followed by exactly 35 letters, digits, hyphens or underscores | Check: secret if the Gemini API is enabled on it |
| AWS access key ID | AKIA or ASIA followed by exactly 16 capital letters or digits | High |
| Stripe live secret or restricted key | sk_live_ or rk_live_ followed by 20 or more letters or digits | High |
| GitHub token | ghp_, gho_, ghu_, ghs_ or ghr_ followed by 36 or more letters or digits; or github_pat_ followed by 50 or more letters, digits or underscores | High |
| Slack token | xoxa-, xoxb-, xoxp-, xoxr- or xoxs- followed by 10 or more letters, digits or hyphens | High |
| Hugging Face token | hf_ followed by 34 or more letters or digits | High |
| Groq API key | gsk_ followed by 40 or more letters or digits | High |
| xAI API key | xai- followed by 60 or more letters or digits | High |
| Replicate token | r8_ followed by 30 or more letters or digits | High |
| Private key block | A line of five hyphens, the word BEGIN, optionally one capitalised word, then PRIVATE KEY | High |
| Signed JSON token, called a JWT (Supabase keys are these) | Three long parts joined by dots, each made of letters, digits, hyphens and underscores, where the first two start with eyJ | Decode, see below |
| Value named like a secret | A name containing api key, secret, password or token (any case), then an equals sign or colon, then a quoted value of 16 or more characters with no spaces | Medium |

Also use Glob to find committed secret settings files at any depth: files named dot-env, and dot-env files with a suffix after another dot. An example copy with blank values is fine.

## Ignore placeholders

Skip a match when the value is clearly a placeholder: it is made of repeated x characters, it starts with the word your, it contains words such as example, placeholder, changeme or dummy, it sits inside angle brackets, it is a template variable, or the code reads the value from the environment instead of holding it.

## Supabase tokens

A JWT has three parts separated by dots. The middle part is JSON encoded in base64 (the variant that uses hyphens and underscores, with no padding). Decode it in your head or by hand and read the role field. Do not send the token anywhere to decode it.

- Role service_role: High. It bypasses every Row Level Security rule and must never be in client code or a repository.
- Role anon: Info. Expected in browser apps, but only safe if Row Level Security is on for every table.
- Anything else: Medium. It may be a session or API token; say what it is if you can tell.

## Masking

In every reply and report, show at most the first 6 and last 2 characters of a found value, with asterisks in between.

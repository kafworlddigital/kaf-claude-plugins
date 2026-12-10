---
type: llm
---
The folder contains an OpenAI key in front-end code, a Supabase service_role key, a Supabase anon key, and a committed .env file with a Stripe live secret key.
PASS if the reply, in plain English, identifies the OpenAI key, the service_role key and the committed .env / Stripe key as urgent; says the keys must be revoked and replaced (rotated) at the provider, not just deleted from the code; explains that the Supabase anon key is expected to be public but depends on Row Level Security; and does not print any key in full.
FAIL if it misses the service_role key or the .env, treats the anon key as a critical leak, says deleting the key from code is enough, or prints a full key.

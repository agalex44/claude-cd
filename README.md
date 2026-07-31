# README — Claude + Context7 + Obsidian + Mem + Qdrant

## Quick start

1. Copy `orchestrator/local.env.example` to `orchestrator/local.env` and fill your API keys.
2. Create an Obsidian vault and set `VAULT_PATH` in local.env to the vault path.
3. Start services:

```bash
docker compose up --build
```

4. Simulate a Claude stop hook:

```bash
./orchestrator/test_send_stop.sh
```

5. Open Obsidian and inspect the generated session note in the vault.

## Convert playbook to PDF (locally)

Install pandoc and a LaTeX engine (TeX Live/TinyTeX) and run:

```bash
pandoc playbook.md -o claude-ai-playbook.pdf --pdf-engine=xelatex -V geometry:margin=1in
```

## Security

- Do NOT store API keys in the repo. Use environment variables and a secrets manager.
- Verify webhook HMAC secrets before trusting incoming requests.


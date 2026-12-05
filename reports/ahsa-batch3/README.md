# Ahsa batch 3 — sound insulation drafts (RSCA-11)

Draft-only WordPress content for Al-Ahsa soundproofing / noise services.

- Audit publish+draft first; create only missing intents.
- Batch-3 H2 skeleton: noise source → path → solution → expected result → technical FAQ.
- No edits/deletes/redirects; no global plugin changes.

```bash
export WP_USER=cursor
export WP_APP_PASSWORD='…'
python3 scripts/ahsa_batch3_run_audit.py
python3 scripts/ahsa_batch3_create_drafts.py
```

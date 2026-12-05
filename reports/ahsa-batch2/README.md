# Ahsa batch 2 — waterproof / thermal insulation drafts (RSCA-10)

Draft-only WordPress content for Al-Ahsa insulation services.

- Audit first against publish+draft; skip existing roof-insulation intent (post 23828).
- Create specialized drafts with batch-2 H2 skeleton (surface → material → prep/exec → mistakes → materials FAQ).
- No edits/deletes/redirects of existing posts; no global plugin changes.

## Scripts

```bash
export WP_USER=cursor
export WP_APP_PASSWORD='…'
python3 scripts/ahsa_batch2_run_audit.py
python3 scripts/ahsa_batch2_create_drafts.py
```

## Outputs

- `ahsa_batch2_audit.csv`
- `ahsa_batch2_creation_report.csv`
- `ahsa_batch2_final_report.md`
- Store mirrors under the project `docs/` folder.

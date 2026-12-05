# SA taxonomy linking (RSCA-9)

Additive city + category linking for `/sa` posts via WP REST.

```bash
export WP_USER=cursor
export WP_APP_PASSWORD='…'   # Application Password — never commit
export RSCA_WORKERS=4
export RSCA_APPLY_SLEEP=0.35

python3 scripts/sa_taxonomy_link.py --phase inventory
python3 scripts/sa_taxonomy_apply_fast.py
```

Reports land in `reports/sa-taxonomy/` and sync to the Project store `docs/sa_taxonomy_*`.

# Example: execution-quality Final Response

Implemented the requested install safety change. `scripts/install_local.py` now skips existing installed skills by default and only overwrites them with `--force`. The JSON output reports `installed`, `skipped`, `overwritten`, and `force`, so users can see exactly what happened.

Verification run:

```text
python -m unittest tests.test_skill_scripts
17 tests OK

python scripts\validate_all.py
Validation passed

python scripts\install_local.py --dry-run
Returned installed/skipped/overwritten status fields
```

Changed files:

- `scripts/install_local.py`
- `tests/test_skill_scripts.py`
- `README.md`
- `docs/INSTALL.md`

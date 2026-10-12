# Theory386 publication preparation

Root-only helpers for one standalone campaign. See
[engineering preparation](../engineering-prep/README.md). Exact capture pins
supply inherited counts. Root's `publication-contract-v1.json` supplies new
counts; `root/input-versions-v1.json` selects all seven current role versions.
Historical role paths follow the immutable published385 map.

Run these engineering checks before admission:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/publication-prep/selfcheck_v1.py
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/publication-prep/selfcheck_context_v1.py
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/publication-prep/selfcheck_versions_v1.py
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/publication-prep/preflight_v1.py --missing
```

Only after fresh root-reviewed mathematics, runtime, trajectory, source,
coverage, residual and successor inputs exist:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/publication-prep/preflight_v1.py --stage publish
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/publication-prep/run_publication_v1.py all
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/publication-prep/run_publication_v1.py all --apply
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/publication-prep/run_publication_v1.py activate
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/publication-prep/run_publication_v1.py activate --apply
```

Treat each command as a separate root decision. `all` makes an in-memory plan;
`--apply` installs immutable artifacts and appends the guarded ledger. Activation
prechecks and atomically replaces the two mutable search aliases. Interrupted
activation is repeatable; completed continuity append is not rerun. Source reads
may use either pinned mirror; writes to those mirrors are rejected. No helper
performs Git operations that change the repository or changes the tool goal.
Publication leaves goal completion false until actual closure and push checks.

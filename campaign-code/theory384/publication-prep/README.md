# Theory384 publication-prep

Root-only migrated engineering for campaign 4 of 5. The exact
predecessor capture supplies baseline, service prefix, ledger, work and frontier
manifest numbers. No mathematical input, authority, count or baseline is invented.
See `../engineering-prep/README-v2.md` and `migration-receipt-v2.json` here.

Run the selfchecks after preparation. Publication commands require all fresh
root-reviewed mathematical, runtime, trajectory, source and coverage inputs.
The exact seven-role map at `../root/input-versions-v1.json` selects current
versions; historical predecessor inputs follow their immutable published map.
Never substitute a guessed v1 predecessor file. Root must freshly review the
migration and campaign outputs before admission and closure.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory384/publication-prep/selfcheck_v1.py
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory384/publication-prep/selfcheck_context_v1.py
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory384/publication-prep/selfcheck_versions_v1.py
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory384/publication-prep/preflight_v1.py --missing
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory384/publication-prep/preflight_v1.py --stage publish
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory384/publication-prep/run_publication_v1.py all
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory384/publication-prep/run_publication_v1.py all --apply
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory384/publication-prep/run_publication_v1.py activate
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory384/publication-prep/run_publication_v1.py activate --apply
```

The commands are a sequence of separate root decisions, not a batch to run
immediately. Closure requires literal manual validation, official continuity,
protected paper execution effort and the complete successor. Commit synthesis
and verify a genuinely clean tree before `observe-clean`; then commit/push its
documentary receipt and check clean/upstream state. These helpers never mutate
Git or the tool goal. Goal completion remains false even at Theory385 until the
five actual closures, complete Theory386 successor and final chain audit pass.

Conservative inherited policy: zero new native rules/interfaces, no whole-binding
or broad-parent closure, no automatic companion facets, evaluation-only learned
trajectory lane, and zero automatic promotions. Changes to these policies need
their own explicitly reviewed implementation, not silent reuse of this serializer.

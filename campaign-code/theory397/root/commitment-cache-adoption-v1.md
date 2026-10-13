# Optional invocation cache: root engineering admission

Root reviewed the exact canonical `check_ref` implementation, the additive
`commitment-checker-cache/research_commitments_cached_v2.py`, its 32 controls,
and `commitment-checker-cache-review/advisory-v1.json` with 24 independent
control groups. V2 is admitted for explicit invocations on frozen inputs.
The canonical checker, default route, ledger and mathematical authority remain
unchanged. V1 and its corrected CLI-help defect remain historical evidence.

The wrapper executes the pinned canonical source. Each distinct contained
content/digest must first pass the original full-file check, and every local
content is rehashed by the original checker before successful output is
released. Exact external qualifications still execute upstream on every call.
Path, root, symlink, file identity and Git revision changes reject the run.
Concurrent mutation may fail more strictly than the uncached checker; this is
not an atomic filesystem snapshot. Ledger, scope and pointer must also stay
fixed during the invocation. Unsupported checker source versions reject.

The observed bottleneck is redundant hashing: the 2822-event ledger has 70437
direct references but 1673 distinct path/commit/digest identities. Stat-only
inventory estimates 1.753 TB per uncached project pass and 1.091 GB of distinct
content. These estimates explain the maintenance change; they confer no
mathematical authority and are not measured whole-run speedups.

Root authorized actual cached closure and successor invocations after source
inspection. Their output and actual execution disposition are recorded in
`commitment-checker-invocations-v1.json`. An unfinished uncached scan is never
reported as a passing complete scan. This general evidence-checking maintenance
earns no protected paper-to-execution credit or new mathematical result.

The optional command is:

```sh
python3 -B campaign-code/theory397/commitment-checker-cache/research_commitments_cached_v2.py validate --scope planning/after-theory397/scope-v1.json
```

Authority: root engineering admission only; automatic promotions = 0.

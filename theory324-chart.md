# Theory324 — enforced advisory-chart code closure

This is a separately versioned runtime maintenance boundary, not a new
mathematical receiver. Theory323's chart audit and runtime review remain
historical evidence with their original scope. No historical implementation,
cache directory, atlas record, or mathematical authority is changed.
`automatic_promotions = 0`.

## Expected evidence and trust root

`apoly/theory324_chart_guard.py` anchors
`theory324-chart-code-pins-v1.json` with a literal expected SHA-256. The wrapper
does not accept a caller-supplied expected digest, resample expectations from
current source bytes, or trust a manifest merely because its internal hashes
are mutually consistent. It verifies the manifest's exact bytes, schema,
required dependency set, and each pinned file. Expected pins are exposed only
through an immutable mapping. Missing files and changed manifests fail closed.

The eleven-file code closure covers the Theory324 CLI routing, inherited
Theory323 query/adapter validation, managed chart adapter, managed cache,
global-index and mechanism-library import dependencies, V3/V2/V1 chart source
files, and federated/persistent atlas implementations. V1 is conservatively
retained in the audited chart family; its constructor is not used by this path.
The imported module locations, where already loaded, must also match the
expected repository source paths.

The guard is the trust root, not a member of its own expected-pin manifest.
Including its literal manifest digest in a manifest that hashed the guard
would create a circular pin. A publication receipt may record the guard's
own digest separately; that receipt is not the runtime root of trust.

The trusted boundary is this guard and the ordinary Python interpreter and
standard library. This checks source files at defined execution boundaries;
it is not a sandbox, signature system, hermetic Python loader, or protection
against arbitrary monkeypatching, malicious bytecode caches, an edited guard,
a deliberately bypassed entry point, or hostile change-and-restore races
between checks. No such adversarial runtime guarantee is claimed.

## Actual execution path

The current CLI supplies the raw validated-input candidate to
`run_chart(query, root=..., manifest=..., overlay=..., adapters=...)`.
The wrapper itself performs the inherited operator validation. Its initial
imports are standard-library-only, so the expected code closure is checked
before the local validators or chart implementation are imported.

Code is checked before import, after import, before construction, after
construction, and after execution and connection closure, including exceptional
exits. A result computed before a dependency or pin-manifest change is not
returned. `code_closure_status()` provides a separate checked advisory receipt;
the original V3 chart result, including its original digest, stays unchanged.

The wrapper instantiates the actual `ManagedChartDriver`, not a test replica.
Its atlas's constructor-frozen canonical-source pins are verified before
`driver.run` and again afterward. Connection closure is attempted even if this
last source verification fails. The managed constructor already handles its
own failure cleanup.

With no explicit `cache_dir`, the same managed default remains active:
`/home/ogi-agent/.cache/poly-complex/atlas-v2`, a 2 GiB logical-file byte cap,
at most three owned snapshots, and live-reader leases. No legacy persistent
constructor, legacy in-memory constructor, or old `/tmp` cache builder is
introduced. The inherited managed cache still uses its reviewed canonical
`FederatedAtlas._build` routine against the bounded disk SQLite connection;
that is not the historical in-memory constructor.

## Bounded validation

The regression suite copies the exact pinned source closure into temporary
directories and runs fresh subprocesses against a two-node canonical atlas.
All deliberate file mutations stay inside those temporary copies. It checks:

- Every dependency, including CLI routing, rejects an edit before construction.
- A recomputed, self-asserted manifest and a byte-stale manifest both reject.
- Missing manifest, missing code, and wrong import origin reject.
- Real managed-chart results equal direct managed-chart results, preserve the
  strict coefficient separation, and reuse the owned projection.
- Default managed cache budgets remain unchanged; legacy constructors are
  trapped and never called.
- The actual Theory324 CLI chart branch succeeds without importing a native
  backend and returns a rejection after a chart dependency is edited.
- Code or manifest edits during execution, and CLI edits during close, reject
  the result; active chart connections are closed.
- Missing canonical sources reject on cold and cached paths; source edits
  during execution reject and close the connection.
- Hard-axis relaxation, nonfinite or Boolean budgets, and out-of-bound finite
  query controls reject before cache construction.

Command:

```text
PYTHONPATH=apoly python -m unittest discover -s tests -p test_theory324_chart_guard.py -v
```

Result: all 14 tests passed. The exact expected-pin manifest SHA-256 is
`fb23a1cb6e567871a3a004b32d01273d1fdd66e748be873ec13a5a6c71946576`.

These finite fixtures establish the tested operational boundaries only. They
do not establish universal retrieval equivalence, improved discovery yield,
native mathematical correctness, or any automatic promotion capability.

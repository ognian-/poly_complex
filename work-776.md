# Work 776 — Read-only seal of the smooth weighted campaign

Status: complete. Date: 2026-09-02.

The campaign closes with the read-only capstone
[apoly/smooth_weighted_capstone.py](apoly/smooth_weighted_capstone.py) and its
canonical archive
[evidence/smooth-weighted-capstone-v1.json](evidence/smooth-weighted-capstone-v1.json).
The capstone imports only Python standard-library readers, imports no campaign
builder, invokes no dynamic execution, and contains no mutating filesystem
call or writable `open` call.

## Sealed surface

The capstone pins or independently rehashes 62 distinct artifacts:

- all eighteen Work notes from Work 758 through Work 775;
- all eighteen evidence archives, including the Theory 52 publication;
- all eighteen Python implementation/checker modules;
- Theory 52, its fifty-record theorem ledger, and the observer atlas;
- the five updated living synthesis documents; and
- the 23-theorem Lean spine.

The 59 pins nested in the publication archive are checked again rather than
trusted transitively. All 326 campaign checks pass. The ledger retains 38
closed or scoped results and twelve named reopenings, T52.39 through T52.50,
whose dependencies all resolve.

## Sealed result

The campaign establishes, in its declared finite and formal scopes:

- a weighted inside/outside chart with exact first and second jets;
- an invertible finite-truncation Catalan parameter connection whose
  all-orders jet naturality follows from the base identity;
- finite generated diffeological plots, sheaf descent, and D-topological
  homology shadows;
- kernel-pair descent separated from tangent conditions;
- metric gradients and connection-corrected Hessians;
- determinant-line and maximal-minor rank-loss objects;
- gauge-covariant associahedral holonomy and retained metric defects;
- a residual-complete observer lattice; and
- typed path-groupoid representations as the common transport interface.

The final qualifier matters: rational-linear transport, metric transport,
sheet permutations, additive winding, and proof boundaries share an interface
without becoming one coefficient object. Reflective ranking remains a source
of visibility only.

The twelve reopenings preserve the discovery frontier: genuine
diffeological/sheaf comparison, analytic Catalan continuation, nonlinear
covariant folds, ramification versus monodromy, enriched ETP, chart Hodge
theory, differential/integral object-per-dimension, factorization local
systems, amplituhedron transport, unknown-corpus reflection,
superoptimization, and a possible global stratified relation stack.

## Reproduction

```bash
python3 apoly/smooth_weighted_capstone.py
```

All 32 capstone checks pass. Archive SHA-256:
`bc44359b7f9f854f1e512a7b08d5d12b48b5f375d6e7a58d3267205e396a0204`.
Report digest:
`2e69457bf5393678a47135eaab2135014fe7116b1e57b6a0c91cfe92e5999d04`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**

# Work 745 — A seed grammar for the global relation complex

## Result

The chart now has a declarative, typed seed grammar spanning twelve active
lineages rather than a hand-picked polynomial vocabulary.  Its 21 object types
and 30 productions cover:

* the poly complex, ETP, EML, fold, and factorization;
* object-per-dimension and the Work2 topological carrier;
* metrics and positive geometry;
* virtual indexed families; and
* the younger path-integral and dynamics probes.

There are 21 constructors and nine explicit adapters.  Inputs and outputs are
typed; nine productions retain nontrivial guards; realization level is a field
of the production rather than inferred from syntax.

## What the grammar says

The grammar makes the current unification operational.  Examples include

\[
\text{System}\to\text{PresentationFiber}\to\text{FoldMap}
\to\text{Residual}\to\text{Metric},
\]

\[
\text{Polynomial}\to\text{GuardedGerm}\to\text{Jet},
\]

and

\[
\text{Topology}\to\text{ChainComplex},\qquad
\text{ProofPath}^2\to\text{ProofCell}.
\]

These paths do not assert that the objects are identical.  They expose places
where a chart may recognize a constructor, attach a guard, invoke an adapter,
or preserve a residual.

Two productions are intentionally not ordinary seeds: relation-aware positive
residue is `partly-open`, and a dynamics stable fold remains a `probe`.  Six
forbidden overclaims include raw EML reassociation, formal-to-geometric
promotion, singleton positive fibers, and completeness of this grammar.

## Evidence policy

The grammar reads seven frozen current documents/archives and verifies their
hashes.  It replays no historical Work and imports no old builder.  This is a
snapshot of usable interfaces, not an attempt to certify the history again.
The grammar is deliberately extensible: successful recognition can justify a
new production without pretending the present list is an ontology.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/global_relation_chart_grammar.py
```

Frozen evidence: [global-relation-chart-grammar-v1.json](evidence/global-relation-chart-grammar-v1.json).
It records 27/27 checks, five caught mutations, archive SHA-256
`006f625c24089e8f76cd898a690a22992f954fdc9fb6355bba86389587d1d6ca`,
and report digest
`53ce630adca278dd21e8937850a2cce9adb30f0451e617544217f1186da1a126`.

## Status

**Promoted as a seed vocabulary, explicitly not complete.**

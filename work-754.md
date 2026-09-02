# Work 754 — Candidate-blind reflection over the chart

## Search result

A generic closure miner searched one- and two-feature antecedents with minimum
support two.  It found 35 exact confidence-one implications, compressed them by
concept extent, and retained a twelve-candidate diverse shortlist.  A second
generic search found twenty minimal three-disjunct covers separating the only
visible `safe-*`/`unsafe-*` outcome pair.

The search source reads only `blind_packet`.  Static inspection confirms that
the two withheld-field tokens do not occur in it.  Reversing all records and
renaming every opaque identifier leave the structural results unchanged.

## Strong visible candidates

The shortlist contains several relations worth reconstructing:

1. `common-core` closes to `closed-boundary`, `higher-cell`,
   `many-presentations`, orientation, and safe transport;
2. `noninjective-map` closes to a visible metric residual and a safe quotient;
3. `outside-action` closes to retained fibers, many presentations, and
   semantic packing;
4. context action closes to a commuting semantic square;
5. `nonfunctional-map + relation-span` closes to retained fibers and safe
   transport; and
6. semantic packing closes to many presentations with their fiber retained.

These are observations in a twenty-record corpus, not theorems.  Their value is
that the same features were not grouped by lineage beforehand.

## A useful negative result from reflection

The safe-quotient classifier is not unique.  Twenty different minimal covers
fit the six positive and two negative cases.  Some use the mathematically
plausible triple

\[
\text{acyclic loss}\;\lor\;\text{fiber retained}\;\lor\;
\text{residual retained},
\]

while others substitute orientation, metric visibility, or syntactic packing.
The corpus alone cannot decide among them.  That underdetermination is itself
valuable: the next Work must construct fresh counterexamples rather than
promote the most attractive pattern.

## Discipline

Reflection has made candidates more visible and prioritized cross-lineage
tests.  It has not ingested any candidate into the theory.  Held-out questions,
source identities, mathematical reconstruction, and an independent checker
remain outside this search.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/geometric_chart_reflection.py
```

Frozen evidence: [geometric-chart-reflection-v1.json](evidence/geometric-chart-reflection-v1.json).
It records 24/24 checks and five caught mutations.  Archive SHA-256:
`96da2f57fe92a9e111fe03e8fda649da0b7a5f016fd3c1f34a48561d3f5a5dcd`;
report digest:
`f43916eba6989f6e1e6d7614e132722156b12dc3a08f034001a043a21c42791d`.

## Status

**Candidates visible; none promoted by search.**

# Work 746 — Candidate-blind motif recognition

## Result

The seed grammar recognizes four cross-lineage motifs from typed incidence
alone:

* an oriented signed diamond;
* an inside/outside context square;
* a nontrivial fold fiber with a residual direction; and
* a Koszul filler triangle.

The fixture deliberately uses opaque identifiers such as `n17`, `q91`, and
`k09`.  Pattern names never occur in node identifiers.  Twelve extra nodes and
eight partial near-miss edges are then mixed into the same graph.  The matcher
still returns exactly one image occurrence for each motif.

## Recognition and certification are separate

The recognizer enumerates typed injective incidence maps and checks edge kind,
direction, and sign.  Only after a structural match is found does a semantic
validator test its local law:

* the diamond signs cancel;
* the context square has four distinct corners;
* two distinct presentations share one observable with opposite residual
  directions; and
* the bounded Koszul identity realizes `d(a wedge z)=z` from `da=1`, `dz=0`.

This ordering matters.  Search makes candidates visible; it does not promote
them.  The hidden truth table is consulted only to score recovery.

Flipping one diamond incidence sign removes the match.  Partial proof, fold,
context, and Koszul decoys do not become false positives.  All four attacks are
caught.

## Consequence

The chart can now detect the same incidence shape under unrelated names and in
a carrier that is neither a tree nor a string.  This is enough to begin packed
recognition experiments, but not enough to assert grammar completeness or
scalability: the matcher is exhaustive on a 27-node bounded corpus.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/geometric_chart_recognition.py
```

Frozen evidence: [geometric-chart-recognition-v1.json](evidence/geometric-chart-recognition-v1.json).
It records 24/24 checks, four certified occurrences, twelve decoy nodes, and
four caught attacks.  Archive SHA-256:
`19a4bb4fc087b6df95a126542c66e0ee26a6c9a92b3e3e1e04f5dbdb3394afd2`;
report digest:
`0e6e20573f1fe45ee2e6112e4524dea1f789ee1f70c3033777d803c11887415e`.

## Status

**Bounded recognition promoted; completeness and scale remain open.**

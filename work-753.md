# Work 753 — A lineage-blind discovery corpus

## Result

The campaign's twelve evidence archives are converted into twenty opaque
records with 39 structural features.  Search sees identifiers such as
`R3a...`, feature sets, and integer measurements; it does not see source names,
lineage names, or the held-out questions.

The records cover safe and unsafe helper sharing, realization gaps, relational
contexts, packed ambiguity, square/pentagon cells, quotient and Schur metrics,
the relative/Koszul totalization, nonlinear divisors, positive spans, jets,
branches, integration fibers, and Pareto extraction.  Two explicit unsafe
quotient controls prevent an implication miner from learning only successes.

## Separation contract

The archive has three cryptographically digested regions:

1. `blind_packet`, the only region Work 754 may consume;
2. `sealed_answer_key`, mapping opaque identifiers back to source cases; and
3. three held-out discovery questions for later evaluation.

The questions ask, without steering search:

* what makes lossy/nonfunctional passages information-complete;
* when ambiguity deserves a higher relation cell; and
* what replaces a function under multivalued presentation transport.

The search contract can be audited statically because these fields have
different names and digests.  The corpus reads frozen evidence only; it does
not replay any historical builder.

## Discovery stance

This is deliberately a small, biased scientific corpus, not training data for
a statistical claim.  Its purpose is to make cross-lineage regularities
visible, generate falsifiable conjectures, and expose counterexamples.  Any
candidate still needs reconstruction in the source mathematics and an
external checker before ingestion.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/geometric_chart_blind_corpus.py
```

Frozen evidence: [geometric-chart-blind-corpus-v1.json](evidence/geometric-chart-blind-corpus-v1.json).
It records 24/24 checks and five caught mutations.  Archive SHA-256:
`cf526ae257f9ff488c505af5aee32eb97b191a742fc183d87e268529f675208b`;
report digest:
`916ee5bedee38328ca997d85887e9d1639a8fa0f5bbb80531d79a286bd2ace63`.

## Status

**Corpus frozen; no candidate has yet been promoted.**

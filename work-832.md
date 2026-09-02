# Work 832 — A homological–Fitting sieve raises seven review requests

Status: complete. Date: 2026-09-02.

[apoly/presentation_sieved_search.py](apoly/presentation_sieved_search.py)
runs a bounded anonymous grammar with a cheap invariant prefilter and held-out
tests. Canonical evidence is in
[evidence/presentation-sieved-search-v1.json](evidence/presentation-sieved-search-v1.json).

## Search remains an aid

The grammar considers 226 candidates over six anonymous typed families. A
cheap algebraic/homological sieve removes incompatible shapes before full
evaluation. Seven candidates survive both training and held-out gates. Five
families contribute one candidate; one contributes a pair that may be
alternate syntax or genuinely different mathematics. Their payloads and
opaque identifiers are frozen, but all are marked `review_required`; none is
promoted.

The ranker contains none of the forbidden semantic target names. Work 833
must reconstruct the requests from the anonymous archive without importing
this search implementation.

## Targeted ablation

Ten collisions are invisible to the inherited coarse packet and separated by
the full optional presentation packet. The deliberately orthogonal panel
needs all eight tested coordinates. This establishes nonredundancy on this
panel only; it does not estimate how often the lenses will matter elsewhere.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m presentation_sieved_search
```

All 14 checks pass; nine candidates survive the cheap sieve and seven survive
full held-out evaluation. Archive SHA-256:
`97af27cfb788ace3e91cdc7ee2b78a6fcd47402ffd83b91faf6a033033a07661`.
Report digest:
`95c36a67a17d9e45d0d021292ac83787c1a385e4dc06159aac841302ca485979`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**

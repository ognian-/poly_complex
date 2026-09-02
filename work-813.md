# Work 813 — Blinded ranked reflection produces eight review requests

Status: complete. Date: 2026-09-02.

[apoly/blind_ranked_reflection_search.py](apoly/blind_ranked_reflection_search.py)
runs five small grammar families on anonymous train/holdout tables and a
targeted observer ablation. Canonical evidence is in
[evidence/blind-ranked-reflection-search-v1.json](evidence/blind-ranked-reflection-search-v1.json).

## Search outcome remains opaque

The bounded grammars enumerate 188 candidates over five typed tables. Eight
pass both training and held-out gates, with family counts `2, 2, 1, 2, 1`.
Their identifiers and payload codes are frozen, but their mathematical names
are not supplied to the ranker. Inspection of the ranking entry points finds
none of the twelve forbidden target/oracle terms.

Two families each produce paired candidates, which may be alternate syntax
for one relation or genuinely different mechanisms. The search does not
decide that. Every item is marked `review_required`, none is a source of
proof, and nothing has been ingested into the theory.

## Targeted ablation is positive but scoped

Ten collision pairs share three coarse base coordinates and expose eight
anonymous optional coordinates. The old packet separates one pair; the full
packet separates all ten. No single optional coordinate suffices: the greedy
cover needs all eight on this deliberately orthogonal panel.

This does not estimate how often each lens will help on unknown mathematics.
It answers the narrower preregistered question: the new fibre carries
nonredundant distinctions that a base-only packing would erase. Each pair
must still be decoded and reconstructed from its native mathematics.

Work 814 is therefore decisive. It must use only the frozen anonymous archive,
open a separate coordinate dictionary, collapse duplicate syntax where
appropriate, and attack the campaign controls without importing this search
implementation.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import blind_ranked_reflection_search as m; print(m.self_check())'
```

Archive SHA-256:
`2a47225e4e0524c847e8c7bd1a7cc2c2a64dd59ba1b22e82b43ae98de467b01e`.
Report digest:
`5e87296795b74ce05a87fa34a8c20f7c772c106d364d05fac82fef889e083637`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**

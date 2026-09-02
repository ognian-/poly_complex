# Work 792 — Blinded reflective grammar search

Status: complete. Date: 2026-09-02.

[apoly/blind_reflective_grammar_search.py](apoly/blind_reflective_grammar_search.py)
runs a label-blind search over three typed but anonymous corpora. Evidence is
frozen in
[evidence/blind-reflective-grammar-search-v1.json](evidence/blind-reflective-grammar-search-v1.json).

## What the search could see

The engine received only:

- 169 ten-coordinate integer rows, split 135/34;
- a complete Boolean panel, independently duplicated into train and holdout;
- 36 noncommutative matrix panels, split 28/8; and
- grammar types, finite bounds, gate outcomes, anonymous coordinate span,
  and description length.

It received no mathematical names, theorem labels, target lineage, or oracle
verdict. Source inspection verifies that the ranking entry point contains
none of ten forbidden semantic tokens. Holdout rows test transfer but carry
no human annotation.

## Search outcome

The three bounded grammars generated 28,830 sparse integer queries, 192
Boolean Horn queries, and 108 noncommutative word queries. Respectively 17,
1, and 2 passed both the training and held-out gates. Their Pareto frontiers
have sizes 3, 1, and 2.

Pure Pareto pruning hid several short exact integer relations behind a
long-span relation. In the discovery-centric spirit, an eight-item
short-exact reservoir is therefore retained beside each frontier. The final
queue has eleven opaque IDs. This is an evidential reason not to freeze one
ranking ontology: a dominated candidate can still contain the relation a
human mathematician most wants to inspect.

The two matrix candidates are the two index orientations of one finite sum;
the chart correctly leaves their higher-coherence identification to review.
No search result is ingested, named as a theorem, or used as its own proof.
Work 793 must decode and reconstruct the candidates without importing this
search implementation.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import blind_reflective_grammar_search as m; print(m.self_check())'
```

All 13 checks pass. Archive SHA-256:
`9dbf2ee8326f3244a984a54811fa3ef779f61a3517417c80235c5580db90f97f`.
Report digest:
`d7f5ca9a7f248c1331c5ba5ed3eea1ef8f412a56cd41d48d808c9c4ea97eec4c`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**

# Work 900 — Proof compression is a view, not deletion

Status: complete. Date: 2026-09-03.

The heuristic grammar is implemented in
[apoly/proof_compression_grammar.py](apoly/proof_compression_grammar.py).
Its small source-isolated expansion checker is
[apoly/proof_compression_checker.py](apoly/proof_compression_checker.py), and
canonical evidence is in
[evidence/proof-compression-grammar-v1.json](evidence/proof-compression-grammar-v1.json).

## Persistent compression contract

Ninety-six fresh proof paths form an append-only ledger.  Repeated-subpath
mining proposes macros, but promotes none.  A macro enters the registry only
after the separate checker verifies its exact token expansion, typed boundary,
and guards.  Here one transparent three-step macro survives; guard and token
mutations fail.

Compressed objects are views containing stable ledger identifiers.  Every
view expands exactly to its source route, while the original manifest remains
unchanged.  Shortest, Pareto, and homotopy/residual-diverse extractions are
simultaneous selections from that manifest rather than replacement policies.
A certified higher cell relates two paths without erasing either one.

## Compression has a factorization defect

Apply Work 898 to the map from compressed references to source paths:

\[
 k[\text{views}]\longrightarrow k[\text{ledger paths}].
\]

Then `H_1` detects multiple references claiming the same source route and
`H_0` detects source routes omitted from the compression carrier.  The exact
view family is acyclic; a duplicate creates `H_1=1`, and deletion creates
`H_0=1`.  This gives proof compression a native, independently auditable
completeness criterion.

The transparent checker does not certify nontrivial semantic rewrites.  Such
rewrites still require the ordinary external obligations and higher cells.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m proof_compression_grammar
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**

# Work 778 — The observer atlas becomes a cyclic meta-grammar

Status: complete. Date: 2026-09-02.

[apoly/observer_meta_grammar.py](apoly/observer_meta_grammar.py) turns the
sealed Theory 52 atlas into an executable typed grammar. Its evidence is
[evidence/observer-meta-grammar-v1.json](evidence/observer-meta-grammar-v1.json).

## A structural discovery before search

All 25 observer objects and 25 guarded adapters receive explicit object
sorts, coefficient families, equality modes, and forgotten data.  Their 13
lineages close under the frozen adapter graph, while 25 distinct coefficient
families prevent an accidental scalar collapse.

The graph is not acyclic.  Tarjan decomposition finds exactly one nontrivial
strongly connected component:

\[
\{\text{ETP-cell},\text{typed-relation},
  \text{cycle-space},\text{holonomy}\}.
\]

This is mathematically informative.  A relation can expose an ambiguity
cycle, a typed representation evaluates its holonomy, identity holonomy can
license a filler, and that filler realizes another typed relation.  The core
coherence sector therefore cannot be handled by a one-pass DAG parser; it
needs bounded paths, fixed-point packing, or a quotient by witnessed
coherence.

## Parallel routes already exist

The grammar finds two simple routes from an ETP cell to a chain shadow:

\[
\text{ETP-cell}\to\text{chain-shadow}
\]

and

\[
\text{ETP-cell}\to\text{typed-relation}\to\text{plot-family}
\to\text{D-topology}\to\text{chain-shadow}.
\]

They have the same typed endpoints but retain different residuals.  Graph
reachability does not assert their semantic equality; it creates exactly the
parallel-route question that later Works will inspect.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import observer_meta_grammar as m; print(m.self_check())'
```

All 19 checks pass. Archive SHA-256:
`8cfc435a36b0547d11c8cf03dc1e13116090085458a682669b6a57adf604c7b0`.
Report digest:
`82cfc0282337da37558f97b5bf71e4df4c4359cbb9dc7f84e337bda2d9a3766c`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**

# Work 889 — Beck–Chevalley detects transverse versus diagonal folds

Status: complete. Date: 2026-09-03.

The executable base-change laboratory is
[apoly/beck_chevalley_nested_fold.py](apoly/beck_chevalley_nested_fold.py),
with evidence in
[evidence/Beck-Chevalley-nested-fold-v1.json](evidence/Beck-Chevalley-nested-fold-v1.json).

## Finite exact law

For a cartesian square of finite sets, pullback commutes with summation over
fibres:

\[
\boxed{g^*q_!=q'_!g'^*.}
\]

The exhaustive census checks arbitrary maps and signed weights.  Removing
one point from the pullback produces an exact comparison defect equal to
that point's weight in its affected base fibre.  Cartesianity is therefore
not merely a diagrammatic decoration; it is the hypothesis that kills a
computable loss receipt.

## Nested-fold discovery

Independent coefficient extensions `(b,u,v)` form the pullback of
`(b,u)` and `(b,v)` over `b`.  Their two fold orders obey Fubini and agree
with the full fold.  Replacing the independent pair `(u,v)` by the diagonal
`u=v` is not cartesian and loses precisely the off-diagonal contribution.

This distinguishes two structures previously easy to conflate:

- a nested tower extends one direction successively;
- a paired filtration has two transverse directions and a
  Beck–Chevalley square.

The experiment uses finite abelian sums.  Stable cofibres and derived Kan
extensions require separate semantic constructors.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m beck_chevalley_nested_fold
```

All 16 checks pass across 309,936 Beck--Chevalley panels and 4,722 missing
point controls. Archive SHA-256:
`724c02605a56400872f897587b4765490e6111034e0c8eedc5943631a3570321`.
Report digest:
`099005759d068e202e15286707e5115cfe13d24b9d893a7ed878ad8245adf71c`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**

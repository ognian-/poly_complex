# Work 790 — Cellular calculus and systems of equations

Status: complete. Date: 2026-09-02.

[apoly/cellular_calculus_systems.py](apoly/cellular_calculus_systems.py)
gives object-per-dimension a finite differential and integral semantics.
Evidence is frozen in
[evidence/cellular-calculus-systems-v1.json](evidence/cellular-calculus-systems-v1.json).

## Object-per-dimension acquires calculus content

On six oriented cellular models, the relative roles are now concrete:

\[
\begin{array}{ccl}
0&:&\text{potentials, values, and objects},\\
1&:&\text{forms, transports, and equations }df=\alpha,\\
2&:&\text{curl, integrability, and filling constraints}.
\end{array}
\]

The cellular boundary squares to zero, cochain differentiation is its
transpose, and all forty pairings satisfy discrete Stokes:

\[
\langle d\omega,c\rangle=\langle\omega,\partial c\rangle.
\]

Weighted graph Laplacians have kernel dimension `b₀` in all eighteen metric
panels, so the metric/Hodge observer connects without replacing the chain
semantics.

## Systems expose local and global residuals

The 210 exact systems `df=α` split solvability into two kinds of obstruction:

- `dα` is the local rank-two curl obstruction; and
- a closed but nonexact form carries a global `H¹` period obstruction.

On the tested contractible models, closed is equivalent to exact. On the
square cycle and figure-eight, seventy closed forms are nonexact. Whenever a
solution exists, its full solution set is an affine translate of `ker d`,
whose dimension is `b₀`; this is the constant-of-integration object.

Thus a constraint complex does more than return a Boolean answer. It retains
the obstruction class when unsolvable and the affine solution fibre when
solvable.

## Folds preserve calculus only with the right residual

A two-parallel-edge complex folds to one interval edge. The fold is a chain
map, its cochain pullback commutes with `d`, and all 45 integration pairings
are natural. A source 1-form `(a,b)` descends exactly when its vertical
residual `a-b` vanishes. Twenty-five forms confirm the equivalence.

This supplies a tested bridge among fold, ETP filling, Work2 topology,
metrics, integration, and systems of equations without identifying their
gradings.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import cellular_calculus_systems as m; print(m.self_check())'
```

All 16 checks pass. Archive SHA-256:
`d4754a0dc5966e664d60953d899c531159ceea99ac4b14fba8f1ddcf2790bef9`.
Report digest:
`1e2c53c37a6a94eeb1da587c2c6118c2b58e8928ea8507b36b82c721672a1060`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**

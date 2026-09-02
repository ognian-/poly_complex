# Work 789 — The delta residual between ramification and discriminant

Status: complete with a stated algebraic-geometric gate. Date: 2026-09-02.

[apoly/monomial_branch_residual_completion.py](apoly/monomial_branch_residual_completion.py)
tests the branch, factorization, ramification, and singularity observers for
the complex monomial plane curves `y^d=x^m`. Evidence is frozen in
[evidence/monomial-branch-residual-completion-v1.json](evidence/monomial-branch-residual-completion-v1.json).

## A strong completion identity

Let `g=gcd(d,m)`, `d'=d/g`, and `m'=m/g`. Under the standard normalization of
the monomial curve:

- there are `g` irreducible branches;
- each branch maps to the `x`-line with ramification index `d'`;
- sheet monodromy is the shift by `m` on `d` sheets, hence has `g` cycles of
  length `d'`; and
- its cycle defect equals total normalized ramification, `d-g`.

The discriminant order is much larger in singular cases. The exact missing
residual is

\[
\boxed{
\operatorname{ord}_0\!\operatorname{Disc}_y(y^d-x^m)
=(d-g)+2\delta(C,0).}
\]

Indeed,

\[
m(d-1)-(d-g)
=(d-1)(m-1)+g-1
=2\delta.
\]

Thus normalized ramification—and in this family sheet cycle defect—accounts
for the cover part, while twice the singularity delta invariant accounts for
the information lost by normalization.

## Factorization explains the same residual

Each coprime branch has

\[
\delta_{\rm branch}=\frac{(d'-1)(m'-1)}2,
\]

and each pair of distinct branches has intersection multiplicity `d'm'`.
Consequently

\[
\delta
=g\delta_{\rm branch}+\binom g2d'm'.
\]

All identities hold on 121 exact panels with `2≤d,m≤12`, spanning 68
coprime and 53 reducible curves. Forty-one equal-discriminant collisions have
different monodromy signatures, and twelve equal-cycle-defect groups have
different delta invariants. Neither observer alone is complete.

The theorem is promoted only for the monomial complex plane-curve family,
conditional here on the standard normalization, discriminant, Milnor, and
branch-intersection formulas. Work 793 will reconstruct those inputs
independently. No extension to wild characteristic is claimed.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import monomial_branch_residual_completion as m; print(m.self_check())'
```

All 16 checks pass. Archive SHA-256:
`6cb4604d85261116e305652081f0da7ed5a1413d54ab8e4b70c3fa37b4cac624`.
Report digest:
`55db16aece4f494830de8c53603d67bb63d6f32839394eb0f28d1667743c5247`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**

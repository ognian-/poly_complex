# Work 822 — Nonabelian residuals expose two strict losses

Status: complete. Date: 2026-09-02.

[apoly/nonabelian_presentation_residual.py](apoly/nonabelian_presentation_residual.py)
enumerates rational `GL2` and permutation representations of the seed.
Canonical evidence is in
[evidence/nonabelian-presentation-residual-v1.json](evidence/nonabelian-presentation-residual-v1.json).

## The full attaching word matters

Among 2,288 bounded `GL2(Z)` generator pairs satisfying `a^2=I`, the empty
second relator extends in every case, whereas the commutator extends in only
288. `S3` independently separates 12 of its 24 valid pairs. Thus both matrix
and permutation observers strictly refine the common abelian extension
shadow.

There is a second loss inside the nonabelian observer. A valid involutive
pair was found whose commutator residual is nonzero but singular:

\[
\rho([a,b])-I\ne0,
\qquad
\det(\rho([a,b])-I)=0.
\]

Its Fox composite recovers the full nonzero matrix exactly. Determinants and
maximal minors are therefore sieves, not substitutes for representation-
valued residuals.

These finite panels witness separation; they do not classify either
presented group.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m nonabelian_presentation_residual
```

All 13 checks pass. Archive SHA-256:
`076c9b23b6e00a48d7f512f3ffd234f3d80b97c5b540132042077cf41068fae0`.
Report digest:
`ed8188c7085693e5d61f6a95dec5626e5908ce63601b7a8b66397ba9eb8b8809`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**

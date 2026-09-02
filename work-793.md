# Work 793 — Clean-room reconstruction and adversarial gate

Status: complete. Date: 2026-09-02.

[apoly/reflective_grammar_cleanroom.py](apoly/reflective_grammar_cleanroom.py)
opens the coordinate dictionary only after Work 792 has frozen its opaque
queue. It imports no campaign implementation. Evidence is frozen in
[evidence/reflective-grammar-cleanroom-v1.json](evidence/reflective-grammar-cleanroom-v1.json).

## Three independently reconstructed relations

All eleven review requests survive, but collapse to three mathematical
families rather than eleven unrelated discoveries.

First, eight integer relations are consequences of the five-coordinate
expansion for the monomial curve `y^d=x^m`, `g=gcd(d,m)`. The most useful
one is

\[
\boxed{\operatorname{ord}\operatorname{Disc}_y
  =(d-g)+2\delta.}
\]

Here `d-g` is both total normalized ramification and permutation cycle
defect. The checker derives every queued relation symbolically in the basis
`(dm,d,m,g,1)` and tests 256 fresh curves. This is conditional on the
standard monomial normalization and discriminant formulas, not a theorem for
arbitrary plane curves.

Second, the two noncommutative candidates are index reversals of the same
general identity. In every unital associative ring,

\[
A^nQ-QB^n
=\sum_{j=0}^{n-1}A^{n-1-j}(AQ-QB)B^j.
\]

It is reconstructed in the free noncommutative polynomial algebra through
degree eight; the induction step is

\[
D_{n+1}=A D_n+(AQ-QB)B^n.
\]

This elevates Work 791's finite matrix pattern to a ring-level residual
transport law. It also shows why the two chart routes should be joined by a
coherence cell rather than counted as independent evidence.

Third, 462 independently generated cochains on six connected cell fixtures
verify the object-per-dimension criterion

\[
\boxed{\alpha=df
\iff d\alpha=0\ \text{and every }H_1\text{ period vanishes}.}
\]

The proof mechanism is constructive: integrate on a spanning tree; face and
homology-cycle periods are exactly the remaining consistency equations. This
separates local integrability from global topology and identifies the full
obstruction packet for systems `df=α`.

## Adversarial review

All sixteen preregistered controls are caught. Concrete witnesses include a
flat but non-isometric shear, an `H1`-zero commutator with nontrivial `GL₂`
holonomy, equal discriminant orders with different branch counts, two
different `S4` cycle types with the same cycle defect, a nonzero omitted
second-jet term, and a one-sided phantom repair.

The result is deliberately modest about automation: Work 792 made the
relations visible; this Work supplied their meanings, proofs, domains, and
boundaries. The finite search grammar remains neither ontology nor source of
truth.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import reflective_grammar_cleanroom as m; print(m.self_check())'
```

All 14 checks pass. Archive SHA-256:
`7a7f9d6d3409b44f8b08b5554dcace50cf5733d0144a484121d23c6b8762f77c`.
Report digest:
`00e8978a968392f03bc37ccc4af9aeb986e2f29b0a52a659b76012314f5346d4`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**

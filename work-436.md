# Work 436 — The categorical source probe

Status: complete. Date: 2026-08-30.

The diagonal-to-completed-bar arrow is now literal, but the remaining Morita
arrow cannot be replaced by another unary supertrace.  This work implements a
bounded affine connection-supertrace probe motivated by the explicit
chain-level formulas of Dyckerhoff, Polishchuk--Vaintrob, and
Chung--Kim--Kim.

For the stabilized residue-field factorization, the four representatives

```text
1, theta_x, theta_y, theta_x theta_y
```

are exact dg endomorphism cycles.  Their Clifford relations and the explicit
nullhomotopies of scalar `x` and `y` actions all check with zero residual.
The top-degree connection-supertrace formula is evaluated on all 84 raw words
of lengths zero, one, and two.

```text
unary reach                  rank 1: xy^2
cumulative through length 1 rank 3: y^2, xy, xy^2
cumulative through length 2 rank 4: y, y^2, xy, xy^2
missing modes                       1, x.
```

Thus positive Hochschild length has real explanatory strength: it reaches
three modes that no unary boundary--bulk trace sees.  The same four modes
attach to four of the completed cycles of Work 435.  However, these are raw
endomorphism words.  Their complete dg Hochschild multiplication, internal,
and Connes corrections have not been constructed, and the two lowest modes
remain absent.  Even the six decorated modes of the matrix-factorized
diagonal have unary four-derivative trace rank one.

The decisive missing datum is now sharper: an explicit compact-generator
evaluation bimodule, or equivalently the full affine `tr_nabla` chain map with
the positive-length corrections (likely exposing the minimal higher
operations that encode the cubic and quartic potential).  No rank-four raw
image is promoted as an `HH(End(K))` cycle or a categorical Chern source.

```text
report  Coh_poly/work436-e6-categorical-source-probe/v1
digest  eb8b0c6eadc00421c441be86b112d40e36ca86b8bd276489eb04626a0c1d1481
```

> **Freeze evidence, not ontology.**

# Work 702 — Clean-room review preserves every important separation

Status: complete. Date: 2026-09-01.

The campaign's algebraic, polygonal, analytic, and coefficient seams were
reconstructed without importing any campaign implementation module.  A
separate mutation panel then attacked 30 plausible overclaims or dropped
terms.  Every attack was detected.  The generic two-dimensional
Hodge/cofactor spine was also formalized in Lean as ten theorem statements
and typechecked directly.

The independent executable review is
[`apoly/distortion_associahedral_cleanroom.py`](apoly/distortion_associahedral_cleanroom.py),
with archive
[`evidence/distortion-associahedral-cleanroom-v1.json`](evidence/distortion-associahedral-cleanroom-v1.json).
The focused formalization is
[`env-lean/EnvLean/DistortionHodgeCofactor.lean`](env-lean/EnvLean/DistortionHodgeCofactor.lean).

## Clean-room reconstruction

Ten generic polynomial identities were rebuilt from definitions:

1. the full endpoint-metric distortion cocycle;
2. bi-transport of the fold section mismatch;
3. cellular degree assembly;
4. cofactor composition;
5. Hodge/cofactor naturality;
6. the generator distortion cocycle;
7. the syzygy distortion cocycle;
8. Hodge conjugacy of the two distortion forms;
9. the two-generator Koszul square; and
10. the near-Johnson unit resultant.

The polygon builder independently recovers

```text
n                 4   5   6   7
triangulations     2   5  14  42
flips              1   5  21  84
diagonals          2   5   9  14
```

For (K_5), its nine reconstructed facets have sizes
(4^3,5^6); their boundary matrix has rank eight and a unique primitive,
fully supported shell relation.  Independent monomial enumeration recovers
all 30 facet-residue products.  Independent symbolic EML calculation again
gives associator (e), left-port period killing, and right-port modulus
change (4\pi^2).

## Adversarial panel

The 30 attacks cover six classes.

### Transport errors

- scalarizing the distortion cocycle;
- calling zero distortion invertible;
- dropping either fold-mismatch transport term;
- identifying full and effective fold defects;
- dropping (d^{\mathsf T}\Delta_0d) from cellular energy; and
- calling Morse incidence itself a metric.

### Rooting and realization errors

- replacing the rooted-window threshold (4) by (3) or (5);
- thresholding the wrong ordered factor;
- assigning full (D_6) symmetry to the window;
- restricting canonical residues to affine facets;
- inferring affine structure from canonical factorization;
- inferring isometry from affine exactness; and
- defining metric distortion before the affine gate.

### Analytic and branch errors

- declaring raw EML associative;
- turning telescoping into semantic equality; and
- erasing left/right branch occurrence roles.

### Coefficient and orientation errors

- making graph cycles generate the Koszul cell;
- transporting a Hodge syzygy by the same shear action rather than the
  cofactor;
- calling Gram data orientation-complete;
- identifying coefficient-fibre and polytope metrics;
- using squared length as an additive oriented cochain;
- making every conformal map orientation preserving; and
- assigning a nonzero real point to the complex isotropic conformal
  component.

### Higher-cell and positive-geometry errors

- filling the source shell from a flat semantic image; and
- claiming differential-form orientation signs from coefficient residues.

### Scope errors

- globalizing the symmetric near-Johnson obstruction;
- certifying a numerical global optimum;
- promoting the affine window to all (n); and
- inferring regular faces from skeleton combinatorics or rigidity.

Every mutation has a literal witness in the archive; no pass is inferred
from a count alone.

## Formal algebraic spine

The Lean file proves over an arbitrary commutative ring:

\[
J^2=-I,
\qquad J^{\mathsf T}J=I,
\qquad JA=\operatorname{cof}(A)J,
\]

\[
\operatorname{cof}(BA)
=\operatorname{cof}(B)\operatorname{cof}(A),
\]

the distortion cocycle, Hodge-conjugate distortion, the composite mixed
square, the cofactor-side cocycle, (J(u,v)=(-v,u)), and the Koszul
zero-square.  Cofactor results require no matrix inverse.

The focused file typechecks with Lean 4.33.0 and Mathlib.  The formal scope is
deliberately small: it does not formalize polygon enumeration, positive
geometry, analytic EML, or the bounded affine-window theorem.

## Review verdict

No central theorem was weakened, but none of the campaign's important gates
collapsed under review.  In particular:

\[
\boxed{
\text{boundary factorization},
\text{affine placement},
\text{metric distortion},
\text{orientation transport},
\text{semantic coherence},
\text{proof filling}
}
\]

remain complementary layers.  Their interactions are now stronger, while
their non-identities are better defended.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" sage -c \
  'import distortion_associahedral_cleanroom as m; m.self_check()'
```

The Lean file is checked directly in the pinned Lean/Mathlib environment.

Frozen report digest:

```text
81b819eb795965985a7b511a23109d038c763ba10ee020913702c9b84acca186
```

# Work 976 — reflection finds a residual-Gram theorem and an operadic collar

Status: complete. Date: 2026-09-03.

The clean-room reconstruction is
[apoly/residual_segal_independent_reconstruction.py](apoly/residual_segal_independent_reconstruction.py),
with frozen evidence in
[evidence/residual-Segal-independent-reconstruction-v1.json](evidence/residual-Segal-independent-reconstruction-v1.json).

No campaign implementation is imported.  The reconstruction uses exact
rational arithmetic and fresh tree syntax, decides all 22 blind requests, and
catches all 36 withheld attacks.

## 1. Residual-Gram projector theorem

For matrices `X,Z` with `Z` of full column rank, put

\[
 P_Z=Z(Z^TZ)^{-1}Z^T.
\]

Then

\[
 \operatorname{Schur}_Z\!\left(\operatorname{Gram}[X\ Z]\right)
 =X^T(I-P_Z)X
 =\operatorname{Gram}((I-P_Z)X).
\]

This one theorem has three typed realizations:

- with `Z` the observer-indicator columns, it is within-fibre covariance;
- with `[X Z]` an oriented graph-incidence matrix split into boundary and
  interior columns, it is the harmonic Dirichlet-to-Neumann metric; and
- over `Q`, with `Z` the constant column, it is the regular-action Reynolds
  projector.

The formulas are now related by an explicit substitution, not resemblance.
Their semantics still differ: which variables are retained, what is being
minimized, and which coefficient inverses exist remain typed data.

## 2. Operadic product chart with residual collar

For a fixed graft slot, tree grafting embeds the Cartesian product of the two
rotation graphs into the larger associahedron.  Inner and outer rotations
give all internal edges and commute in exact squares.  Forty-two panels check
the construction, while the syntax decomposition proves it in every arity.

The image is not a component: seam-crossing rotations destroy the marked
subtree and leave the product chart.  Those transverse edges form a residual
collar.  Thus substitution and path composition have a genuine local
interchange geometry, but global factorization must retain the seam residual.

## 3. Integral action/additive interchange

Every integer-linear operator on a coefficient abelian group commutes with a
finite permutation action on an independent index.  Hence the Witt-additive
Catalan lift commutes with `S3` and with the division-free norm sum
`sum_g g`.  Preservation of invariants needs no division; splitting them by
a Reynolds idempotent still requires `|G|` invertible.

Five requests become new scoped theorems, eight verify existing scoped
results, two become separation theorems, and seven remain constructive
requests.  Search rank promotes nothing.

> **Freeze evidence, not ontology.**

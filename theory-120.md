# Theory 120 -- Canonical residual receivers and Hodge realization--relift

Status: complete scoped theory pending independent final capstone.
Date: 2026-09-11. Works 3191--3254.

## Theorem 120.A -- edge-faithful coefficient Tate relift

For `A=F2[e]/(e^2)` with `C2` transposing `A tensor A`, the invariant space
has dimension three, the norm image has dimension one, and

\[
\widehat H^0(C_2;A\otimes A)
\]

has basis `[1|1],[e|e]`. The pure-square map from the Frobenius twist of `A`
is a natural additive isomorphism. Multiplication descends and its composite
is Frobenius; it kills precisely the surviving nilpotent class `[e|e]`.
This is a degree-zero coefficient theorem, not a spectral or cyclotomic
construction: four higher coherences remain open.

## Theorems 120.B--C -- canonical derived incidence

For an ideal arrangement, the mapping cone of the strict augmentation into
the complete alternating quotient-incidence complex is a functorial residual
in a dg or stable enhancement. If `A=Q plus V`, `V^2=0`, `dim V=2`, and
`L_1,...,L_n` are pairwise distinct lines, its only homology is

\[
R(L_\bullet)=\operatorname{coker}
\left(V\longrightarrow\bigoplus_i V/L_i\right)
\]

in relative degree one, of dimension `n-2`. A repeated line activates a
higher face and makes the hostile three-line complex acyclic, despite the
singleton truncation having cokernel dimension one. Shears prove that a
chain complement is not natural. The cofiber, rather than a chosen
representative, is the canonical correction; finite-flat curved tensoring
preserves it.

## Theorems 120.D--F -- factorization to guarded Hodge realization

For a squarefree binary form `F=product_r (u-a_r v)`, the rank-one graded
factorization `(ell_r,F/ell_r)` has boundary--bulk class given, up to one
common convention scalar, by the determinant of its derivative-response
matrix. Normalized evaluation at the roots gives the columns

\[
d e_r-\mathbf 1.
\]

They span the rank `d-1` augmentation lattice with the sole relation that
their sum is zero. Signed Thom--Sebastiani tensoring gives rank
`(d-1)^(m+1)`; for `m=2,d=7` this is 216. Independent residue and Fourier
calculations give identity-sector Hodge vector

```text
6, 1161, 4332, 1161, 6
```

and periodic-cyclic/topological-K ranks `(6672,0)`.

The noncommutative Hodge receiver is not an untyped intersection. It is the
image in `HH_0` of the inverse image in `HN_0` of the topological Chern image
in `HP_0`. For the source's very-general split squarefree family, finite
monodromy excludes the nonidentity varying sectors, and the source-backed
theorem gives NC Hodge rank 222. Orlov's three chambers transfer the residual
through exceptional summands; in the `m=2,d=7` general-type panel this gives
`Perf(X)` Hodge rank 221, primitive middle rank 216, and full middle rank
217. These conclusions are rational and family-guarded, not unrestricted or
integral Hodge.

## Theorems 120.G--J -- cycle relift and the incidence bridge

For a rational Hodge class, the nerve of its cycle-lift translation groupoid
is nonempty exactly when the cycle-map cokernel obstruction vanishes. When
nonempty, its connected components form a torsor under the homologically
trivial kernel. Abel--Jacobi refines only this kernel side. Direct sums add
both residuals and exceptional isomorphism blocks add none.

The campaign's direct cross-lineage theorem is the natural exact sequence

\[
0\longrightarrow
\mathbb Q(a-\bar a\mathbf1)
\longrightarrow A_F
\longrightarrow
\mathbb Q^d/\operatorname{span}(\mathbf1,a)
\longrightarrow0,                                      \tag{120.1}
\]

where `A_F` is the binary augmentation lattice and the final quotient is the
square-zero incidence residual for `L_i=span(1,a_i)`. It is equivariant for
root relabeling and affine coordinate changes. Tensoring three copies at
`d=7` gives a canonical filtration of the rank-216 lattice with associated
graded dimensions

```text
1, 15, 75, 125.
```

Neither a canonical splitting nor Gauss--Manin horizontality is asserted.
The categorical cycle pass must retain K-theory, Orlov orientation, graded
Chern character, GRR/Todd correction, Chow codimension, and the classical
cycle map as distinct arrows.

## Theorems 120.K--M -- reflection, assurance, and recursive closure

Answer-blind search over all 1,979 parent productions and the complete parent
atlas emits 785 candidates. A sixty-four-row shortlist is frozen before
native adjudication. Twenty-four rows are adjudicated and six guarded schemas
are promoted. Search correctly isolates the missing derived spectral packet
and the need to replace a complement by a cofiber; it does not prove either.

A clean-room implementation independently reconstructs every central finite
rank. A warning-free Lean core checks the algebraic spine. Seventeen hostile
controls block wrong-characteristic, repeated-line, repeated-root,
rational/integral, monodromy/cycle, and heuristic-authority overclaims.

The append-only grammar contains 2,046 productions. The pre-capstone atlas
contains 2,967 nodes, 4,128 edges, 3,525 higher cells, 123,251 proof routes,
and 1,721 residual signatures, including all 785 reflection candidates at
their exact authority.

## Verdict

Theory 120 turns two former failures into canonical receiver changes: mixed
coefficient terms are quotiented by Tate norms, and noncoordinate gluing
failure is retained by a derived cofiber. It then places explicit
factorization classes, Hodge receivers, and cycle-lift obstruction/ambiguity
in one typed passage. Its new theorem (120.1) is a concrete bridge from the
poly/factorization augmentation lattice to the incidence residual used by
ETP, fold, object-per-relative-dimension, and Work2 topology.

This is substantial progress toward a global theory of typed computational
complexes. It is not a proof of the unrestricted Hodge conjecture.

> **Freeze evidence, not ontology.**

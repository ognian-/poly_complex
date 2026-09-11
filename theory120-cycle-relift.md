# Theory 120 -- cycle relift and the augmentation--incidence bridge

Status: native linear theorem with guarded geometric adapters.
Date: 2026-09-11.

## Definition 120.26 -- classical cycle packet

For a smooth projective `X`, retain the full sequence

```text
CycleGroup Z^p(X)_Q
 -> ChowGroup CH^p(X)_Q = Z^p/Rat^p
 -> Hdg^p(X,Q)
 -> HodgeResidual^p(X) = coker(cl_Q).
```

The homologically trivial group is `ker(cl_Q)`. These two residual
directions answer different questions: the cokernel obstructs existence of
a cycle lift, while the kernel measures invisible alternatives.

## Theorem 120.G -- cycle-lift nerve

Fix `alpha in Hdg^p(X,Q)`. Form the translation groupoid whose objects are
cycles `z` with `cl(z)=alpha` and whose arrows are rational equivalences.
Then:

1. the lift nerve is nonempty exactly when `alpha` lies in the cycle-map
   image;
2. its connected components are the fiber of `CH^p_Q -> Hdg^p_Q` over
   `alpha`; and
3. when nonempty, that fiber is a torsor under `ker(cl_Q)`.

Thus `HodgeResidual` detects empty fibers and the homologically trivial
kernel controls their multiplicity. In the elementary translation model
the rational-equivalence action is free; richer presentations may retain
higher syzygies in higher cells.

## Proposition 120.27 -- Abel--Jacobi boundary

Abel--Jacobi and Deligne receivers refine the kernel side. A finite proxy
with a two-dimensional homologically trivial kernel, rank-one Abel--Jacobi
map, and one-dimensional Abel--Jacobi kernel leaves the cycle-map cokernel
unchanged. Therefore Abel--Jacobi cannot be used as a filler for a missing
Hodge class.

## Proposition 120.28 -- rational/integral control

The multiplication by two map `Z --2--> Z` has cokernel `Z/2`, but becomes an isomorphism over
`Q`. Hence rational surjectivity is strictly weaker than integral
surjectivity. This blocks promotion of the rational split-family theorem to
the integral Hodge conjecture.

## Proposition 120.29 -- direct-sum residual additivity

For finite presentations `f` and `g`, block row reduction gives

\[
\ker(f\oplus g)=\ker f\oplus\ker g,
\qquad
\operatorname{coker}(f\oplus g)=
\operatorname{coker}f\oplus\operatorname{coker}g.
\]

This elementary fact is the residual shadow of additive invariants on a
semiorthogonal decomposition.

## Proposition 120.30 -- exceptional/Orlov residual transfer

An exceptional component has the one-dimensional realization map
`Q --identity--> Q`, hence zero kernel and cokernel. Adding or removing such
a block preserves the Hodge residual. With the source-backed additivity
theorem, all three chambers of Orlov's theorem therefore identify the vanishing question
for the matrix-factorization and projective residuals, despite reversing
which category contains the other in the Fano and general-type chambers.

## Proposition 120.31 -- family and cycle-locus boundary

The two distinct filters in this section are the cycle locus and finite monodromy.
For a positive definite integral lattice, every integral isometry has
columns in a bounded ellipsoid, so the integral orthogonal group is finite.
The `I_2` laboratory enumerates its eight signed permutation matrices.

This only bounds possible Hodge variation. A two-dimensional finite-
monodromy space containing a one-dimensional algebraic subspace leaves a
one-dimensional excess and manufactures no cycle. Likewise a finite
incidence control has cycle locus `{0,2}` strictly inside Hodge locus
`{0,1,2}`. It is a logical separator, not a geometric Hodge
counterexample. The very-general Hodge-to-finite-monodromy implication in
the split family remains source-backed.

## Theorem 120.H -- augmentation--incidence exact sequence

Let `a=(a_1,...,a_d)` be distinct rational affine roots and

\[
A_F=\{c\in\mathbb Q^d:\sum_i c_i=0\}.
\]

Let `L_i=span(1,a_i)` in `V=Q^2`. Choosing the quotient functional
`(-a_i,1)` identifies the square-zero line-arrangement residual with

\[
R_a=\mathbb Q^d/\operatorname{span}(\mathbf1,a).
\]

The quotient map restricts to a natural short exact sequence

\[
0\longrightarrow
\mathbb Q\bigl(a-\overline a\mathbf1\bigr)
\longrightarrow A_F\longrightarrow R_a\longrightarrow0.       \tag{120.1}
\]

Indeed, subtracting the mean puts every vector representative in `A_F`, so
the last map is surjective; its kernel is
`A_F intersect span(1,a)`, the centered-root line. Exact calculations for
`d=3,4,7` give dimensions `(1,d-1,d-2)`.

Sequence (120.1) is equivariant for root relabeling and affine changes
`a -> u a+v`, `u != 0`. It is not asserted to be fully `PGL_2`-natural
without keeping the line-bundle fiber trivializations. This is the first
direct theorem connecting the explicit boundary--bulk lattice to the
canonical noncoordinate incidence receiver. Its one-dimensional kernel is
the centered root direction, and its target has dimension `d-2`.

## Theorem 120.I -- Hodge/incidence tensor filtration

Apply (120.1) independently to the three binary factors at `m=2,d=7`.
The rank-216 lattice

\[
A_{F_0}\otimes A_{F_1}\otimes A_{F_2}
\]

has the canonical tensor filtration induced by the three centered-root
kernel lines. Its associated-graded dimensions, indexed by the number of
rank-five incidence-residual factors, are

```text
1, 15, 75, 125,
```

whose sum is 216; a compact dimension signature is `1,15,75,125`. The
filtration is canonical over the affine root chart; a direct-sum splitting
is not. Nor has this campaign shown that the
filtration is flat for Gauss--Manin monodromy. It is a new finite fiber
geometry, not a decomposition of the Hodge variation.

## Theorem 120.J -- guarded cycle-pass and cross-lineage theorem

The categorical-to-classical cycle-pass is a typed composite:

```text
K_0(MFgr(f))_Q
 -> Orlov semiorthogonal summand
 -> K_0(Perf(X))_Q
 -> Chern character with GRR/Todd correction
 -> direct sum of CH^p(X)_Q
 -> classical cycle classes.
```

It requires smooth projectivity, rational coefficients, codimension
grading, the Todd adapter, and the correct Orlov chamber. It is not a direct
boundary-bulk-to-subvariety map.

Together, Theorems 120.G--I expose three compatible residual geometries:
mapping cofibers retain incidence failure, lift nerves retain cycle
existence and ambiguity, and tensor filtrations retain how factorization
classes project onto incidence residuals. They strengthen the unified
complex without claiming an unrestricted cycle lift.

> **Freeze evidence, not ontology.**

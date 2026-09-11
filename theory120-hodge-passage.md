# Theory 120 -- factorization to Hodge realization passage

Status: native finite arithmetic plus source-backed categorical theorem.
Date: 2026-09-11.

## Proposition 120.17 -- source-native noncommutative Hodge packet

For a small complex dg category `C`, the source definition is

\[
\operatorname{Hdg}(C,\mathbb Q)=
\pi\!\left(j^{-1}\!\left(
\operatorname{ch}^{top}(K^{top}_0(C)_\mathbb Q)\right)\right)
\subset HH_0(C),
\]

where `HN_0(C) --j--> HP_0(C)` and `HN_0(C) --pi--> HH_0(C)`. The inverse
image is essential because `j` need not be injective. The rational
noncommutative Hodge conjecture is the source-backed equality

\[
\operatorname{im}(K_0(C)_\mathbb Q\xrightarrow{ch_{HH}}HH_0(C))
=\operatorname{Hdg}(C,\mathbb Q).
\]

For smooth proper `C` with Hodge-to-de-Rham degeneration there is a
split-display reformulation, but its chosen splitting is not part of the
invariant.

## Proposition 120.18 -- binary rank-one objects

For distinct affine roots `a_r`, set

\[
F(u,v)=\prod_r(u-a_rv),\quad \ell_r=u-a_rv,\quad h_r=F/\ell_r,
\quad
D_r=\begin{pmatrix}0&h_r\\\ell_r&0\end{pmatrix}.
\]

Exact polynomial multiplication verifies `D_r^2=F I` for `d=3,4,7`.
The grading `S(-1) -> S -> S(d-1)` is source-native and makes each a graded
rank-one matrix factorization.

## Proposition 120.19 -- determinant fold

The boundary--bulk class is, up to one common nonzero convention scalar,

\[
q_r\,du\wedge dv,
\qquad
q_r=\det\begin{pmatrix}
\partial_u\ell_r&\partial_u h_r\\
\partial_v\ell_r&\partial_v h_r
\end{pmatrix}.
\]

This is a literal determinant fold of the derivative-response matrix. Exact
calculation at every selected rational root gives the evaluation formula

\[
q_r(a_j,1)=
\begin{cases}(d-1)F'(a_j),&j=r,\\-F'(a_j),&j\ne r.\end{cases}
\]

Thus differentiation, factorization, object-per-dimension top forms, and a
finite evaluation representation meet in one computed cell.

## Theorem 120.D -- binary augmentation lattice

After normalizing the `j`-th evaluation by `F'(a_j)`, the `r`-th class is

\[
d e_r-\mathbf 1.
\]

Evaluation is injective in degree at most `d-2`, and the Jacobian ideal
begins in degree `d-1`. Direct rational row reduction for `d=3,4,7` finds
rank `d-1`; the only relation is

\[
\sum_rq_r=0.
\]

The source identifies the root-labelled integral form with the augmentation
lattice. The native computation proves the rational relation statement; it
does not silently infer integral saturation from normalized coordinates.

## Proposition 120.20 -- Thom--Sebastiani lattice

For `f=sum_{s=0}^m F_s` on disjoint binary variable pairs, the Koszul-signed
tensor of the `L_{s,i_s}` has curvature `f`, and multiplicativity gives

\[
\operatorname{ch}(E_I)=\prod_s q_{s,i_s}
\,du_0\wedge dv_0\wedge\cdots\wedge du_m\wedge dv_m.
\]

The tensor lattice therefore has rank `(d-1)^(m+1)`. At `m=2,d=7`, this is
`6^3=216`. The signs and curvature are independently covered by the finite
triple-factorization theorem of Theory 119.

## Proposition 120.21 -- identity-sector ranks

The residue count of six-tuples in `{1,...,6}` with sum zero modulo seven is
`6666`, agreeing with

\[
\frac{6^6+6}{7}=6666.
\]

The coefficient calculation

\[
[t^{(p+1)7-6}](1+t+\cdots+t^5)^6
\]

for `p=0,...,4` is

```text
6,1161,4332,1161,6
```

and sums to 6666.

## Proposition 120.22 -- point-sector Fourier panel

The differences of consecutive grading shifts cancel the identity sector.
Their point-sector matrix is a nonzero row scaling of the Fourier/Vandermonde
matrix `(zeta^(sj))`, `1<=s<=6`, `0<=j<=5`. Taking `zeta=16 modulo 29`,
which has order seven, exact finite-field elimination gives full rank six;
every determinant row scale is nonzero. This independently verifies the
point-sector rank, not its categorical Chern formula.

## Proposition 120.23 -- topological K-rank

The identity and point sectors give `dim HP_0=6666+6=6672` and `HP_1=0`.
Using the source-backed smooth/proper degeneration and Blanc comparison,
plus semiorthogonal additivity, yields rational ranks

```text
rank Ktop_0 = 6672,  rank Ktop_1 = 0.
```

The finite residue count alone does not prove the topological comparison.

## Proposition 120.24 -- very-general monodromy sieve

For `d>=7`, the source proves that the augmentation sector is the maximal
rational binary subspace with finite braid monodromy; nonzero cyclotomic
sectors carry infinite reduced Burau monodromy. Independent binary parameter
spaces make this exclusion tensorwise. Algebraicity of Hodge loci and the
polarized variation imply that a rational Hodge class at a very-general
point lies in a finite-monodromy sub-local-system. Therefore the identity
Hodge sector equals the explicit tensor lattice under all four guards:
`m>=2`, `d>=7`, very-general parameter, and rational coefficients.

This is source-backed; the rational-root panel is not itself a very-general
point.

## Theorem 120.E -- reconstructed split-MF theorem

At `m=2,d=7`, the explicit identity lattice has rank 216 and the constant
point lattice rank six. The Lin--Zhang theorem identifies their direct sum
with the rational noncommutative Hodge classes, hence rank 222, and with the
Hochschild Chern image. The reconstruction retains every source guard and
does not rebrand the finite calculations as a proof of the global
monodromy statement.

## Proposition 120.25 -- three Orlov chambers

Writing `N=2m+2`, the source-backed dg-enhanced decompositions are:

```text
Fano d<N:          Perf(X)=<N-d exceptional objects, MFgr(f)>
Calabi--Yau d=N:   Perf(X) equivalent to MFgr(f)
general type d>N: MFgr(f)=<d-N exceptional objects, Perf(X)>.
```

Additive invariants and the noncommutative Hodge conjecture pass through the
exceptional lines, each of which has zero realization residual. In the
`m=2,d=7` panel the one exceptional line is subtracted, giving total
`Perf(X)` Hodge rank 221, primitive middle rank 216, and full middle rank
217.

## Theorem 120.F -- typed Hodge realization passage

For the very-general split squarefree family of the source, the following
passage is now represented without collapsing its arrows:

```text
rank-one graded MF objects
 -> signed Thom--Sebastiani products
 -> determinant boundary--bulk classes
 -> HH/HN/HP/Ktop noncommutative Hodge packet
 -> monodromy exclusion of nonalgebraic varying sectors
 -> Orlov semiorthogonal transfer
 -> Perf(X) and the rational classical cycle-class statement.
```

The first three finite arithmetic layers are native; categorical Chern
compatibility, degeneration, the very-general monodromy argument, Orlov, and
the final classical comparison are source-backed. This realization passage
is not unrestricted Hodge, not integral Hodge, and not a proof for an
arbitrary hypersurface.

The repeated-root control loses squarefreeness, makes normalized evaluation
undefined at the repeated point, and drops boundary--bulk rank. It blocks
the most tempting illegal generalization at the first finite layer.

> **Freeze evidence, not ontology.**

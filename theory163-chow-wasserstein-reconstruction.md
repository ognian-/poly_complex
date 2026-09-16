# Chow--Wasserstein reconstruction and finite client

Status: Theory 163 geometric-client notebook. Source authority and project-native
constructions are separated throughout.

## 1. Source pin and authority

The external source is Jiaping Yang,
[*Wasserstein Metric Normalization of Projective Cycle Spaces*](https://arxiv.org/abs/2609.15965v2),
arXiv:2609.15965v2, updated 2026-09-15. The downloaded v2 source archive has
SHA-256

```text
f53545931145d5cc1d8b8d414d58cbd14b64608a373e7cb4a4fa4081dd29d11b
```

and the v2 PDF has SHA-256

```text
fd8cb1f93f9a17daa76fd4e2fb23d02986cee77762f20d93c396ab5e9945f2d4
```

The source-level claims below are **reconstructed-source** evidence. The finite
histogram, mixture, routing, and branch-address results are proved natively in
this repository. We did not independently reprove every global analytic input or
the cited classification of the elliptic-quartic Hilbert boundary.

## 2. The substantive v1-to-v2 change

Version 1 has source hash
`921e5021bb4bc76937777de454bc358b773a6544be17f5b6a15df69688601507`
and promises, for degree two, every exponent strictly below (1/2). Its endpoint
and sharpness statement starts only in degree three. Version 2 has 3,059 rather
than 2,988 TeX lines and proves the endpoint (1/2), with sharpness starting in
degree two.

The repair is mathematically specific. For a quadratic Weierstrass factor,

\[
 z^2+bz+d=(z-c)^2-w,
 \qquad c=-b/2,\quad w=b^2/4-d.
\]

If

\[
 G(a)=\int g(z)\log|z-a|\,dA(z),
\]

smooth compact support of (g) makes (G) uniformly (C^2). Although an
individual root (s), (s^2=w), is only square-root regular at (w=0), the
unlabelled symmetric expression

\[
 H(c,w)=G(c+s)+G(c-s)
\]

is locally Lipschitz. After choosing the sign of (t^2=w') so that
(operatorname{Re}(s\bar t)\ge0), the source derives

\[
 |H(c,w)-H(c',w')|
 \le 2M_1|c-c'|+\sqrt2M_2|w-w'|.
\]

The key algebra is
((s+t)(s-t)=w-w') together with
(|s+t|\ge (|s|+|t|)/\sqrt2). This local mechanism checks out. It does **not**
say that roots can be continuously labelled or that the critical negative
moment is finite; the source explicitly notes that the latter diverges at a
double hyperplane.

## 3. Reconstructed source packet

For an effective (m)-cycle of fixed degree (D),

\[
 C=\sum_j a_jC_j,
 \qquad
 \mu_C=\frac1{DV_m}\sum_j a_j,d\operatorname{Vol}_{C_j^{\rm reg}},
 \qquad V_m=\frac1{m!}.
\]

The source proves continuity and fixed-degree injectivity of the cycle-measure
map. Fixed degree is essential: it converts normalized densities back into the
integer multiplicities.

On an admissible smooth locus (B), the logarithmic Chow current satisfies

\[
 \chi^*\mathcal T=\sum_i a_i(p_i)_*e_i^*\omega^{m+1},
 \qquad
 \Omega_B=\frac1{D(m+1)}\chi^*\mathcal T,
\]

and its Riemannian speed agrees with the ambient (W_2) speed of the associated
measure curve. The coefficient follows exactly from

\[
 \frac1{D V_m(m+1)!}=\frac1{D(m+1)}.
\]

For a projective resolution (R\xrightarrow{\rho}X^\nu), the completion map is
constant on each connected (ho)-fibre. By contrast, two distinct points of
(X^\nu) over one Chow point remain at positive completed distance, even though
their limiting measures agree. Thus

\[
 \boxed{\text{resolution fibre collapses; normalization branch survives}.}
\]

That contrast is the source-licensed geometric rule used by the client router.

## 4. Native fixed-degree histogram theorem

For a zero-cycle

\[
 C=\sum_xa_x[x],\qquad D=\sum_xa_x,
\]

we construct the rational histogram

\[
 h_C(x)=\frac{a_x}{D}.
\]

If (D) is retained, then (a_x=Dh_C(x)), proving exact reconstruction.
Without (D), common scaling is invisible:

\[
 h_{kC}=h_C,
 \qquad \deg(kC)=kD.
\]

The same hostile pair has zero distance for every Wasserstein metric on the
normalized measures and agrees under every measure moment. Its Chow factor
exponents and degree nevertheless differ. This is an exact reason to keep a
degree/multiplicity grade beside the metric object.

## 5. Native graded-mixture theorem

For zero-cycles (C,E) of degrees (D,F), respectively,

\[
 h_{C+E}
 =\frac{D}{D+F}h_C+\frac{F}{D+F}h_E.
\]

Hence the correct additive object is not the probability measure alone but the
graded pair

\[
 (D,h_C).
\]

The implementation checks the law over exact rational arithmetic and inverts
it on every integral fixed-degree histogram.

## 6. Factorization and normalization are complementary

At the Chow boundary the source uses

\[
 R_{\sum_i a_iC_i}=\prod_iR_{C_i}^{a_i}.
\]

Taking the **real logarithm of the Hermitian norm** makes the exponent sum
additive. Scaling (C\mapsto kC) scales this unnormalized log potential by
(k), whereas dividing by (D) in the metric/current normalization erases the
common scale. Therefore the factorized and normalized receivers see different,
complementary information.

This is not a free complex-log identity. At incidence zeros the pointwise log
is singular, and an EML realization needs an explicit positive-real norm,
domain/integration adapter, and a receipt for any complex branch used elsewhere.

## 7. Elliptic-quartic branch fixture

For an irreducible plane quartic whose singularities are exactly
(delta\ge2) ordinary nodes, the paper identifies branches by reduced
length-two node schemes

\[
 p_i+p_j,\qquad i<j,
\]

and obtains

\[
 \#\nu^{-1}([C])=\binom\delta2.
\]

The realizable fixtures used here are:

- (delta=2): one branch;
- (delta=3): branches (p_1+p_2,p_1+p_3,p_2+p_3).

Every branch has the same Chow cycle and normalized measure. Pairwise comparison
therefore yields a deliberate measure collision and a mandatory
`normalization-split` signal. The guards are: irreducible plane quartic,
ordinary nodes, no other singularities, and the principal elliptic-quartic
Hilbert component. We do not extrapolate the formula to arbitrary singular
cycles.

## 8. Moment chart and adaptive router

The source constructs local coordinates on a positive-dimensional stratum from
moments

\[
 \Theta(s)=\left(\int\phi_1d\mu_s,\ldots,
                    \int\phi_dd\mu_s\right),
 \qquad d=\dim_{\mathbb R}S,
\]

after choosing a full-rank family of observables. Our client exports:

- semantic and measure keys;
- degree;
- the moment vector and real stratum dimension;
- normalization-branch and resolution addresses;
- metric and authority;
- full-rank, fixed-degree, admissibility, and descent guards.

Its comparison router has five outcomes:

1. `resolution-collapse` only with a source descent witness;
2. `normalization-split` even if all measure moments agree;
3. `degree-refine` for equal normalized measures at different degree;
4. `moment-refine` when a finite moment family collides;
5. `observer-separated`, which is visibility evidence rather than proof.

An inconsistent packet that assigns different degree, measure, or endpoint
moments to the same semantic Chow key is rejected before those five mathematical
outcomes are considered.

This is suitable as a client of the adaptive engine because it tells the engine
which axis was lost instead of converting every collision into one undifferentiated
spectral score.

## 9. Cross-lineage ports and stops

| Lineage | Licensed port | Explicit stop |
|---|---|---|
| factorization | Chow-form powers retain component multiplicity | no integer-prime factorization theorem |
| EML/log | real log norm turns products into sums | not a raw branch-free EML log at zeros |
| incidence | the source curvature identity is exact | no general incidence/Möbius theorem |
| Kähler | (Omega_B) is Kähler on the admissible locus | no global smooth metric across every boundary |
| Hodge | positive-current and Kähler client data | no classic-Hodge conclusion |
| Work2 | addressed branches are a hostile endpoint-collision control | no Work2 chain equivalence |
| discrete Lie | addressed permutations push histograms equivariantly | a geometric port requires separate realization by an ambient unitary isometry; no lattice rigidity |

The paper does not prove a Möbius theorem, a spectral theorem for the typed
complex, the classic Hodge conjecture, a Work2 comparison theorem, or a
discrete-subgroup rigidity theorem. Its role is narrower and stronger: it gives
an exact geometric model in which normalization, multiplicity, incidence
curvature, moments, and path completion interact without making collapse and
branch separation synonymous.

> **Freeze evidence, not ontology.**

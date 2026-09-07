# Ramification as an object-per-relative-dimension flag

Status: exact finite filtered theorem. Date: 2026-09-07.

## 1. Two ranks on one coefficient object

In the finite cyclotomic ring `R`, let `I_k=(pi^k)` for `0<=k<=6` and let
`J_r=3^r Z/27`.  The relation

\[
 \pi^2=-3\zeta                                           \tag{1853.1}
\]

shows that one base `3`-adic rank corresponds to two intrinsic ramification
ranks, up to a unit.  Every nonzero associated quotient

\[
 \operatorname{gr}^k_\pi R=I_k/I_{k+1},\qquad 0\le k<6, \tag{1853.2}
\]

has three elements.  The multiplication flag is exact:

\[
 I_iI_j=I_{\min(6,i+j)},
 \qquad 3I_k=I_{k+2}\quad(k\le4).                       \tag{1853.3}
\]

These are relative filtration degrees, not new absolute CW dimensions.

## 2. Trace skips alternating grades

Exact enumeration gives

\[
 \operatorname{Tr}(I_k)=3^{\lceil k/2\rceil}\mathbb Z/27. \tag{1853.4}
\]

Index the target trace flag by the same `k`.  Its successive quotient sizes
are

\[
 3,1,3,1,3,1.                                           \tag{1853.5}
\]

The induced associated-graded trace is an isomorphism on even source grades
`0,2,4` and is zero on odd grades `1,3,5`.  Thus finite-free trace is itself
a rank-skipping fold:

\[
 \operatorname{gr}^{2r}_\pi R\overset{\sim}{\longrightarrow}
 \operatorname{gr}^{r}_3(\mathbb Z/27),
 \qquad
 \operatorname{gr}^{2r+1}_\pi R\longrightarrow0.        \tag{1853.6}
\]

Quadratic norm has a different rank law,
`v_3(Nm x)=min(3,v_pi(x))`; it does not implement the alternating linear
fold.  Object-per-dimension therefore separates operation rank from
coefficient rank even on the same elements.

## 3. Nygaard-shaped port

The source paper's Nygaard filtration is a filtered prismatic structure with
Frobenius and completion data.  Equations (1853.1)--(1853.6) supply a finite
**shape adapter**: multiplication by the prime, Frobenius-like rank changes,
and a trace that skips grades can coexist in one typed complex.

They do not identify the `pi`-adic ideal flag with Nygaard filtration.  A
valid comparison would still need a prismatic realization, filtered maps,
and compatibility with the paper's twisted Frobenius.

## 4. Consequence for the unified complex

An object need not be assigned one global dimension.  Here the same
coefficient has:

- intrinsic ramification depth `k`;
- base valuation depth `ceil(k/2)` under trace;
- norm depth `min(3,k)`;
- tower depth in a `tau` inverse system; and
- proof rank recording the supplied comparison.

Relative dimension is therefore operational: changing the observer changes
the lawful rank map, and the discarded grades remain residual cells.

> **Freeze evidence, not ontology.**

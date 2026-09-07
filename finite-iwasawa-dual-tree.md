# A finite Iwasawa inverse tree and its Frobenius dual

Status: exact finite module theorem. Date: 2026-09-07.

## 1. The tower

Let `A=Z/27Z`, `p=3`, and let `V_M=A^M` denote coefficient vectors for
bounded power series.  Define

\[
 \tau:V_{3M}\to V_M,qquad (a_i)\mapsto(a_{3i}),          \tag{1851.1}
\]

and the split Frobenius insertion

\[
 \varphi:V_M\to V_{3M},\qquad
 (\varphi a)_j=\begin{cases}a_{j/3}&3\mid j,\\0&3\nmid j.
 \end{cases}                                             \tag{1851.2}
\]

Then `tau phi=id`, while the complementary coordinates form a free kernel
of rank `2M`.

At depth `d`, every tower over a fixed bottom vector is uniquely determined
by its nondivisible coefficient residuals at levels `1,...,d`.  Hence its
fibre has cardinality

\[
 |A|^{\sum_{r=0}^{d-1}2\cdot3^rM}
 =27^{M(3^d-1)}.                                        \tag{1851.3}
\]

This is a symbolic count; the enormous fibre is never materialized.

## 2. Finite duality

With the coefficient pairing

\[
 \langle a,b\rangle=\sum_i a_i b_i\pmod {27},           \tag{1851.4}
\]

the two maps are exact transposes:

\[
 \boxed{\langle\tau g,f\rangle
       =\langle g,\varphi f\rangle.}                    \tag{1851.5}
\]

Thus the finite inverse tree under `tau` has a dual direct system under
Frobenius insertion.  The same equations commute with coefficient reduction
`Z/27 -> Z/9 -> F_3`.

This supplies a rigorous shape behind the paper's simultaneous appearances
of a `tau` inverse limit and an `A_inf` continuous-dual description.  It is
only a shape adapter: finite algebraic self-duality is not the sourced
perfectoid continuous-duality theorem.

## 3. Fold interpretation

`tau` is a rank-skipping fold on exponent coordinates.  `phi` is its chosen
zero-residual section.  All other sections differ by a kernel coefficient.
Consequently a compatible tower decomposes into:

\[
 \text{bottom value}
 +\text{one nondivisible-support residual at each scale}. \tag{1851.6}
\]

This multiscale residual is precisely what a fully materialized EML or
polynomial tree would hide.  It remains parameterized and can be exposed
only at scales requested by later search.

## 4. Boundary

The construction uses bounded vectors over a finite ring.  It is not
`M_Iw`, a completed power-series module, `A_inf`, or continuous duality.
Equation (1851.5), not vocabulary, is the earned comparison.

> **Freeze evidence, not ontology.**

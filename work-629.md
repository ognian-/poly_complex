# Work 629 — (X_A) attaching symmetry

Status: complete. Date: 2026-09-01.

The raw attaching choices have acquired their correct algebraic form. The
Whitehead–Hurewicz sequence of the three-skeleton is an exact sequence of
\(R\)-modules

\[
0\longrightarrow\Gamma(M_A)\longrightarrow
\pi_3(\widetilde Y_A)\xrightarrow{h}R^d\longrightarrow0.
\tag{XA.1}
\]

Because \(R^d\) is free, its \(R\)-linear splittings form a torsor under

\[
\operatorname{Hom}_R(R^d,\Gamma(M_A))
\cong\Gamma(M_A)^d.
\tag{XA.2}
\]

This recovers Work 620's lift torsor while revealing what an orbit
calculation actually requires.

Suppose a compatible automorphism acts by \(P\) on \(M_A\), by \(V\) on
the syzygy quotient \(R^d\), and lifts to the middle extension. After a
reference splitting is chosen, its action has the affine form

\[
\boxed{
\lambda\longmapsto
\Gamma(P)\lambda V^{-1}+c.}
\tag{XA.3}
\]

The linear part is functorial. The translation \(c\) depends on the lifted
extension automorphism and the reference splitting. Moving the reference by
\(u\) changes \(c\) by the corresponding affine coboundary. Consequently
the module centralizer and four-cell basis group do **not** by themselves
give the orbit set of attaching lifts.

This blocks a tempting but false shortcut: quotienting
\(\Gamma(M_A)^d\) by \(\Gamma(\operatorname{Aut}_R M_A)\) would retain
only the linear shadow of a still-unknown affine self-equivalence action.

The linear shadow is nevertheless informative. At rank one, a module unit
\(u\in(\mathbb Z/N^2)^\times\) acts by

\[
\Gamma(u):\lambda\longmapsto u^2\lambda
\tag{XA.4}
\]

on

\[
\Gamma(\mathbb Z/N^2)=
\begin{cases}
\mathbb Z/N^2,&N\text{ odd},\\
\mathbb Z/2N^2,&N\text{ even}.
\end{cases}
\tag{XA.5}
\]

All unit-square and signed-unit-square orbits for \(2\le N\le12\) were
computed without selecting a candidate. They preserve
\(\gcd(\lambda,|\Gamma|)\), but can refine that elementary order shadow.
For \(N=12\), for example, the 288 relative coordinates split into 80
unit-square orbits and 41 signed-unit-square orbits. These are algebraic
relative-coordinate orbits, not 80 or 41 homotopy types.

A new two-sign distinction also appears:

\[
\boxed{
\Gamma(-\operatorname{id}_{M_A})=operatorname{id}_{\Gamma(M_A)},
\qquad
V=-I_d:\lambda\longmapsto-\lambda.}
\tag{XA.6}
\]

The sign of the quadratic source and the orientation of the four-cell basis
are different actions. The first disappears under the homogeneous quadratic
functor; the second generally survives on the lift coordinate. This is a
new concrete reason that source orientation, quadratic transport, and top
cell orientation must not be merged.

The deck linear part was also calculated for every rank-one action
\(0\le a<N\), \(2\le N\le12\):

\[
1+Na\quad\longmapsto\quad(1+Na)^2
=1+2Na+N^2a^2
\tag{XA.7}
\]

in the appropriate \(\Gamma\)-modulus. Its order always divides the deck
order on \(M_A\), and sometimes drops—for example from 6 to 3 at
\((N,a)=(6,1)\), and from 10 to 5 at \((10,1)\). This extends the earlier
\(\Gamma\)-nonreflection phenomenon from object pairs to symmetry orders.

The full self-equivalence group, its lift to (XA.1), and the affine
translation cocycle remain open. A future nonconstant secondary shadow must
be invariant under that actual action, not only under the bounded linear
surrogate.

```text
rank-one moduli                     11
rank-one deck actions               77
rank-one/rank-two order controls    22
checks                              21 / 21
```

> **Freeze evidence, not ontology.**

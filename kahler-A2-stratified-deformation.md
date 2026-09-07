# The universal \(A_2\) stratified deformation

Status: active notebook. Date: 2026-09-07.

## 1. Orbit and stabilizer strata

Let \(Q=(1\to2)\) and

\[
 M_u=(k\xrightarrow{u}k),\qquad
 (g_1,g_2)\cdot u=g_2ug_1^{-1}.
\tag{A2D.1}
\]

### Proposition 1 (two coarse orbits, unequal stacky strata)

The representation line has exactly two gauge orbits:

\[
 \{0\},\qquad \mathbb A^1\setminus\{0\}.
\tag{A2D.2}
\]

The zero orbit is \(S_1\oplus S_2\), and every nonzero arrow is isomorphic
to \(M_1\). Their automorphism groups are

\[
 \operatorname{Aut}(M_0)=\mathbb G_m^2,
 \qquad
 \operatorname{Aut}(M_u)=\mathbb G_m\quad(u\ne0),
\tag{A2D.3}
\]

where the latter is the diagonal subgroup. Hence the quotient stack

\[
 \mathfrak M_{(1,1)}(A_2)=[\mathbb A^1/\mathbb G_m^2]
\tag{A2D.4}
\]

has a closed split stratum with a two-dimensional stabilizer and an open
nonsplit stratum with a one-dimensional stabilizer. The coarse orbit set has
two points but does not retain this isotropy jump.

Proof. If \(u,v\ne0\), take \(g_1=1\), \(g_2=v/u\). If \(u=0\), every gauge
pair fixes it. If \(u\ne0\), the stabilizer equation \(g_2u=ug_1\) gives
\(g_1=g_2\). These are scheme equations and therefore hold over every base
field, not only on the finite panels used for reconstruction. \(\square\)

The closure of the open orbit meets the split point. This is the first
stratification the campaign will compare with cross-ratio boundary,
valuation walls, and metric compactification; none is identified yet.

> **Freeze evidence, not ontology.**

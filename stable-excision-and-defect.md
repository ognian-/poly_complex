# Stable excision, lax pullback, and the nodal defect

Status: source-native finite theorem and guarded hostile test. Date:
2026-09-10.

## 1. A finite Tamme panel

Let \(\mathcal V=\operatorname{Perf}(k)\),

\[
 \mathcal A=\mathcal V^2,qquad
 \mathcal B=\mathcal V^2,qquad
 \mathcal C=\mathcal V,
\]

and set

\[
 p(a_1,a_2)=a_1\oplus a_2,qquad q(b_1,b_2)=b_1.
\]

The functor \(q\) is a localization with fully faithful right adjoint
\(c\mapsto(c,0)\).  The pullback is

\[
 \mathcal D\simeq\mathcal V^3,qquad
 (a_1,a_2,b_2)\longmapsto
 ((a_1,a_2),(a_1\oplus a_2,b_2)).                     \tag{114.6}
\]

Thus the square is excisive after Ind-completion.
The pullback has three coordinates \((a_1,a_2,b_2)\).

The lax pullback \(\mathcal L=\mathcal A
\mathbin{\overrightarrow\times}_{\mathcal C}\mathcal B\) consists of
triples \((a,b,p(a)\to q(b))\).  Tamme supplies two distinct sequences:

\[
 \mathcal B\longrightarrow\mathcal L\longrightarrow\mathcal A
 \quad\text{(split exact)},                           \tag{114.7}
\]

and

\[
 \mathcal D\longrightarrow\mathcal L\xrightarrow{\operatorname{Cone}}
 \mathcal C
 \quad\text{(excisive exact)}.                       \tag{114.8}
\]

For nonconnective K-theory, (114.7) identifies
\(K(\mathcal L)\simeq K(k)^4\).  In coordinates, (114.8) becomes

\[
 K(k)^3\xrightarrow{d}K(k)^4\xrightarrow{m}K(k),
\]

\[
 d=\begin{pmatrix}1&0&0\\0&1&0\\1&1&0\\0&0&1\end{pmatrix},
 \qquad m=\begin{pmatrix}-1&-1&1&0\end{pmatrix}.     \tag{114.9}
\]

The columns of \(d\), followed by \((0,0,1,0)^T\), form a unimodular
basis of \(\mathbb Z^4\); in that basis \(m\) is projection onto the last
coordinate.  Hence (114.9) is a fibre sequence after tensoring with every
homotopy group of \(K(k)\).  This is an actual weakly localizing observer,
not a rank-count surrogate.

If the \(b_2\) pullback coordinate is deleted, the composite remains zero
but the image of \(d\) has rank two while \(\ker m\) has rank three.  This
hostile square is commutative but not a pullback and excision fails already
on the displayed K-shadow.

## 2. A Milnor square whose first defect is not Tor-one

Put \(R=k[x,y]/(xy)\).  The branch square

\[
\begin{matrix}
R&\longrightarrow&k[x]=R/(y)\\
\downarrow&&\downarrow\\
k[y]=R/(x)&\longrightarrow&k
\end{matrix}                                           \tag{114.10}
\]

is a Milnor pullback: a pair of branch polynomials with equal constant term
has the unique normal form \(c+xp(x)+yq(y)\).

Resolve \(R/(x)\) by the two-periodic complex alternating multiplication by
\(x\) and \(y\).
After tensoring with \(R/(y)=k[x]\), its differentials alternate between
multiplication by \(x\) and zero.  Therefore

\[
 \operatorname{Tor}^R_0(k[y],k[x])=k,\qquad
 \operatorname{Tor}^R_{2j+1}=0,\qquad
 \operatorname{Tor}^R_{2j}=k\quad(j\ge1).             \tag{114.11}
\]

In particular, \(\operatorname{Tor}_1=0\) does not imply Tor-unitality.

Land--Tamme associates a repair
\(Q=k[y]\odot_R^k k[x]\) with underlying spectrum
\(k[y]\otimes_R^{\mathbf L}k[x]\) and a 0-truncation \(Q\to k\).
Equation (114.11) computes the first derived defect at degree two.  For a
truncating localizing invariant such as periodic cyclic homology over
\(\mathbb Q\), \(E(Q)\to E(k)\) is an equivalence, so this observer sees
zero relative defect.  Algebraic K-theory is not truncating; (114.11) alone
does not compute its relative class, which remains open.

The noncommutative nature of repair is not optional: in Land--Tamme's own
flat polynomial panel it is
\(k\langle x,y\rangle/(yx-\alpha)\), although its underlying module is
\(k[x]\otimes_k k[y]\).

## Theorem 114.B

Lax additivity, excisive Mayer--Vietoris, and pullback repair are three
compatible but nonidentical constructions.  The finite panel verifies the
first two on an exact K-theory matrix, while the nodal panel shows that the
repair retains higher Tor invisible to every truncating observer.  No
K-theory failure is claimed without a K-class computation.

> **Freeze evidence, not ontology.**

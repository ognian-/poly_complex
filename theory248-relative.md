# Theory 248 — native relative quotient-graph join on a non-Fermat octic pencil

Theory 247's [fixed-fibre graph](theory247-explicit-correspondence.md) does
extend to an algebraic family after a finite étale parameter cover. The
[independent construction](theory248-relative-family-agent.md) contains the
full algebraic proof; the [finite receipt](theory248-relative.json) checks
the character and Jacobian-ring consequences. The scope is a **non-Fermat
3+3 split-sum pencil**, not arbitrary smooth octics.

Put \(h(t)=1-t^2/4\), work over \(t^2\ne4\), and adjoin \(a\) with
\(a^4h(t)=1\), choosing the point \((t,a)=(0,1)\). Fix \(c^4=2\).
The smooth curve \(C_t:x^8+y^8+t x^4y^4=w^8\) has a degree-eight
anti-diagonal quotient

\[
 \phi_t:C_t\longrightarrow
 D_t:\ Y^2=1-tX^4-h(t)X^8,\qquad
 X=cxy/w^2,\quad Y=(x^8-y^8)/w^8.
\tag{1}
\]

The quotient has genus three. With \(b=i a^2\), the reciprocal map

\[
 j_t:D_t\xrightarrow{\sim}D_{-t},\qquad
 (X,Y)\longmapsto(a/X,\;bY/X^4)
\tag{2}
\]

is an isomorphism of complete curves. The exact coefficient identities
are \(b^2(-h)=1\), \(-tb^2=ta^4\), and
\(b^2=(-h)a^8\); all follow from \(a^4h=1\).
It specializes at \(t=0,a=1\) to Theory 247's reciprocal graph.
The apparent poles in (2) are merely affine-chart poles.

Pull back the relative graph under
\(\phi_t\times\phi_{-t}\) to a divisor \(Z_t\) on
\(C_t\times C_{-t}\). The involution
\(\tau(x,y,w)=(-x,y,w)\) survives every fibre, and
\(Z_t^-=(1-\tau_1^*)Z_t/2\) is a relative rational divisor class.
On \(D_0\), \(\tau\) is odd on
\(dX/Y,\ X^2dX/Y\) and even on \(X\,dX/Y\).
The first two are exchanged by \(j_0\); the projector deletes the
middle graph component and all \(H^0\otimes H^2\) and
\(H^2\otimes H^0\) parts. Consequently the primitive class of
\(Z_0^-\) has exactly the four Fermat Hodge characters in the rational
orbit of \((1,1,6\mid5,5,6)\). Its component is nonzero by the
polarized graph pairing. This is **cohomological** equality with the
old full Fermat-group orbit projector, not asserted equality in Chow.
The surviving group
\[
 H=\{(\zeta,\xi)\in\mu_8^2:\zeta^4\xi^4=1\}
\]
gives a second rational projector with the same four \((1,1)\)
lines; the full \(\mu_8^2\) projector itself does not survive the
deformation.

Choose \(\eta^8=-1\) to embed \(C_t,C_{-t}\) in disjoint coordinate
planes of the smooth octic fourfold

\[
 X_t:\quad\sum_{i=0}^5z_i^8+
 t z_0^4z_1^4-t z_3^4z_4^4=0.
\tag{3}
\]

The relative resolved join is a \(\mathbf P^1\)-bundle over the
product of curves. Pull \(Z_t^-\) to it and push properly to \(X_t\);
this yields \(\mathcal S_t\in CH^2(X_t)_{\mathbf Q}\)
algebraically over the étale base. [Ran's §4 construction and
Theorem 4.8](https://www.numdam.org/item/CM_1980__42_1_121_0.pdf)
prove the geometric join and primitive injectivity, including a
local-system formulation over smooth hypersurface parameters.
At \(t=0\), \(\operatorname{cl}(\mathcal S_0)\ne0\)
and is supported on the selected residual orbit. Proper relative
algebraic cycles give a flat rational class of type \((2,2)\);
the nonzero class persists along this smooth family. Thus the
compatible Hodge locus, relative graph family, and native relative
join inputs are **constructed for one selected class on this restricted
family**, not for the entire residual orbit or a general octic.
Coordinate permutations give analogous, but different, local pencils
for the other 44 rational residual orbits.

The exact first-order hostile explains the restriction. The tangent of
(3) at the Fermat point is
\[
 q=z_0^4z_1^4-z_3^4z_4^4\in R_8.
\]
On the four selected eigenmonomials, \(q:R_{18}\to R_{26}\)
has rank two and kernel two. The products of the \(u=1,5\)
characters hit the same target with opposite signs, as do \(u=3,7\);
an appropriate class cancels. But \(q\) does **not** annihilate the
whole four-dimensional orbit. Its common annihilator has 671
monomial tangent directions out of 1251, while the common
annihilator of **all 45** residual orbits remains zero.
The relative graph chooses an integrable class in the rank-two
kernel, without contradicting Theory 247's simultaneous detection.

There is a further same-family calibration:
\(\mathcal S_t\cdot\{2\}\in CH^3(X_t,1)_{\mathbf Q}\)
is a *decomposable* relative higher-Chow class. Its Deligne
regulator is \(\log(2)\operatorname{cl}(\mathcal S_t)\),
nonzero on the smooth fibres by [Theory 247's real/anti-real
argument](theory247-higher-chow-and-loci.md). This supplies a native
relative regulator, **not** an indecomposable collision precycle or
a semistable ray-to-exceptional-Chow comparison. It also does not
compute a normalized fourfold period matrix.

The cover \(a^4h=1\) and complex branch \(i\) must be retained:
rational Chow *coefficients* do not imply descent of this family to
\(\mathbf Q(t)\). An unweighted trace over the cover cancels the odd
component. The fourfolds (3) are non-Fermat but still split as 3+3;
no arbitrary nonsplit spread, integral saturation, ordinary
Abel–Jacobi detection, or classical-Hodge hard-gate discharge is
claimed. Automatic promotions: zero.

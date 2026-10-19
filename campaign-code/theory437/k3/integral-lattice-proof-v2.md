# Actual cyclic-four pullback: the index, full lattice, and a non-product bridge

Advisory receiver-local derivation for root adjudication. Let

\[
S_a:\quad V^2=tz(t^2-z^2)(t^2-a^2z^2)-u^6,
\qquad a\ne0,\pm1,
\]

be the actual smooth double-plane K3, and let
\(g(t,z,u,V)=(-t,z,iu,-iV)\). Theory436 supplied the degree-four quotient
\[
q:S_a\dashrightarrow Q_a,\qquad
Q_a:y^2=x^3-r^4(r-1)^2(r-a^2)^2.
\]
Throughout §§2–5 assume the precise inherited guard
\(E_{+,a}\not\sim E_\omega\). Thus both K3s have Picard number18. The finite
checker uses rational nonintegral \(j(E_{+,a})\) only as a sufficient certificate;
it does not substitute this for the theorem's full nonisogeny locus. CM fibres
are not covered by the rank-four lattice calculation.

## 1. Binding the source to the actual fixed locus

The points fixed by \(g\) in weighted projective coordinates are
\[
p_0=(0:1:0:0),\quad p_\infty=(1:0:0:0),\quad
p_+=(0:0:1:i),\quad p_-=(0:0:1:-i).
\]
The other four points fixed by \(g^2\) are
\((\pm1:1:0:0),(\pm a:1:0:0)\), forming two \(g\)-orbits.
These lists are complete: if \(z\ne0\), weighted fixedness forces the scalar1,
then \(t=u=V=0\); if \(t\ne0\) and \(z=0\), the scalar is−1, giving
\(u=V=0\); if \(t=z=0\), the chart \(u=1\) gives the last two points.
For \(g^2\), the first chart forces \(u=V=0\), hence the six distinct roots of
\(tz(t^2-z^2)(t^2-a^2z^2)\), and the last chart gives the other two.

At \(p_0\), local coordinates \((u,V)\) have eigenvalues \((i,-i)\); at
\(p_\infty\), after normalizing \(t=1\), they are \((-i,i)\). At \(p_\pm\),
local coordinates \((t,z)\) after normalizing \(u=1\) have eigenvalues
\((i,-i)\). The remaining stabilizers act by \((-1,-1)\). Thus the quotient
has exactly four \(A_3\) and two \(A_1\) singularities. All source hypotheses
for Piroddi's cyclic-four maps are verified on this model; no rank15
classification table is being applied to our rank18 Néron–Severi lattice.

Piroddi [P, §4.3, eq.(4.3.1)] supplies the primitive exceptional lattice by
adjoining its order-four gluing class to \(A_3(-1)^4\oplus A_1(-1)^2\).
The source adapter verifies evenness, saturation index4, determinant64,
and discriminant group \((\mathbb Z/2)^2\oplus(\mathbb Z/4)^2\). This is the
exceptional lattice, not \(T(S_a)\).

## 2. Literal pullback surjectivity, with the gluing retained

Use Piroddi's invariant coordinates
\(\kappa_1,\ldots,\kappa_4\) (four orbit sums),
\(\kappa_5=a_1+a_2,\kappa_6=\rho,\kappa_7=\omega_1,\kappa_8=\omega_2\).
The invariant lattice consists of their integral span with the three half-sums
listed in [P, §3.2]. The **literal integral graph pullback** annihilates the
exceptional classes and maps the unglued source generators to
\[
\kappa_i\ (1\le i\le4),\quad2\kappa_5,\quad4\kappa_6,
\quad4\kappa_7,\quad4\kappa_8.
\]
[P, Prop.4.4.1] then adds the images of
\(\bar\alpha,\bar\chi,\bar\zeta,\bar\eta\) and, crucially, all four
\(y_j\) of eq.(4.3.2). The exact rational-column Hermite calculation in
`source_gluing_v1.py` reconstructs this from those formulas: before the four
\(y_j\), the image has index64 in the invariant lattice; after them, the
bases agree exactly. This independently executes [P, Cor.4.4.2]:
\[
q^*H^2(Q_a,\mathbb Z)=H^2(S_a,\mathbb Z)^{g}.
\tag{1}
\]
There is no division by the degree in (1). On transcendental classes the
pairing still scales by4, and the integral exceptional classes form part of
the kernel. Dropping their ambient gluing, confusing pushforward with
pullback, or replacing pullback by \(q^*/4\) would invalidate the argument.

## 3. The missing index is exactly one

Here is the local splitting argument, separated from the finite calculation.
If an integral symplectic quotient pullback has image the invariant lattice,
and the quotient Néron–Severi determinant is a unit at a prime \(p\), then
\[
q^*T(Q)\otimes\mathbb Z_p=T(S)\otimes\mathbb Z_p.
\tag{2}
\]
Indeed unimodularity gives the orthogonal integral decomposition
\(H^2(Q,\mathbb Z_p)=NS(Q)_{\mathbb Z_p}\oplus T(Q)_{\mathbb Z_p}\).
For \(t\in T(S)_{\mathbb Z_p}\), symplecticity makes it invariant, so lift it
by (1) and split the lift as \(n+u\). Pullback of \(n\) is algebraic and
pullback of \(u\) is transcendental (by adjointness and preservation of
algebraic classes by pushforward). Consequently \(q^*n=0\) and \(q^*u=t\).

Theory436 proved \(|\det NS(Q_a)|=9\), so (2) applies at2. It also proved that
\(T(S_a)/q^*T(Q_a)\) is killed by4 via the norm identity. This finite group is
therefore both2-primary and zero after tensoring with \(\mathbb Z_2\), hence
zero. In particular
\[
[T(S_a):q^*T(Q_a)]=1,\qquad
T(S_a)\cong T(Q_a)(4),\qquad |\det T(S_a)|=2304.
\tag{3}
\]
The isometry in (3) respects Hodge structures after scaling the form. It is
not a degree-one map or an isomorphism of the underlying surfaces.

As a retained independent partial route, the commuting non-symplectic
\(h:u\mapsto\zeta_3u\) gives the pullback cokernel an Eisenstein-module
structure. Since2 is inert, its order is a power of4; this independently
rules out the old determinant candidates36 and576 but does not alone prove
(3). The exact source gluing and odd splitting supply the stronger conclusion.

## 4. Full integral lattices from the actual elliptic quotient

The inherited fibre configuration is \(IV^*,IV,IV,IV^*\), Mordell–Weil rank0,
and torsion exactly \(\mathbb Z/3\). Thus \(NS(Q_a)\) is the index3 extension
of \(U\oplus E_6(-1)^2\oplus A_2(-1)^2\) from the torsion section.
The height formula forces this nonzero torsion section to meet nonidentity
components at all four fibres: their maximum corrections sum to4, which is
already the required zero-height total; any omission is too small. Choose
orientations so its discriminant class is \(h=(1,1,1,1)\).

The four discriminant quadratic coefficients are
\((-4,-4,-2,-2)/3\). The source adapter enumerates \(H^\perp/H\), for
\(H=\langle h\rangle\), and finds9 elements. Representatives
\[
v=(0,1,0,1),\qquad w=(0,2,2,0)
\]
have quadratic values0 and mutual pairing1/3 modulo1. Hence
\(q_{NS(Q)}\) is the hyperbolic finite form of \(U(3)\); its negative is
isometric to itself. The transcendental lattice has signature(2,2), rank4,
and discriminant length2. The uniqueness theorem [M, Thm.2.2, p.110], with
\(2\le4-2\), therefore identifies it with \(U\oplus U(3)\). Combining with
(3) yields
\[
\boxed{T(Q_a)\cong U\oplus U(3),\qquad
       T(S_a)\cong U(4)\oplus U(12).}
\tag{4}
\]
These are lattice isometry classes, not an explicitly constructed marking of
individual geometric cohomology generators. Their Smith factors are
\((1,1,3,3)\) and \((4,4,12,12)\), respectively.

## 5. A sharper obstruction and a positive quotient-side route

If \(S_a=\operatorname{Km}(A)\), then \(T(S_a)=T(A)(2)\). Formula(4) would
force \(T(A)=U(2)\oplus U(6)\), whose2-primary discriminant group has length4.
But \(T(A)\) embeds primitively in \(H^2(A,\mathbb Z)=U^3\); its complement
has rank2 and cannot have a discriminant group requiring4 generators.
Therefore the actual \(S_a\) is **not a Kummer surface of any abelian surface**
on this nonisogenous locus. The same length argument applied to \(T(S_a)\)
excludes a primitive embedding into \(U^3\), so it has no Shioda–Inose
structure in the precise sense of [M, Def.6.1/Thm.6.3]. This does not exclude
other finite correspondences or rational motivic splittings.

In contrast, \(T(Q_a)=U\oplus U(3)\) has an explicit primitive embedding into
\(U^3\). Take the first \(U\) identically and, in the remaining \(U^2\) with
basis \(e_1,f_1,e_2,f_2\), take
\[
x=e_1,\qquad y=3f_1+e_2.
\]
They form \(U(3)\), are primitive (a2×2 minor is1), and their orthogonal
complement is generated by \(e_1-3f_2,e_2\), with Gram \(U(-3)\cong U(3)\).
[M, Thm.6.3] therefore gives a Shioda–Inose structure on the **actual quotient
\(Q_a\)** and an abelian surface \(A_a\) with \(NS(A_a)\cong U(3)\).
Composing with \(q\) gives a degree8 dominant rational map
\(S_a\dashrightarrow\operatorname{Km}(A_a)\), as an existence theorem.

This is a concrete new producer target, not yet an equation-producing
constructor: find the Nikulin involution of this \(Q_a\), the abelian carrier,
and the exact rational maps. The lattice \(U(3)\) suggests degree-three
elliptic gluing. Its primitive isotropic rays give elliptic curves with mutual
intersection3, and the addition map from their product has kernel of order3 (the kernel is
identified with their intersection) and hence degree3.
An explicit identification of those elliptic factors with the repository's
marked donor curves remains open. The present proof does not supply their
polynomial equations or a field-of-definition descent.

## Source use and boundaries

[P] B. Piroddi, *K3 surfaces with a symplectic automorphism of order4*,
arXiv:2208.01962v1 (2022), §§3.2,4.3–4.4, specifically Cor.4.4.2.
https://arxiv.org/html/2208.01962v1 . The source's rank15 family classification
is deliberately not used. The exact mathematical maps above are independently
executed, including the gluing classes necessary for the image equality.

[M] D. Morrison, *On K3 surfaces with large Picard number*, Invent.Math.75
(1984),105–121, Thm.2.2(p.110), Lemma2.4(p.111), Thm.6.3(p.118).
https://web.math.ucsb.edu/~drm/papers/k3Picard.pdf . The scanned pages were
visually inspected; no OCR theorem substitution is used.

All quotient existence, fibre valuations, torsion/rank guards and the literal
actual map are inherited from the independently reviewed Theory436 derivation.
The new finite service verifies fixed-locus algebra, source gluing, finite
quadratic forms, matrices, and changed rational-parameter guard checks. It
cannot certify complex analytic cohomology, the cited lattice theorem, or the
existence theorem for a Shioda–Inose structure. No novel K3 family or general
Hodge-conjecture result is claimed. The CM locus is separate; the full geometric
marking, equations for the abelian-side bridge, descent, and independent
prior-art comparison remain live successor obligations.

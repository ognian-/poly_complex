# Theory 248 orthogonal advisory — a nonline octic-surface divisor and a bounded DB degree-one companion

Status: fresh orthogonal/skeptical subagent packet. These are receiver-local
calculations for two **independent** pilots; atlas promotion belongs to the
main agent. Baseline is the Theory 248 plan at commit
`12fbde9c2298d8b31d03dc9b580a12475364ad7c` and its inherited Theory
247/230 assertions. No relative fourfold family, Smith saturation, integral
cycle basis, or general-Hodge claim is inferred. `automatic_promotions=0`.

## Pilot A — an explicit curve outside the Fermat-octic-surface line span

Let
\[
 S=\{z_0^8+z_1^8+z_2^8+z_3^8=0\}\subset\mathbf P^3_{\mathbf C}.
\]
Choose \(\lambda^4=2\). The quadric \(Q: z_3^2=\lambda z_0z_2\)
cuts a **reducible** divisor on \(S\), because in the coordinate ring of
\(Q\)
\[
 \sum z_i^8=(z_0^4+z_2^4)^2+z_1^8
 =(z_0^4+z_2^4-i z_1^4)(z_0^4+z_2^4+i z_1^4).
\tag{1}
\]
Write \(C_+\) and \(C_-\) for the two complete-intersection curves
\[
 C_\pm:\quad z_3^2=\lambda z_0z_2,\qquad
 z_0^4+z_2^4=\pm i z_1^4.
\tag{2}
\]
Each has degree \(2\cdot4=8\). They are distinct integral curves, not
asserted to be lines or individual components of the *whole* quadric
section. For example, on \(z_0=1\), put \(t=z_3\), so
\(z_2=t^2/\lambda\), and \(C_+\) has
\(z_1^4=-i(1+t^8/2)\). The right side has eight simple zeros, so
the Kummer polynomial is irreducible over \(\mathbf C(t)\). The
\(z_0=0\) boundary is finite, hence supplies no extra curve component.
The same proof applies to \(C_-\). Equation (1) gives
\([C_+]+[C_-]=2h_S\) in \(CH^1(S)\); it does **not** make either
summand a line-span class.

Here is a direct algebraic correspondence and nonzero-period test for the
missing character. Let \(F\) be the Fermat octic curve
\(x^8+y^8=1\), and let
\(D: X^8+Y^2=1\) be the smooth genus-three hyperelliptic curve.
Fix \(c^4=2i\), so \(c^8=-4\). Two different quotient maps are
\[
 \phi_A(x,y)=(x,y^4),\qquad
 \phi_B(u,v)=\left(cu/v^2,(1+u^8)/v^8\right).
\tag{3}
\]
They extend across the missing affine points to morphisms of smooth
projective curves. The first has generic degree four. For the second,
\(U^8=-4u^8/v^{16}\) and
\(V^2=(1+u^8)^2/v^{16}\); using \(u^8+v^8=1\) gives
\(U^8+V^2=1\). Given generic \((U,V)\), \(v^8\) is determined and
there are eight choices of \(v\), with \(u=Uv^2/c\); thus its generic
degree is eight. Its deck action is
\((u,v)\mapsto(\zeta^2u,\zeta v)\), \(\zeta^8=1\).

The inherited hidden automorphism
\[
 j(X,Y)=\left(X^{-1},iY/X^4\right)\tag{4}
\]
preserves \(D\) and extends across \(X=0,\infty\). For
\(\omega_1=dX/Y\), \(\omega_3=X^2dX/Y\), direct differentiation gives
\[
 j^*\omega_3=i\omega_1,\quad j^*\omega_1=i\omega_3,\quad
 \phi_A^*\omega_1=dx/y^4,\quad
 \phi_B^*\omega_3=c^3u^2du/v^6.
\tag{5}
\]
In the last identity, \(d(cu/v^2)/V=c\,du/v^2\), using
\(dv/du=-u^7/v^7\). The two displayed Fermat differentials have
characters \(A=(1,4,3)\) and \(B=(3,2,3)\), respectively, in the
usual three-coordinate notation. The anti-holomorphic dual of \(B\)
has character \(-B=(5,6,5)\).

On \(F\times F\), define the effective divisor
\(Z=(\phi_A\times\phi_B)^*[\Gamma_j]\). The graph orientation is
fixed by the actual integral
\[
 \begin{aligned}
 \int_Z \operatorname{pr}_1^*\overline{\phi_A^*\omega_1}
           \wedge\operatorname{pr}_2^*\phi_B^*\omega_3
 &= 4\cdot8\int_{\Gamma_j}
     \operatorname{pr}_1^*\overline{\omega_1}
       \wedge\operatorname{pr}_2^*\omega_3\\
 &=32i\int_D\overline{\omega_1}\wedge\omega_1\ne0.
 \end{aligned}\tag{6}
\]
The last inequality follows from the positive polarization of a
nonzero holomorphic one-form. Hence \([Z]\) has a nonzero
\(A\mid-B\) component. Under separate scaling of the four affine
coordinates, this has character
\[
 a=(1,4,5,6),\qquad \sum a_i=16.
\tag{7}
\]
Unlike the Theory 247 fourfold graph character \((1,1\mid5,5)\), this
one is invariant under simultaneous eighth-root scaling: its exponent
sum is \(0\pmod8\). The old graph therefore **cannot** simply be pushed
through the surface quotient; the new two-quotient construction is
essential.

To identify the actual surface curve, choose \(\xi^8=-1\) and
\(\xi^4=-i\), and choose \(\lambda=c\xi\), so \(\lambda^4=2\).
The rational map
\[
 q:F\times F\dashrightarrow S,\qquad
 (x,y;u,v)\longmapsto[x:y:\xi u:\xi v]
\tag{8}
\]
has projective formula
\([a f:b f:\xi d e:\xi e' e]\) if
\([a:b:e]\), \([d:e':f]\) are the two curve points with
\(a^8+b^8=e^8\), \(d^8+(e')^8=f^8\). Its 64 base points have
\(e=f=0\); blowing them up gives a proper generically finite map
\(\widetilde q:Y\to S\) of degree eight. Generically its fibres are
the simultaneous \(\mu_8\)-scaling orbits. (The local base ideal is
\((e,f)\), so one blowup resolves this displayed map.)

On the dense affine domain where all expressions are defined, the
graph condition \(\phi_B(u,v)=j(\phi_A(x,y))\) is
\[
 v^2=cxu,\qquad (1+u^8)/v^8=i y^4/x^4.
\tag{9}
\]
The first equation is precisely \(Q\) under (8). Under it,
\(v^8=c^4x^4u^4=2ix^4u^4\). Then the second equation is equivalent,
using \(u^8+v^8=1\), to
\(u^4+i x^4+y^4=0\), which becomes
\(z_0^4+z_2^4=i z_1^4\) because \(\xi^4=-i\). Thus the closure of
the image of \(Z\) is **\(C_+\), not all of \(S\cap Q\)**. Every
generic point of \(C_+\) has eight lifts satisfying (9), so the strict
transform of \(Z\) pushes to \(8[C_+]\). A total-transform convention
can add exceptional divisors whose images are standard Fermat lines;
these cannot affect (7).

For completeness, the cohomological transfer does not rely merely on
support. The Fermat-residue description gives a one-dimensional
\(H^2(S,\mathbf C)_a\), of Hodge type \((1,1)\) since every unit
\(1,3,5,7\) sends \(a\) to a residue tuple summing to 16. The blowup
\(Y\) has a one-dimensional \(a\)-eigenspace in
\(H^1(F)_{(1,4)}\otimes H^1(F)_{(5,6)}\). Its exceptional-point
permutation modules have only characters with each pair sum zero;
\(1+4\not\equiv0\) and \(5+6\not\equiv0\pmod8\), so they contribute
nothing to this eigenspace. Since \(\widetilde q_*\widetilde q^*=8\)
on \(H^2(S)\), pullback is injective and hence is an isomorphism of
these one-dimensional \(a\)-lines. Equation (6) proves that
\([Z]_a\ne0\), so \(\widetilde q_*[Z]_a=8[C_+]_a\ne0\).

The inherited line-span criterion allows a character only when some
partition of the four coordinates has complementary sums eight in
both pairs. The tuple \((1,4,5,6)\) has **no complementary pair**.
Therefore \([C_+]\) is outside the rational span of the Fermat-surface
lines. This is a genuine explicit *nonline divisor*, stronger than
merely invoking Lefschetz \((1,1)\), but not an integral saturation
claim. The exact four-coordinate enumeration returns 175 primitive
rational Hodge characters, 127 line-supported characters, and 48
missing characters. The latter have multisets
\((1,4,5,6)\) and \((2,3,4,7)\), 24 each. The rational unit orbit
of (7) has size four; coordinate permutations supply 12 distinct
orbits and exactly these 48 directions. Applying the rational orbit
projector (cyclotomic trace of the character idempotent) to the
permuted \(C_+\) classes gives explicit \(\mathbf Q\)-divisor recipes
for their entire *rational* complement. This last 48-orbit extension
uses the standard character-equivariance and one-dimensionality; it
does not assert 48 integral generators or determine Smith invariants.

## Pilot B — exact local DB/Connes companion, not a full comparison

The [pinned Magalhães DB source](https://arxiv.org/abs/2609.21034)
(mirrored `../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex`,
SHA-256 `a368975a6001ae521380c9bb2813280d2116621dfe54e86220a1f04a6ec3103c`)
constructs a Tate-graded **path cdga** \(P=P_{\rm DB}(\mathcal A(X))\)
and computes its cohomology. In its blowup example the product of two
degree-zero, Tate-one divisor classes gives the nonzero
\(r\in H^0(P,2)\), the AJ residual of Theory 230. It is not a
cohomological degree-two class: the Tate twist includes a \([2p]\)
shift. Select degree-zero cocycles \(\widetilde\alpha,\widetilde\beta\)
in \(P(-,1)\) and put \(R=\widetilde\alpha\widetilde\beta\in
P(-,2)^0\), so \(dR=0\), \([R]=r\ne0\).

There is a canonical **restricted** two-cell mixed complex inside the
normalized Hochschild mixed complex of the cdga \(P\):
\[
 V_R=\langle R,\eta_R=1|R\rangle,\qquad
 (d+b)R=(d+b)\eta_R=0,\quad B R=\eta_R,\quad B\eta_R=0.
\tag{10}
\]
Here \(R\) has Hochschild length/degree zero and Tate degree two;
\(\eta_R\) has length/degree one, internal cohomological degree zero
and the **same** Tate degree two. The normalized convention kills the
unit-degenerate terms in \(B(1|R)\). If
\(K=\ker(\overline C_\bullet(E)\to\overline C_\bullet(A))\) is
Theory 230's relative target and \(\omega_r=1|r\), then
\[
 F_R:V_R\longrightarrow\langle r,\omega_r\rangle\subset K,
 \qquad R\mapsto r,\quad\eta_R\mapsto\omega_r
\tag{11}
\]
is a strict **two-cell** mixed-complex map: both sides have zero
Hochschild differential on these cells and \(B\) sends degree zero
to degree one. The target identity and nonzero class
\([\omega_r]\ne0\in HH_1(K)\) are the inherited Theory 230 exact
result, not a new relative comparison theorem.

The source degree-one class is also non-boundary. The Tate Euler
derivation \(D_T(x)=p x\) of the graded-commutative cdga \(P\)
commutes with \(d\). On normalized Hochschild one-chains set
\(\Phi(a_0|a_1)=a_0D_T(a_1)\). The graded Leibniz rule and Koszul
commutativity give \(\Phi b=0\) on two-chains, while compatibility
with the internal differential gives \(\Phi d=d\Phi\) with the
standard total-complex signs. Thus
\(\Phi(\eta_R)=D_T(R)=2R\), whose class is \(2r\ne0\) over
\(\mathbf Q\). This detects \([\eta_R]\ne0\) in source Hochschild
degree one. In degree zero alone, the source would have \(B=0\) and
could not map \(R\) to \(r\) while respecting \(B\); (10) is the
minimum degree correction.

This is deliberately **not** the requested global
`DBToRelativeCyclicComparison`: (11) is a hand-specified map on a
two-generator subcomplex, not induced by a multiplicative morphism
\(P\to E\), and it does not identify the source with a *relative*
DB-chain model. The source supplies a cohomological square-zero
projection \(H^*(P)=E\to A\), not a strict cdga quotient
\(P\to A\) with a verified kernel mixed complex. Its contraction
\(P\leftrightarrows C_{\rm DB}\) is a chain homotopy equivalence,
not a multiplicative cyclic comparison. In particular, inserting
\(R\) into ordinary DB forms and calling a formal de Rham differential
the Connes operator would be a type error. A full comparison still
requires a filtered/Tate-compatible relative source, a unital
Koszul-signed chain or \(A_\infty\) transfer on every Hochschild
degree, compatibility with \(b,d,B\), and the inherited odd-parity
and 2-primary hostiles. The rational path-cdga pilot says nothing
about Theory 235's integral order-two character.

## Authority, checks, and reopening conditions

- **Receiver-local proof claimed:** equations (1)–(9), the graph
  pairing, degree-eight transfer, and the nonline character of
  \(C_+\); the two-cell mixed-complex identities (10)–(11) and Euler
  detection under the source's stated cdga/rational hypotheses.
- **Exact finite check:** enumeration over \(\{1,\ldots,7\}^4\)
  with all units \(1,3,5,7\) returned \(175,127,48\); (7) lies in
  the missing set, and its coordinate permutations yield 12 rational
  four-character orbits covering the 48 missing addresses.
- **Inherited/source-scoped:** Fermat residue eigenspace
  one-dimensionality and line-support criterion from Theory 244–246;
  the DB path-cdga and blowup AJ product from the pinned Magalhães
  source; target \(B(r)=1|r\ne0\) from Theory 230.
- **Failed shortcut:** the Theory 247 quotient graph with surface
  coordinate character \((1,1,5,5)\) has diagonal exponent sum
  \(12\not\equiv0\pmod8\); averaging over the degree-eight surface
  deck group kills it. A Smith computation on the old 127-line list
  cannot manufacture the new 48 directions. A degree-zero DB-only
  map cannot preserve Connes \(B\).
- **Still open:** independent reconstruction of the geometric transfer
  and all desired formal/source signs; explicit intersection/Smith
  saturation of the enlarged *integral* divisor lattice; a relative
  fourfold or nonsplit lift; a full filtered DB-to-relative-cyclic
  mixed map. A failure of the character-equivariant transfer, or a
  previously unaccounted exceptional \(a\)-character, would reopen the
  nonline conclusion; the displayed pair-sum guard excludes the latter.

No corpus file was modified; no manifest or commit was made.

# A cyclic-three Kummer quotient and an arithmetic descent obstruction

*Working paper for specialist review. The literature comparison and the
computational supplement accompany this text. No priority claim is made.*

## Abstract

We give a marked abelian presentation of a one-parameter family of elliptic
K3 surfaces. The abelian surface is a cyclic order-three quotient of two
specified elliptic curves. A correspondence determines the integral
transcendental comparison, including its index-three extension; the extension
is selected by monodromy rather than by its discriminant alone. We compute a
sextic function-field equation for the arithmetic Kummer quotient. A
radical-free correspondence compares it with a scalar twist of the elliptic
K3 model, but these models are not isomorphic over the rational parameter
field. At a smooth rational parameter their good reductions have different
point counts. Thus the integral complex comparison and the rational
algebraic correspondence leave a further arithmetic descent problem.

## 1. Statements and context

For \(a\ne0,\pm1\), put \(D=a^2-1\), and let \(Y_a\) denote the smooth
minimal model of
\[
 y^2=x^3-(u^2-4a^2)^3(u-1-a^2)^2.                 \tag{1}
\]
Over \(\mathbf C\), define
\[
 E_a:\ v^2=s^3+9s^2-24s/D+16/D^2,\quad P=(0,4/D),
 \qquad E_0:\ \eta^2=\xi^3-1,\quad Q=(0,i),
\]
and
\[
 B_a=E_a\times E_0,\qquad
 A_a=B_a/\langle(P,Q)\rangle.                     \tag{2}
\]
Both points have order three. Write \(T\) for the integral transcendental
lattice, \(U\) for the integral hyperbolic plane and \(L(n)\) for a lattice
whose pairing is multiplied by \(n\).

**Theorem 1.** For every \(a\in\mathbf C\setminus\{0,\pm1\}\),
\(Y_a\simeq\operatorname{Km}(A_a)\). If \(E_a\) and \(E_0\) are not
isogenous, then
\[
 T(A_a)\simeq U\oplus U(3),\qquad
 T(Y_a)\simeq U(2)\oplus U(6),\qquad NS(A_a)\simeq U(3).
                                                               \tag{3}
\]
An explicitly specified rational algebraic correspondence induces an
integral map \(T(A_a)\to T(Y_a)\) with pairing multiplier two.

The rank-four formulas have the stated nonisogeny hypothesis. The geometric
identification also holds at smooth rank jumps. The theorem specifies an
abelian carrier; it does not assert uniqueness among all Kummer presentations.
An integral action on \(T\) does not assert an integral Chow correspondence.

For arithmetic statements replace \(E_0\) by
\[
 E_-:\eta^2=1-\xi^3,\quad Q_-=(0,1),\qquad
 A_-=(E_a\times E_-)/\langle(P,Q_-)\rangle .
\]
These objects are defined over \(\mathbf Q(a)\). Set
\[
 b=S-12,\quad c=2S-16+8/D,\quad
 \Delta_1=-4b^3-27c^2,\quad\Delta_2=-4V^3-108.
\]

**Theorem 2.** The geometrically integral affine equation
\[
 (W^3-3bVW-27c)^2=\Delta_1\Delta_2/4                \tag{4}
\]
has the function field of \(\operatorname{Km}(A_-)\). This holds at every
smooth parameter, including CM parameters.

The affine sextic need not be smooth. Its smooth projective resolution is
the Kummer K3 surface. Equation (4) does not give a birational coordinate
map to (1).

**Theorem 3.** Put \(d=u^2-4a^2\), \(e=u-1-a^2\), and
\[
 Y_a^{\rm tw}:\quad y'^2=x'^3+d^3e^2/D^2.
                                                               \tag{5}
\]
There is a rational algebraic correspondence over \(\mathbf Q(a)\) from
\(A_-\) to \(Y_a^{\rm tw}\) inducing the integral complex transcendental
comparison of Theorem 1. Nevertheless, neither \(Y_a\) nor
\(Y_a^{\rm tw}\) is isomorphic over \(\mathbf Q(a)\) to the specified
\(\operatorname{Km}(A_-)\). At \(a=2\) neither is isomorphic over
\(\mathbf Q\) to that Kummer model.

The cyclic product-quotient construction of these isotrivial K3 surfaces is
classical [GP, §7.1]. The Kummer lattice comparison, high-Picard Torelli
criterion and elliptic-surface methods are also established tools
[GS, Hu, M, SS]. Our subject is the specified equations, torsion marking,
integral extension and arithmetic comparison. The accompanying prior-art
matrix distinguishes these calculations from established model classes.
No general algebraicity theorem or solution of the Hodge conjecture is
asserted.

## 2. The curve and the actual correspondence

Choose \(k^3=D\), put \(h=(1+a^2)/D\), and let
\[
 C_a:\quad w^2=z^6+2hz^3+1 .
\]
This curve is smooth of genus two. Indeed its quadratic polynomial in
\(z^3\) has distinct nonzero roots when \(aD\ne0\). The involution
\(\kappa(z,w)=(1/z,w/z^3)\) and its product with the hyperelliptic
involution have, respectively, the plus and minus elliptic quotients
\[
 p_\pm(z,w)=(T,Z_\pm)=(z+1/z,w(z\pm1)/z^2),\qquad
 Z_\pm^2=(T\pm2)(T^3-3T+2h).
                                                               \tag{6}
\]
The plus quotient becomes the pointed \(E_a\) by
\[
 s=\frac4{D(T+2)},\qquad v=\frac{4Z_+}{D(T+2)^2}.
                                                               \tag{7}
\]
The two elliptic quotients are isogenous. For completeness, if
\(\tau(z,w)=(\zeta_3z,w)\), then
\(\kappa\tau\kappa=\tau^{-1}\) and \(1+\tau+\tau^2=0\) on
\(H^1(C_a)\). Orthogonality of the two involution eigenspaces gives
\(p_+^*p_{+*}+p_-^*p_{-*}=2\). As
\(p_{+*}\tau p_+^*=p_{+*}\tau^{-1}p_+^*=-1\), the homomorphism
\(p_{-*}\tau p_+^*\) has adjoint composite \(4-1=3\). It is an isogeny
of degree three. This also supplies the nonisogeny implication needed below.

On \(C_a\times E_0\), the functions
\[
 u=Dz^3+1+a^2,\qquad X=k^2z^2\xi,\qquad
 v_Y=D^2z^3w\eta
\]
satisfy
\[
 v_Y^2=(u^2-4a^2)\bigl(X^3-(u-1-a^2)^2\bigr).
                                                               \tag{8}
\]
The substitutions \(x=dX,\ y=dv_Y\) give (1). This map, denoted \(g\),
has degree six: its invariance group is generated by
\[
 (z,w,\xi,\eta)\mapsto(\zeta_3z,w,\zeta_3\xi,\eta),\qquad
 (z,w,\xi,\eta)\mapsto(z,-w,\xi,-\eta).
\]
The invariant functions recover the quotient field, and a generic point
has exactly the three cube-root choices and the two simultaneous signs.

Let \(p=p_+\times1:C_a\times E_0\to B_a\), and resolve the graphs to define
\(\Psi=g_*p^*\) on transcendental cohomology. Exceptional divisor
corrections act trivially on this part. The quotient trace identity gives
\[
 \Psi^\dagger\Psi
 =2(2-\zeta_3-\zeta_3^2)=6.                        \tag{9}
\]
Here the two cross terms use \(p_{+*}\tau^{\pm1}p_+^*=-1\); the second
involution is \(+1\) on the mixed tensor product.

If \(E_a\not\sim E_0\), neither elliptic factor of \(J(C_a)\) maps
nontrivially to \(E_0\). Thus the mixed cohomology has no rational
\((1,1)\) classes. Its order-three invariant part has dimension four
(each inverse pair of eigencharacters occurs twice). The quotient
resolution adds algebraic classes only, so \(T(Y_a)\) has rank four.

The integral computation in Appendix A gives
\(T(Y_a)=U(2)\oplus U(6)\), of determinant \(144\). Since
\(T(B_a)=U\oplus U\), (9) proves
\[
 [T(Y_a):\Psi T(B_a)]^2=6^4/144=9.                \tag{10}
\]
The maps, not just the determinants, define this inclusion.

## 3. The index-three extension and the carrier

Use \(\Psi^{-1}\) to transport \(T(Y_a)\) to
\(W_\mathbf Q\), \(W=H^1(E_a,\mathbf Z)\otimes H^1(E_0,\mathbf Z)\),
and divide its pairing by two. The resulting even integral lattice \(M\)
contains \(W(3)\) with index three. It is determined by a line in \(W/3W\).

Equivariance under \(1\times\zeta_3\) forces this line into
\(H^1(E_a,\mathbf F_3)\otimes\langle Q\rangle\). Indeed
\(\zeta_3-1\) has degree three on \(E_0\), and its nontrivial unipotent
action modulo three fixes precisely \(\langle Q\rangle\).
There are four possible first-factor lines. The actual correspondence
over the cover \(k^3=a^2-1\) makes the selected line monodromy invariant.

The division polynomial of \(E_a\) is
\[
 3s\bigl(s^3+12s^2-48s/D+64/D^2\bigr).
\]
After \(s=t-4\), the cubic becomes
\[
 t^3-\frac{48a^2}{D}t+\frac{64a^2(2a^2-1)}{D^2}.
                                                               \tag{11}
\]
At \(a=0\) the cover \(k^3=a^2-1\) is unramified. Both nonleading
coefficients of (11) have valuation two. Its Newton polygon has slope
\(-2/3\), so every root has valuation \(2/3\). No root belongs to
\(\mathbf C(a,k)\). The cubic is irreducible and its three cyclic
subgroups are permuted transitively. The remaining subgroup is
\(\langle P\rangle\). Therefore
\[
 M=W+\mathbf Z(P\otimes Q)/3
\]
with pairing three times the product pairing, using primitive integral
lifts of the torsion lines through the principal polarizations.

Independently choose symplectic homology bases so that
\(P=e_1/3,\ Q=f_1/3\). The quotient (2) has period lattice
\[
 \Lambda_A=\Lambda_B+\mathbf Z(e_1+f_1)/3.
\]
Expanding its six exterior products shows that its mixed rational
subspace meets \(\bigwedge^2\Lambda_A\) in
\[
 (\Lambda_E\otimes\Lambda_0)+\mathbf Z(e_1\wedge f_1)/3.
                                                               \tag{12}
\]
The intersection pairing is multiplied by three, the degree of the
isogeny. To make the passage from homology to cohomology explicit, let
\(\alpha_1,\alpha_2,\beta_1,\beta_2\) be dual to
\(e_1,e_2,f_1,f_2\). The pullbacks of the cohomology basis dual to
\(((e_1+f_1)/3,e_2,f_1,f_2)\) are
\(3\alpha_1,\alpha_2,\beta_1-\alpha_1,\beta_2\).
Intersecting their second exterior power with the rational mixed subspace gives
\[
 q^*T(A)=\langle3\alpha_1\beta_1,3\alpha_1\beta_2,
                  3\alpha_2\beta_1,\alpha_2\beta_2\rangle.
\]
Here juxtaposition denotes wedge product. Consequently
\((q^*/3)T(A)=W+\mathbf Z(\alpha_2\beta_2)/3\).
Poincaré duality identifies the marked tensor line with this last line;
its possible sign has no effect on the extension. Equations (11)–(12)
therefore identify the actual extensions as integral Hodge lattices. If \(q:B_a\to A_a\), the comparison is
\[
 \Phi=\tfrac13 g_*p^*q^*:T(A_a)\longrightarrow T(Y_a),
 \qquad \Phi^\dagger\Phi=2.                       \tag{13}
\]
It is integral although its cycle coefficients are rational.

The Kummer comparison \(T(\operatorname{Km}A)=T(A)(2)\), followed by
the high-Picard Torelli consequence [Hu, Corollary 14.3.10], proves
Theorem 1 on the nonisogenous locus. The Néron–Severi lattice of \(A\)
is \(U(3)\): in the same exterior basis its two elliptic subgroups
have square zero and intersection three, and their rational span meets
the full integral lattice in precisely their integral span.

For a smooth rank jump, take local simultaneous resolutions and relative
graph cycles on a small parameter disk. The persistent rank-eighteen
divisor lattices and their integral orthogonal complements form local
systems. The index-three comparison is constant in flat integral bases
and extends from the dense nonisogenous locus. Extra rational
\((1,1)\) classes correspond under this Hodge isometry. Taking their
integral orthogonal complements proves the same comparison on the
special transcendental lattices. Torelli applies there as well.
This argument does not assign rank-four Gram matrices to CM fibres.

## 4. The explicit arithmetic quotient field

On \(E_a\times E_-\), use the pointed Tate equations
\[
 y_1^2-6x_1y_1+(8/D)y_1=x_1^3,\qquad
 y_2^2+2y_2=x_2^3,
\]
where \(x_1=s,y_1=v+3s-4/D,x_2=-\xi,y_2=\eta-1\).
For a smooth cubic \(y^2+Axy+By=x^3\), translation by \((0,0)\) is
\[
 (x,y)\mapsto(-By/x^2,-B^2y/x^3).
\]
It cyclically permutes \(r=(y/x,B/x,-x^2/y)\). Their sum is \(-A\),
product \(-B\), and second symmetric function \(S\). Inversion exchanges
the first and third entries. These functions realize the degree-six
\(S_3\) quotient onto the \(S\)-line: a root has degree at most three,
a second root degree at most two, and \(x=B/r_1,y=r_0x\) recover the curve.

Depressing the first cubic gives triples \(R_i,T_i\) with equations
\[
 R^3+bR+c=0,\qquad T^3+VT+2=0 .
\]
Let \(W=\sum_iR_iT_i\), with the cyclic ordering fixed by the two marked
points. Expanding the product over the six pairings gives (4). This
identity is also checked universally in four independent root variables.

It remains to show generation. The product cover has group \(S_3\times
S_3\), since the base variables \(S,V\) are independent and the curve
covers are geometrically integral. The stabilizer of \(W\) is diagonal
\(S_3\). The only constant-coefficient linear relation among either
triple is its sum zero, as the standard \(S_3\) representation is
irreducible. An equality between two different pairings would force all
their coefficient differences to be equal, hence zero, contradicting
distinct roots. Thus \(W\) has orbit six and generates the fixed field.
Taking simultaneous translation first gives \(A_-\); simultaneous
inversion then gives its Kummer quotient. This proves Theorem 2.

## 5. The twist and the arithmetic obstruction

There is a radical-free map \(C_a\times E_-\dashrightarrow Y_a^{\rm tw}\):
\[
 u=Dz^3+1+a^2,\quad x'=-dz^2\xi,\quad
 y'=-dDz^3w\eta.                                  \tag{14}
\]
Indeed \(d=D^2w^2\), so direct substitution proves (5).
For \(\lambda=ik\), \(\lambda^6=-D^2\), the scaling
\(x'=x/\lambda^2,y'=y/\lambda^3\) identifies (1) and (5).
It conjugates the previous degree-six map to (14).

Writing \(\omega_{\rm tw}=du\wedge dx'/y'\) and
\(\omega_B=(dT/Z_+)\wedge d\xi/\eta\), differentiation and trace give
\[
 p_*\widetilde g^*\omega_{\rm tw}=3\omega_B .
\]
The mixed trace from the minus elliptic quotient is zero by the two
involution eigenspaces. Consequently
\(\tfrac13\widetilde g_*p^*q^*\) is rational over \(\mathbf Q(a)\)
and retains the integral action (13) after complex embedding.

At \(a=2,p=5\), both elliptic factors have six rational points and two
rational points of order dividing two. The odd-degree isogeny preserves
their product's two-torsion, so \(A_-[2](\mathbf F_5)\) has four points.
The Kummer point formula [R, Theorem 7.1] yields
\[
 \#\operatorname{Km}(A_-)(\mathbf F_5)
 =(36+36)/2+5\cdot4=56.                            \tag{15}
\]
The two Weierstrass coefficients of \(Y\) and \(Y^{\rm tw}\) agree modulo
five. The two \(I_0^*\) fibres contribute sixteen points each, the split
\(IV\) contributes sixteen, and the split \(IV^*\) contributes thirty-six.
The two remaining smooth fibres each have six points. Thus
\[
 \#Y(\mathbf F_5)=\#Y^{\rm tw}(\mathbf F_5)=96.       \tag{16}
\]

These are counts on smooth K3 reductions. Appendix B verifies the
resolution and splitting needed to use them. Smooth proper base change
then proves the specialized nonisomorphisms. The same resolutions give
smooth proper families on a connected parameter open containing \(a=2\).
A generic \(\mathbf Q(a)\)-isomorphism would identify their lisse
\(H^2\) systems, including the Frobenius traces at that fibre.
Equations (15)–(16) exclude this, proving Theorem 3.

The scalar cocycle \(\lambda_\sigma/\lambda\) describes \(Y\) versus
\(Y^{\rm tw}\) only. The remaining descent action involves algebraic
divisors. Neither a rational algebraic correspondence nor its integral
action on the transcendental lattice identifies that full action.

## 6. Scope of the contribution and further work

The proved comparison does not construct the birational coordinate map
between (4) and (1) over a specified sufficient extension. Determining that
map and its divisor descent data is a further problem, rather than a
hypothesis in Theorems 1–3. A principally polarized genus-two Jacobian
cannot simply replace our nonisogenous carrier: every square in
\(NS(A)=U(3)\) is divisible by six.

There is a concrete comparison with the known \((1,3)\)-polarized
Kummer theory. Let \(F,G\) be the images of the two elliptic factors in
\(A\). The kernel meets either factor trivially, and their pullbacks
are three translates of the factors. Thus \(F^2=G^2=0,F.G=3\), and
\(L=\mathcal O_A(F+G)\) is ample with \(L^2=6\), of type \((1,3)\).
This polarization exists also at smooth isogenous parameters.

For marked elliptic period ratios \(t,s\) in the upper half plane, the
quotient basis \(((e_1+f_1)/3,f_1,e_2,f_2-e_2)\) has polarization
matrix with elementary divisors \(1,3\). Normalizing its real periods
produces the symmetric complex period matrix
\[
 \tau=\begin{pmatrix}3t&-3t\\-3t&3(t+s)\end{pmatrix}.
\]
Its imaginary part is positive definite, with determinant
\(9\operatorname{Im}(t)\operatorname{Im}(s)>0\).
The coordinate change \((z_E,z_0)\mapsto(6z_E,6(z_0-z_E))\) puts the
lattice in the convention \((2\tau,2\operatorname{diag}(1,3))\)
of [HNS2, §1]. Their four odd theta sections supply an analytic
projective model. On the nonisogenous locus the exceptional cases in
[HNS1, §3] cannot occur: \(U(3)\) has no square-two genus-two class
and no elliptic pair of intersection one. Their construction therefore
embeds the resolved Kummer as a smooth Heisenberg-invariant quartic.
This establishes membership in a known model class, not a new class
of Kummer surfaces. The theta constants have not been eliminated into
quartic coefficients rational in \(a\).

The corrected moduli formulation in [HNS1, Remarks after Theorem 2.2]
is necessary: it distinguishes the Kummer map from the coordinate-squaring
cover, correcting the earlier account [Hunt, Theorem 4.16 and Corollary 4.17].
The two covers cannot be interchanged when transferring a marking.

The specific elliptic equations, chosen torsion kernel, integral comparison,
sextic formula and arithmetic separation were not identified in the
inspected passages of these sources. Their priority remains unresolved.
The possible contribution is this explicit joint calculation; neither
an established model-class theorem nor an unsuccessful search decides its
novelty.

## Appendix A. The integral K3 lattice input

Equation (1) has four minimal singular fibres: \(I_0^*,I_0^*,IV,IV^*\)
at \(2a,-2a,1+a^2,\infty\). The last coefficient, in \(t=1/u\), is
\(-t^4(1-4a^2t^2)^3(1-(1+a^2)t)^2\). The coefficient orders
\(3,3,2,4\) and the tables in [SS] give the fibre types.

There is no torsion section. A prime-order section can have nonzero
component contributions only at the two \(I_0^*\) fibres for prime two,
or at \(IV,IV^*\) for prime three. Their respective maximum totals
are \(1+1=2\) and \(2/3+4/3=2\); for other primes the total is zero.
The height equation requires \(4+2(P.O)\ge4\), a contradiction.
On the nonisogenous locus, the rank computation in §2 therefore gives
\[
 NS(Y)=U\oplus D_4(-1)^2\oplus A_2(-1)\oplus E_6(-1),
 \quad |\det NS(Y)|=144 .
\]

To identify its full transcendental lattice, consider
\[
 Q_a:\quad y_Q^2=x_Q^3-r^4(r-1)^2(r-a^2)^2 .
\]
The symplectic involution
\((r,x_Q,y_Q)\mapsto(a^2/r,a^4x_Q/r^4,-a^6y_Q/r^6)\)
has quotient (8), with invariants
\[
 u=r+a^2/r,\quad X=x_Q/r^2,\quad
 v_Y=(r-a^2/r)y_Q/r^3 .
\]
Its singular fibres are \(IV^*,IV,IV,IV^*\).
The displayed point \((0,i r^2(r-1)(r-a^2))\) has order three.
The height formula forces every nonzero torsion section to meet
nonidentity components at all four fibres; the component map into any
one \(\mathbf Z/3\) is therefore injective. Thus torsion is exactly
\(\mathbf Z/3\). The quotient preserves transcendental rank, so the
Mordell–Weil rank is zero on the same locus.

The trivial lattice of \(Q\) is \(U\oplus E_6(-1)^2\oplus A_2(-1)^2\).
Its index-three extension is specified in the discriminant group by
\((1,1,1,1)\), whose quadratic coefficients are
\((-4,-4,-2,-2)/3\). In its orthogonal quotient, the representatives
\((0,1,0,1),(0,2,2,0)\) are isotropic and have mutual pairing \(1/3\).
The finite form is that of \(U(3)\). The indefinite uniqueness criterion
[M, Theorem 2.2] applies in rank four and discriminant length two, giving
\(T(Q)=U\oplus U(3)\).

Resolve the degree-two quotient \(f:Q\dashrightarrow Y\). Its integral
graph pushforward maps \(T(Q)(2)\) injectively into \(T(Y)\), since
\(f^*f_*=1+\iota^*=2\) there. The determinant of the source is
\(2^4\cdot9=144\), equal to that of the target, so its index is one.
This proves \(T(Y)=U(2)\oplus U(6)\) with the integral map retained.

## Appendix B. Good reduction and the resolved fibre counts

At \(a=2\) the four singular sections of (1) are disjoint modulo five.
Locally the Weierstrass singularities are étale forms of \(A_2,D_4,E_6\).
Units have the necessary local roots after an étale cover, as two, three
and four are invertible. Blow up the complete relative singular loci.
For \(D_4\) this leaves three étale \(A_1\) centres; for \(E_6\) the
successive remaining types are \(A_5,A_3,A_1\). These invariant operations
descend and resolve the models over \(\mathbf Z_5\). The same construction
works over a parameter open where the four sections remain disjoint.

For \(A_2\), the equation \((y-t)(y+t)=x^3\) is resolved by blowing
up the singular section. For \(D_4\), the first \(t\)-chart is
\(Y^2=t(X^3+1)\); its three remaining \(A_1\) centres are disjoint
and étale. For \(E_6\), the first \(t\)-chart is
\(Y^2=tX^3+t^2\). Completing the square gives \(UV=-X^6/4\),
of type \(A_5\). The next singular-section blowups leave \(A_3\)
and then \(A_1\). The first \(x\)-chart, \(Y^2=x+x^2T^4\), is
already smooth along the exceptional divisor. Blowing up the whole
relative singular centres makes these operations invariant under the
étale descent. At five the \(I_0^*\) outer-component cubic has
one rational root, giving sixteen points on each resolved fibre.
The \(IV\) and \(IV^*\) component splittings are both rational; their
point counts are respectively \(3(5+1)-2=16\) and \(7(5+1)-6=36\).
The two smooth fibres have six points each. These yield (16).
For the Kummer resolution, the two elliptic curves have good reduction
and the degree-three quotient is étale; its two-torsion is étale as well.
Blowing up the sixteen geometric two-torsion points and taking the
involution quotient gives the good smooth Kummer model used in (15).

## References

[GP] A. Garbagnati and M. Penegini, *K3 surfaces with a non-symplectic
automorphism and product-quotient surfaces with cyclic groups*,
[arXiv:1303.1653](https://arxiv.org/abs/1303.1653), §7.1.

[GS] A. Garbagnati and A. Sarti, *Kummer surfaces and K3 surfaces with
\((\mathbf Z/2\mathbf Z)^4\) symplectic action*,
[arXiv:1305.3514](https://arxiv.org/abs/1305.3514), Lemma 2.5.

[Hu] D. Huybrechts, *Lectures on K3 surfaces*,
[author's text](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf),
Corollary 14.3.10.

[M] D. Morrison, *On K3 surfaces with large Picard number*,
Invent. Math. **75** (1984), 105–121,
[author's scan](https://web.math.ucsb.edu/~drm/papers/k3Picard.pdf).

[SS] M. Schütt and T. Shioda, *Elliptic surfaces*,
[arXiv:0907.0298v3](https://arxiv.org/abs/0907.0298v3),
§§4.4–4.5, 7.3–7.4, 11.8.

[R] S. Rybakov, *Finite group subschemes of abelian varieties over finite
fields*, [arXiv:1006.5959v3](https://arxiv.org/abs/1006.5959v3),
Theorem 7.1.


[HNS1] K. Hulek, I. Nieto and G. K. Sankaran, *Heisenberg-invariant
Kummer surfaces*, Proc. Edinburgh Math. Soc. **43** (2000), 425–439,
[arXiv:alg-geom/9712025v2](https://arxiv.org/abs/alg-geom/9712025v2),
Theorem 2.2 and its remarks; §3.

[HNS2] K. Hulek, I. Nieto and G. K. Sankaran, *Degenerations of
(1,3) abelian surfaces and Kummer surfaces*,
[arXiv:alg-geom/9712026v2](https://arxiv.org/abs/alg-geom/9712026v2), §1.

[Hunt] B. Hunt, *A gem of the modular universe*,
[arXiv:alg-geom/9503018v1](https://arxiv.org/abs/alg-geom/9503018v1), §4.3.
The moduli statements are used only with the correction in [HNS1].

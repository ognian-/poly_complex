# Theory278 — native algebraic companions and a mixed arithmetic place

Advisory receiver-local mathematics at baseline
`56c4207159f7116aa81ad7d44ff27d1cbebd8709`. Work began after the fresh
blind halo was frozen with SHA-256
`a766be7896fb3460a22f082cb2c0923525d25e87deeb702987eb22a149f7d3dd`.
`automatic_promotions=0`; only main adjudication admits these results.

## 1. Receiver and necessary inherited inputs

Use the actual algebraic solid category and objects of Theory273–277:

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad \mathcal S=\operatorname{Mod}_{B_\bullet},
\quad E=\operatorname{Rlim}_n\iota(B/t^n),\quad R=E[1/t],
\]
\[
A=\mathbb Z[[t]],\quad C=A[1/t],\quad
Y=\prod_{n\geq0}^{\mathcal S}E,\quad G=Y[1/t],\quad H=\mathsf QG.
\]

The E-local, t-invertible category is N; its actual cellular adjunction is
\(F:D(C)\rightleftarrows\mathcal N:\Gamma_C\), with \(F(C)=R\),
\(\Gamma_CF=1\), \(\mathsf Q=\operatorname{cofib}(F\Gamma_C\to1)\),
and \(\mathcal K=\ker\Gamma_C\). In particular \(\ker\mathsf Q\) is
\(\operatorname{Loc}_{\mathcal N}(R)\), not K. Write

\[
Z_P=\operatorname{cofib}(P(L):G\to G),\qquad W_P=\mathsf QZ_P,
\quad (Lx)_n=x_{n+1}.                                      \tag{1}
\]

Necessary proof inputs, retained with digests in the JSON, are:

* Theory273–274: G is compact in N, H is compact in K; the specified
  sections and Q are exact; a compact Q-acyclic object has perfect C-sections.
* Theory276 and its independent review: genuine native derived Z-cotensors,
  \(Z_{1,b}\simeq\operatorname{RHom}_{\mathbb Z}(\mathbb Z[1/b],E)[1][1/t]\),
  and nonzero rational \(W_{1,b}\) for b>=2. Underlying W depends only on
  the prime support of b by actual completion/CRT maps.
* Theory277 and its independent review: for every nonzero integer P,
  \(Z_P\simeq\operatorname{RHom}_{\mathbb Z}(\mathbb Z[z]/P,E)[1][1/t]\)
  with its original coherent L-action; W_P is rational iff P is primitive.
  The native derived polynomial-equivariant mapping complex is the fiber
  of the difference of the two actions on the underlying mapping complex.

These inputs are used, not ceremonially replayed. No native object is
replaced by its sections. All products and cotensors precede t-localization;
G is not \(\prod R\). Rational scalars mean \(C\otimes_{\mathbb Z}\mathbb Q\),
not all rational formal series. This lane does not construct a geometric
perfectoid receiver, a descent map, or a ComparisonNerve.

## 2. Exactly when the leading denominator is a unit

Let \(P=\sum_{i=0}^d a_i z^i\) have degree d>=1, leading coefficient
\(c=a_d\), and \(b=|c|\geq2\). Call the following the **pure-denominator
condition**, a local hypothesis rather than a classification of primitives:

\[
\text{for every prime }p\mid b,\quad
\overline P\in\mathbb F_p[z]\text{ is a nonzero constant}.       \tag{2}
\]

For every r>=1 this condition is equivalent to b being a unit in
\(D_r=\mathbb Z[z]/P^r\). Indeed if b is a unit then D_r/p=0, and
\(\mathbb F_p[z]/\overline P^r=0\) forces \(\overline P\) to be a
nonzero constant. Conversely write \(P=a_0+pQ_p\), choose integers
\(\alpha_pa_0+\beta_pp=1\), and put

\[
w_p=\beta_p-\alpha_pQ_p,\qquad
v_{p,r}=w_p\sum_{k=0}^{r-1}(\alpha_pP)^k.
\]

Then, as exact integral polynomial identities,

\[
1-pw_p=\alpha_pP,\qquad 1-pv_{p,r}=(\alpha_pP)^r.             \tag{3}
\]

Writing b=product p^{e_p}, the integral polynomial
\(v=\prod_{p\mid b}v_{p,r}^{e_p}\) satisfies
\(1-bv=KP^r\) for an integral polynomial K. Thus b has the specified
inverse v in D_r, not just an inverse after tensoring with Q.

Condition (2) also implies P primitive: a prime dividing every coefficient
would divide b but contradict the nonzero constant reduction. Put N=dr.
Localization and monic division now give actual mutually inverse algebra maps

\[
\boxed{D_r\simeq\mathbb Z[1/b][z]/P^r
\simeq\mathbb Z[1/b]^{\oplus N}\text{ as coefficient modules},} \tag{4}
\]

with basis \(1,z,\ldots,z^{N-1}\). The localized relation is monic after
dividing by c^r. The inverse to localization sends 1/b to v; this proves
that (4) holds before any native realization is invoked.

The same criterion is exact natively: b acts invertibly on Z_P iff (2)
holds. Theory277's prime-reduction formula gives zero precisely for a
nonzero constant reduction, a nonzero \((R/p)^{\deg\overline P}[1]\)
for positive reduced degree, and \(G/p\oplus(G/p)[1]\) for zero reduction.
The latter objects are nonzero by the inherited section calculations.

## 3. Integral resolution comparisons and the native companion

Here are actual maps and homotopies proving (4) in the coefficient resolution,
so there is no section-to-native inference. Let U have two terms Z[z] with
differential P^r; let T have two terms Z[u]^N with differential
\(d_u=1-bu\) in each coordinate. Both occupy degrees -1,0. Set
\(\sigma=c/b\in\{1,-1\}\), \(H=P^r=c^r z^N+H_{<N}\), and

\[
q_u=z^N+\sigma^r u^rH_{<N},\qquad
\rho_u(f)=\operatorname{rem}_{q_u}(f)\in\mathbb Z[u][z]_{<N}.
\]

Monic division defining rho is integral. Define T -> U by

\[
F_0(g)=\sum_{j<N}z^j g_j(v),\qquad F_{-1}=K F_0,              \tag{5}
\]

and U -> T by

\[
(G_0f)_j=[z^j]\rho_u(f),\qquad
(G_{-1}f)_j=[z^j]\rho_u(Hf)/(1-bu).                         \tag{6}
\]

The second division is integral without invoking rational cancellation:

\[
H=c^r q_u+(1-(bu)^r)H_{<N},\quad
G_{-1}f=\left(\sum_{k<r}(bu)^k\right)\rho_u(H_{<N}f).       \tag{7}
\]

Equations (3), (5) and (7) prove both chain identities. On augmentations,
F and G are precisely the inverse basis identifications in (4). Therefore

\[
h(f)=(F_0G_0f-f)/H,\qquad
k(g)_j=(G_0F_0g-g)_j/(1-bu)                                \tag{8}
\]

are integral polynomial maps: each numerator has zero augmentation and lies
in the displayed principal kernel. Multiplying (8) by the differential gives
both degree-zero homotopy identities; injectivity of H and 1-bu and the
chain identities give the degree-minus-one identities. Every free basis
monomial has finite image. Contravariant native cotensor thus gives actual
row-finite product maps and homotopies, preserving common t-poles.

Write \(\widetilde H=H/c^r=z^N+\sum_{j<N}h_jz^j\), and let T_H be the
dual companion with rows \((T_Hx)_j=x_{j+1}\) for j<N-1 and
\((T_Hx)_{N-1}=-\sum_{j<N}h_jx_j\). It is the transpose of multiplication
by z on the printed coefficient basis. Its entries lie in Z[1/b]. Native
cotensor of the coefficient-algebra action, followed by t-localization, gives

\[
\boxed{(Z_{P^r},L)\simeq(Z_{1,b}^{\oplus dr},T_H),\qquad
(W_{P^r},L)\simeq(W_{1,b}^{\oplus dr},T_H).}                 \tag{9}
\]

This is a coherent polynomial-action equivalence. It is supplied by the
coefficient module and its action, not by treating arbitrary chosen homotopies
as an action. The action uses the available 1/b on Z_{1,b}, never on E.
In particular W_{P^r} is nonzero and rational, and its exact rational
annihilator is the ideal (P^r). To prove exactness, the finite rational
companion has minimal polynomial H/c^r; every nonzero entry of a rational
matrix applied to nonzero rational W_{1,b} is a nonzero scalar multiple of
its identity. A polynomial matrix annihilates the native object iff it is
zero. The ordinary section complex is, as a consequence of (9),

\[
\Gamma_CZ_{P^r}\simeq
\left((\mathbb Z_b[[t]]/A)[1/t]\right)^{\oplus dr}[0].       \tag{10}
\]

## 4. Repeated binomials and an irreducible native pilot

For \(p=a-bz^d\), gcd(a,b)=1, b>=2, d>=1, (2) holds. The more informative
coefficient basis is \(\epsilon^jz^i\), j<r, i<d, with
\(\epsilon=p\), \(\epsilon^r=0\), \(bz^d=a-\epsilon\). It is an
actual basis over Z[1/b]: its expansion in 1,z,...,z^{dr-1} is triangular
with invertible diagonal entries (-b)^j. On its native dual coordinates,

\[
(Lx)_{j,i}=x_{j,i+1}\ (i<d-1),\qquad
(Lx)_{j,d-1}=(a x_{j,0}-x_{j+1,0})/b,
\quad x_{r,0}=0.                                           \tag{11}
\]

Consequently p(L) is exactly the shift j -> j+1 in each of the d coordinates;
it has nilpotence index r on nonzero W. The coefficient quotient
D_r -> D_{r-1} and the last epsilon-layer dualize to

\[
W_{p^{r-1}}\longrightarrow W_{p^r}\longrightarrow W_p
\longrightarrow W_{p^{r-1}}[1].                            \tag{12}
\]

This splits underneath the L-action, but not equivariantly for r>=2. An
equivariant section of the last-layer projection must be annihilated by p(L).
Its penultimate layer then forces its last layer to be zero, contradicting
the identity on the nonzero last layer. No indecomposability is needed.

For the irreducible polynomial 1-2z^2, formula (9) at r=1 is

\[
(W_{1-2z^2},L)\simeq
\left(W_{1,2}^{\oplus2},\begin{pmatrix}0&1\\1/2&0\end{pmatrix}\right).
                                                               \tag{13}
\]

The coherent action satisfies L^2=1/2, but has no rational eigenvalue:
T-lambda is invertible for every rational lambda, its determinant being
lambda^2-1/2. This object is not a sum of rational-slope objects equivariantly.
Its underlying sum does not erase the irreducible algebraic action.

## 5. Derived maps for arbitrary pure-denominator companions

Let P,Q satisfy (2), with leading absolute values b,e, respectively. Let
N=r deg P, M=s deg Q, h=deg gcd(P^r,Q^s) in Q[z], and set
\(\mathcal M_{b,e}=\operatorname{RHom}_{\mathcal K}(W_{1,b},W_{1,e})\).
This underlying mapping complex is rational but is not assumed discrete or
known. The native free-action resolution from Theory277 gives

\[
\operatorname{RHom}_{\mathcal K[z]}(W_{P^r},W_{Q^s})
\simeq\operatorname{fib}\bigl(
\mathcal M_{b,e}^{MN}\xrightarrow{T_{Q^s}(-)-(-)T_{P^r}}
\mathcal M_{b,e}^{MN}\bigr).                                \tag{14}
\]

Both rational companion modules are cyclic. The kernel of this scalar
Sylvester matrix is the polynomial-module Hom between Q[z]/P^r and
Q[z]/Q^s, of dimension h: the image of 1 is precisely an element annihilated
by P^r. The matrix is square, so its cokernel also has dimension h. Rational
row/column reductions, tensored with the actual complex M, yield

\[
\boxed{\operatorname{RHom}_{\mathcal K[z]}(W_{P^r},W_{Q^s})
\simeq\mathcal M_{b,e}^{\oplus h}\oplus
\mathcal M_{b,e}^{\oplus h}[-1].}                           \tag{15}
\]

This is a noncanonical additive derived-complex equivalence, not its full
composition algebra. Coprime polynomials give zero maps in every degree.
For a common irreducible factor f with multiplicities r,s, h=deg(f) min(r,s).
For example equal copies of (13) have two unshifted and two shifted copies
of the underlying endomorphism complex; a degree-zero centralizer misses
the shifted terms.

## 6. A mixed-place pilot: nonvanishing is independently proved

Consider \(P_*=2z^2-z+2\). It is primitive and irreducible over Q
(discriminant -15), but modulo 2 it is z, not a nonzero constant. Thus 2
is not a unit in its coefficient algebra, nor on Z_{P_*}. The pure-denominator
constructor must reject it. This does NOT prove W_{P_*}=0, nor does primitivity
alone prove it nonzero. Here a new all-index calculation settles nonvanishing.

There is a unique \(\alpha\in2\mathbb Z_2\) with P_*(alpha)=0. Construct
compatible residues starting at alpha_1=0 mod2: the two lifts modulo 2^{n+1}
differ by 2^n, and P_*'(x)=4x-1 is odd, so exactly one lift is a root.
Their limit is the required alpha. Since alpha=2(1+alpha^2), v_2(alpha)=1.
Irreducibility makes alpha irrational over Q. Define the A-submodule

\[
\mathcal L=2A+(2\alpha-1)A\ \subset\ \mathbb Z_2[[t]].
\]

Then the coefficientwise convergent weighted sum gives the exact sequence
of ordinary A-modules

\[
\boxed{0\to A^{\mathbb N}\xrightarrow{P_*(L)}A^{\mathbb N}
\xrightarrow{\Psi}\mathbb Z_2[[t]]/\mathcal L\to0,
\qquad \Psi(y)=\sum_{n\ge0}\alpha^n y_n\pmod{\mathcal L}.} \tag{16}
\]

**Full exactness proof.** For y_n=2x_n-x_{n+1}+2x_{n+2}, finite telescoping
using 2alpha^2-alpha+2=0 gives, for every N>=1,

\[
\sum_{n<N}\alpha^ny_n
=2x_0+(2\alpha-1)x_1+
2\alpha^{N-1}(x_{N+1}-\alpha x_N).                         \tag{17}
\]

The last term tends coefficientwise to zero: each x-coordinate coefficient
is an integer, irrespective of its archimedean size. Hence the image lies in
the kernel of Psi. If P_*(L)x=0, (17) gives
2x_0+(2alpha-1)x_1=0. Irrationality of alpha applied to each integer coefficient
forces x_0=x_1=0, and the recurrence forces all x_n=0.

Conversely suppose the sum is 2x_0+(2alpha-1)x_1 for some x_0,x_1 in A.
Let \(B_n=\sum_{k\ge0}\alpha^ky_{n+k}\). Inductively suppose
B_n=2x_n+(2alpha-1)x_{n+1}. Since B_n-y_n=alpha B_{n+1}, reduction modulo2
gives y_n=-x_{n+1} mod2 coefficientwise. Thus

\[
x_{n+2}=(y_n+x_{n+1}-2x_n)/2\in A.
\]

Substitution and alpha(2alpha-1)=-2 give
B_n-y_n=alpha(2x_{n+1}+(2alpha-1)x_{n+2}); canceling alpha proves the
next induction step. This constructs every integral coordinate, not merely
a finite prefix. For surjectivity, any beta in Z_2 has an alpha-adic digit
expansion: choose y_n in {0,1} congruent to beta_n mod2 and set
beta_{n+1}=(beta_n-y_n)/alpha in Z_2. Group these expansions independently
for each t-coefficient. Multiplication by A is legitimate because each
formal-series coefficient involves only finitely many sums. This proves (16).

Exact sections and t-localization therefore give

\[
\Gamma_CZ_{P_*}=\left(\mathbb Z_2[[t]]/\mathcal L\right)[1/t][0].
                                                               \tag{18}
\]

For any k choose constants gamma_1,...,gamma_k in Z_2 such that
1,alpha,gamma_1,...,gamma_k are Q-linearly independent in Q_2. This is possible
because Q_2 is uncountable and a finite Q-span is countable. Their quotient
classes in (18) generate C^k: clear a common t-pole in a C-relation and
compare coefficients, using the independence from 1 and alpha. The sections
thus have infinite rank. The already constructed Z_{P_*} is compact in N;
if W_{P_*}=0 its sections would be perfect, a contradiction. Consequently

\[
\boxed{W_{2z^2-z+2}\ne0\text{ and is rational}.}             \tag{19}
\]

Rationality uses the separately proved primitive-content criterion. Its exact
Q[z]-annihilator is (P_*): the coherent quotient action exists by native
cotensor, and every nonzero element of the field Q[z]/P_* acts invertibly
on the nonzero rational object. Equation (18) itself is not a native
identification. Section 8 supplies a separate native coefficient comparison;
the all-index proof is retained as an independent alternate proof route.

## 7. An actual compatible 2-adic native probe

Let alpha_n be the root modulo 2^n constructed above. In (Z/2^n)[z],

\[
P_*=(z-\alpha_n)(2z+2\alpha_n-1).                           \tag{20}
\]

The second factor is a polynomial unit: with c_n=2alpha_n-1 odd, its inverse
is \(c_n^{-1}\sum_{j=0}^{n-1}(-2c_n^{-1}z)^j\). These are actual finite
polynomial identities. Hence the coefficient quotient is Z/2^n, with z acting
as alpha_n. Equivalently on the actual product of E/2^n the second factor
in (20) is an equivalence with this finite-coordinate inverse; L-alpha_n
has native fiber E/2^n, given by x_k=alpha_n^k x_0. Therefore

\[
(Z_{P_*}/2^n,L)\simeq((R/2^n)[1],\alpha_n).                \tag{21}
\]

The coefficient quotient maps and alpha_n are compatible with reduction,
so these are a compatible native diagram, not unrelated isomorphic section
groups. Taking its limit **inside N, after t-localization has already occurred**
defines and identifies the completion probe

\[
\boxed{\Lambda_2^{\mathcal N}Z_{P_*}\simeq
(\Lambda_2^{\mathcal N}R)[1],\qquad L=\alpha.}              \tag{22}
\]

The alpha-action means the compatible residue actions, not an assumed Z_2
action on the original R. This completion is nonzero: the right adjoint
Gamma_C preserves limits, and the compatible constants 1 give a nonzero
class in \(\lim_n C/2^n\) projecting to 1 modulo2. Meanwhile
\(\Lambda_2^{\mathcal N}W_{P_*}=0\) termwise because W_{P_*} is rational.
Neither Q nor t-localization has been commuted with this infinite limit.
This keeps the integral finite-place branch separate from the invisible
rational branch. The other algebraic root is alpha^{-1}=1/2-alpha, of
valuation -1. Section 8 identifies this negative-valuation action after Q
by actual coefficient maps; it does not split the original Z_{P_*} into
two native place objects.

## 8. Actual Prüfer comparison and a selected Q_2 action

The following strengthens the mixed pilot beyond its ordinary sections.
Let D=Z[z]/P_*, put omega=2z in D, and let O=Z[omega]. The equation
omega^2-omega+4=0 shows that O is free on 1,omega. (It is unnecessary to
identify O with a maximal order.) Write D_n=span_Z(1,z,...,z^n), n>=1.
There is an explicit exact coefficient sequence

\[
\boxed{0\longrightarrow O\longrightarrow D
\xrightarrow{\ f(z)\mapsto f(\beta)\bmod\mathbb Z_2\ }
\mathbb Q_2/\mathbb Z_2\longrightarrow0,
\qquad \beta=\alpha^{-1}=1/2-\alpha.}                      \tag{23}
\]

Here is a proof of both exactness and surjectivity, not a rank guess.
P_* is primitive, so Gauss divisibility embeds D into Q[z]/P_*; in
particular D has no integer torsion. The quotient D_n/O has generators
z,...,z^n and the n relations

\[
2z=0,\qquad 2z^j-z^{j-1}+2z^{j-2}=0\quad(2\leq j\leq n), \tag{24}
\]

where z^0 is zero in this additive quotient. There are no further relations:
a polynomial of degree at most n which equals an element of O in D differs
from that element by an integral multiple of P_*; its multiplier has degree
at most n-2. These multiples and 2z give precisely (24). The relation matrix
is triangular with diagonal 2, hence the quotient has order 2^n. Modulo2
its relations kill z,...,z^{n-1} and leave z^n, so this finite abelian
2-group is cyclic. This last assertion can also be proved by Smith reduction;
the mod-2 generator count is one and its total order is 2^n.

Evaluation at beta sends O into Z_2, because 2beta=1-2alpha is integral.
It sends D_n into 2^{-n}Z_2, and the class of beta^n has additive order
exactly 2^n modulo Z_2 since v_2(beta)=-1. Thus the induced map
D_n/O -> 2^{-n}Z_2/Z_2 is an isomorphism between groups of order 2^n.
The maps respect inclusions. Taking their filtered union proves (23).
All these are actual ordinary coefficient maps, with an explicitly identified
kernel, before applying any native functor.

Put T_2=Q_2/Z_2. Inclusion of dyadic rationals induces an actual isomorphism
Z[1/2]/Z -> T_2: every finite 2-adic residue has a dyadic representative,
and a dyadic rational integral in Z_2 is an integer. Define

\[
V_2=\operatorname{RHom}_{\mathbb Z}(T_2,E)[1][1/t].
\]

Contravariant native cotensor of (23) and of
0 -> Z -> Z[1/2] -> T_2 -> 0 gives actual triangles

\[
V_2\longrightarrow Z_{P_*}\longrightarrow R^{\oplus2}[1],
\qquad
V_2\longrightarrow Z_{1,2}\longrightarrow R[1].            \tag{25}
\]

These maps are coefficient-induced maps, not maps manufactured from (18).
Their finite R-cellular third terms vanish after Q. Thus they give the
specified native comparison span

\[
\boxed{W_{P_*}\ \xleftarrow{\sim}\ \mathsf QV_2
\ \xrightarrow{\sim}\ W_{1,2}.}                            \tag{26}
\]

This independently proves nonvanishing and identifies the mixed object's
underlying native type. It does not preserve the original rational L=1/2
action on the right.

In fact the retained action is stronger and explicit. The ordinary Prüfer
module T_2 carries a genuine Z_2-module structure. Cotensor therefore gives
Q V_2 a coherent Z_2-action. Since it is rational by (26), this extends
uniquely to a Q_2=Z_2[1/2] action. Transport across the right equivalence
in (26) equips the underlying W_{1,2} with this specified arithmetic field
action. This is NOT an assertion that every native object has Q_2 scalars.
The construction also works for any prime p, using
T_p=Q_p/Z_p and 0 -> Z -> Z[1/p] -> T_p -> 0, equipping W_{1,p} with
a specified Q_p action. It commutes with the inherited C-action; the
resulting ordinary ring is C tensor_Z Q_p, not all Q_p[[t]][1/t].

Although multiplication by z does not preserve O, multiplication by omega=2z
does preserve it. Sequence (23) is therefore genuinely Z[omega]-linear, and
omega acts on T_2 by theta=2beta=1-2alpha. The first equivalence in (26)
retains that coherent omega-action. After Q, 2 is invertible, so z=omega/2
on both ends. Consequently the full coherent statement is

\[
\boxed{(W_{2z^2-z+2},L)\simeq(W_{1,2},\beta),}
                                                               \tag{27}
\]

where beta acts through the newly specified Q_2-action, not through a
rational scalar and not through the right-hand object's original L-action.
This is a native selection of the negative-valuation arithmetic root. The
positive-valuation root alpha occurs in the native completion probe (22).
These two statements coexist without commuting Q with completion or claiming
an integral direct-sum decomposition of Z_{P_*}.

As a sharp action hostile, the objects in (26) are nonzero and equivalent
underneath their original actions but have no derived equivariant maps in
either direction when W_{1,2} retains L=1/2: P_*(1/2)=2 is an invertible
rational scalar. The coherent central polynomial action forces that scalar
to annihilate the equivariant mapping complex, hence the entire complex
vanishes. No underlying orthogonality is claimed.

## 9. Hostiles, companions, provenance and residuals

* Primitive is not pure-denominator: P_* is the explicit rejected input,
  now with positive nonvanishing evidence and a surviving integral 2-adic probe.
* Primitive is not nonzero: monic P gives finite R-cellular Z_P and W_P=0.
  Content two, for example 2-4z^2, instead gives nonrational W by Theory277.
* Unit-leading b=1 is excluded from (9)'s nonzero family. Positive r and degree
  are mandatory; approximate coefficients, bad multiplicities and mixed
  reductions are rejected by the pure-denominator helper.
* Underlying sums are not coherent scalar slopes; (13), (11) and nonsplitting
  (12) preserve precisely the algebraic and nilpotent action data.
* A finite prefix or finite root-lift check does not prove (16), an infinite
  limit, native equivalence, or nonvanishing. The all-index proofs above do.
* Integer polynomial coefficients do not cover t-dependent 1-2tL, which is
  already invertible by Theory275. Common t-poles are never discarded.

`apoly/theory278_solid.py` and its tests check exact integral unit witnesses,
both chain maps and both degrees of their homotopies, binomial block actions,
Sylvester ranks against polynomial gcd degrees, compatible root lifts,
finite telescoping, integral recurrence reconstruction, the finite
2-adic unit-factor inverse, and the finite Prüfer lattice presentations.
They do not evaluate a solid category, solve
arbitrary formal series, prove the infinite statements, or constitute Lean
verification. Generated companions are one mathematical family.

No external source or corpus mirror was read or changed by this lane; these
are receiver-local derivations from the pinned reviewed prerequisites. The
Prüfer-lattice route was proposed by main after the section-quotient proof
and independently completed here; its first origin is retained rather than
attributed to a search or source mechanism. Main
owns fresh corpus, halo, trajectory-policy, independent review and authority
integration. All standing hard obligations and the fixed-E product exchange
remain unchanged. The new successor frontier is native classification of
mixed arithmetic-place coefficient algebras beyond the one pilot, their
underlying objects and full composition algebras, repeated mixed factors,
t-dependent recurrences, and an actual geometric/perfectoid receiver map.
No broad primitive-polynomial nonvanishing theorem or general arithmetic-place
decomposition has been proved.

# Theory277 — native arithmetic jets, primitive content and derived maps

Advisory receiver-local mathematics at baseline
`c94227d06f53c51fafcf741b5cd1ff0f49ddc5b5`. New mathematics began only after
the fresh blind halo was frozen (SHA256
`75c716f10afdd733890e4ac7e6202dbeea726e936997191af22b6a8b40a5103e`).
`automatic_promotions = 0`; main adjudication alone admits claims.

## 1. Native receiver and inherited proof inputs

Retain the actual solid constructions, not discrete section substitutes:

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad \mathcal S=\operatorname{Mod}_{B_\bullet},
\quad E=\operatorname{Rlim}_n\iota(B/t^n),\quad R=E[1/t],
\]
\[
A=\mathbb Z[[t]],\ C=A[1/t],\quad
Y=\prod_{n\ge0}^{\mathcal S}E,\quad G=Y[1/t],\quad H=\mathsf QG.
\]

The E-local, t-invertible native category is N. The actual cellular
adjunction is \(F:D(C)\rightleftarrows\mathcal N:\Gamma_C\), with
\(F(C)=R\), \(\Gamma_CF=1\),
\(\mathsf Q=\operatorname{cofib}(F\Gamma_C\to1)\), and
\(\mathcal K=\ker\Gamma_C\). In particular
\(\ker\mathsf Q=\operatorname{Loc}_{\mathcal N}(R)\), not K.

Theory273 supplies compact G in N, compact H in K, exact Gamma_C and Q,
and \(\Gamma_CG=(A^{\mathbb N})[1/t][0]\). Theory274 Section 2 supplies:
a compact Q-acyclic object in N is finite R-cellular, hence has perfect
sections. Theory275 Sections 1–3 supply coherent scalars, the native
left shift \((Lx)_n=x_{n+1}\), and finite-coordinate recurrence
splittings. Theory276 and its independent review supply the genuine
derived Z-cotensor construction and, for coprime a,b with b>=2,

\[
Z_{a,b}=\operatorname{cofib}(a-bL:G\to G),\quad
W_{a,b}=\mathsf QZ_{a,b}\ne0,
\]
\[
Z_{a,b}\simeq\operatorname{RHom}_{\mathbb Z}
(\mathbb Z[1/b],E)[1][1/t],\qquad
W_{a,b}\text{ is rational.}                 \tag{1}
\]

Every RHom_Z into E below is the **native cotensor**, evaluated on a
free coefficient resolution using actual solid products. Coherent
endomorphism objects mean modules for the polynomial algebra in the
native algebraic category. All equivalences carrying actions specify
those actions. No infinite product or inverse limit is exchanged with
t-localization. Compactness of H or W in N is not asserted.

For any nonzero \(P\in\mathbb Z[z]\), set

\[
Z_P=\operatorname{cofib}(P(L):G\to G),\qquad W_P=\mathsf QZ_P.
\tag{2}
\]

These are compact in N and K respectively. The scope is repeated and
split integer factors, their actual coherent actions and derived maps,
plus an exact rationality criterion for all integer polynomials. It is
not a classification of arbitrary operators or geometric perfectoid
objects.

## 2. Repeated factors: an integral nilpotent inverse and actual resolutions

Fix \(p=a-bz\), integers b>=2, gcd(a,b)=1, and r>=1. Choose integers
\(\alpha a+\beta b=1\), and put

\[
u(z)=\alpha z+\beta,\qquad
v(z)=u(z)\sum_{k=0}^{r-1}(\alpha p(z))^k.
\]

The following is an identity in Z[z], not merely modulo p:

\[
1-bv=(\alpha p)^r.                         \tag{3}
\]

Therefore b is invertible modulo p^r. Sending epsilon to p gives the
explicit algebra isomorphism

\[
\boxed{\quad D_r:=\mathbb Z[z]/p^r
 \simeq\mathbb Z[1/b][\epsilon]/\epsilon^r,\qquad
 z=(a-\epsilon)/b.\quad}                    \tag{4}
\]

Indeed the inverse of b on the left is v, so one map sends epsilon to
p and 1/b to v. The reverse sends z to (a-epsilon)/b; it kills p^r.
Both composites fix their displayed generators. As a Z[1/b]-module D_r
has the actual basis \(1,\epsilon,\ldots,\epsilon^{r-1}\).

Unit lifting across a nilpotent ideal is also the general statement in
[Stacks Project, Lemma 10.32.4](https://stacks.math.columbia.edu/tag/0AMG).
Here (3) proves the needed special case directly; that source does not
prove the native statements that follow.

**Explicit resolution comparison.** Let P be the free Z-resolution with
terms Z[z] and differential p^r, and let T have terms Z[u]^r with
differential d=1-bu on each summand. Both are in degrees -1,0; their
augmentations resolve D_r and Z[1/b]^r. Define maps T -> P by

\[
F_0(g_0,\ldots,g_{r-1})=\sum_{j<r}p^j g_j(v),\qquad
F_{-1}=\alpha^r F_0.                       \tag{5}
\]

Equation (3) gives \(F_0d=p^rF_{-1}\). For P -> T, define

\[
(G_0f)_j=[\epsilon^j]f((a-\epsilon)u)\pmod{\epsilon^r},
\qquad (G_{-1}f)_j=(G_0(p^rf))_j/d.       \tag{6}
\]

The division is integral: substituting z=(a-epsilon)u gives
\(p=a d+bu\epsilon\). Every term with epsilon degree j<r in
\((a d+bu\epsilon)^r f((a-\epsilon)u)\) contains d. Thus (6) is a
literal integral polynomial map and \(dG_{-1}=G_0p^r\).

The augmentations of (5)–(6) are the inverse basis maps in (4). Hence
the following homotopies are well-defined integral polynomial maps:

\[
h(f)=(F_0G_0f-f)/p^r,\qquad
k(g)_j=(G_0F_0g-g)_j/d.                    \tag{7}
\]

Divisibility follows from their zero images under the respective
augmentations. Multiplying (7) by the differential gives the degree-zero
homotopy identities; the degree-minus-one identities follow by the chain
identities and injectivity of p^r and d. Every input basis monomial maps
to finitely many integral monomials. Contravariant native cotensor
therefore gives actual row-finite product maps and actual homotopies,
not maps reconstructed from section groups. They preserve common
t-poles and may subsequently be t-localized.

## 3. Native dual Jordan jets and a nonsplit coherent filtration

Multiplication by P is injective on Z[z]. Applying native cotensor to
its two-term free resolution gives, with its coherent z-action,

\[
Z_P\simeq\operatorname{RHom}_{\mathbb Z}
(\mathbb Z[z]/P,E)[1][1/t].                 \tag{8}
\]

The transpose of multiplication by z on the resolution is exactly L.
In (4) let J_r denote the matrix sending
\((x_0,\ldots,x_{r-1})\) to \((x_1,\ldots,x_{r-1},0)\). It is the
transpose, on the cotensor, of multiplication by epsilon on the printed
basis. Equations (4)–(8) prove native equivalences **with coherent action**

\[
\boxed{(Z_{p^r},L)\simeq
 (Z_{a,b}^{\oplus r},(aI-J_r)/b),\qquad
(W_{p^r},L)\simeq
 (W_{a,b}^{\oplus r},(aI-J_r)/b).}          \tag{9}
\]

The right-hand Z_ab carries the supplied 1/b-action from (1), so no
illegal scalar division occurs. Finite sums commute with every exact
functor used here. The underlying W is nonzero and rational by (1).
In particular

\[
p(L)^r=0,\qquad p(L)^{r-1}\ne0
\quad\text{on }W_{p^r}.                    \tag{10}
\]

For the second assertion, include the last W_ab summand and project
onto the first: the resulting composite with J_r^(r-1) is its nonzero
identity. For r=1 this says the object is nonzero. Exact nilpotence
distinguishes the coherent jets of unequal length even if an underlying
stable-category coincidence between some finite sums were to occur.
No indecomposability of W_ab is presumed or concluded.

The quotient D_r -> D_(r-1) induces the native inclusion of the first
r-1 coordinates, and multiplication by epsilon^(r-1) identifies the
remaining coefficient submodule with Z[1/b]. Dualizing gives

\[
W_{p^{r-1}}\longrightarrow W_{p^r}\longrightarrow W_p
\longrightarrow W_{p^{r-1}}[1].            \tag{11}
\]

This triangle splits after forgetting L, but **does not split
equivariantly when r>=2**. An equivariant section s of the last-coordinate
projection would have J_r s=0, since p acts as zero on W_p. Its
(r-2)nd component would then force the last component of s to be zero,
contradicting that it is the identity. This uses only the underlying
homotopy class required of every coherent map. It proves a genuine
nonzero extension, not a label attached to an underlying direct sum.

The ordinary section complex, as a consequence rather than a native
replacement, is
\(\Gamma_CZ_{p^r}=((\mathbb Z_b[[t]]/A)[1/t])^{\oplus r}[0]\), with
the dual Jordan action (9). The coherent nilpotent information is not
lost by the underlying module isomorphism.

## 4. Content exactly decides rationality for every integer polynomial

Write c(P)>0 for the gcd of all coefficients of a nonzero P. Call P
primitive when c(P)=1. No factorization hypothesis is needed here.

**Theorem.** For every prime ell, let d_ell be the degree of the reduced
polynomial \(\overline P\in\mathbb F_\ell[z]\) when it is nonzero.
Then there are native underlying equivalences

\[
Z_P/\ell\simeq
\begin{cases}
(R/\ell)^{\oplus d_\ell}[1],&\overline P\ne0,\\
G/\ell\oplus(G/\ell)[1],&\overline P=0.
\end{cases}                               \tag{12}
\]

Consequently

\[
\boxed{\quad W_P\text{ is rational}\quad\Longleftrightarrow\quad
c(P)=1.\quad}                             \tag{13}
\]

**Native reduction proof.** Finite exact constructions commute with
products in a stable category. Thus Y/ell is the actual product of
E/ell, with its genuine F_ell-action. If the reduced polynomial is
nonzero, divide by its nonzero leading coefficient in F_ell and solve
the monic degree-d_ell recurrence from its d_ell initial coordinates
and forcing. Each output coordinate uses only finitely many inputs.
This constructs a native product equivalence, with fiber
(E/ell)^d_ell. Localize t only afterward to obtain the first line of
(12). Degree zero gives zero cofiber. If P reduces to zero, its actual
reduced map is zero, giving the second line. Q kills every first-line
object, including all its shifts, since it is finite R-cellular.

We need a nonzero native obstruction in the second line for **every**
prime, not just the scalar-2 example inherited from Theory275. Put
\(k_\ell=C/\ell=\mathbb F_\ell((t))\). Exact sections give

\[
\Gamma_C(G/\ell)=
((\mathbb F_\ell[[t]])^{\mathbb N})[1/t][0]=M_\ell[0].
\]

This k_ell-vector space has arbitrarily large independent families of
standard coordinate vectors. If H/ell=Q(G/ell) vanished, compactness
of G/ell and the finite-cell criterion would make M_ell perfect over C.
Its derived tensor with k_ell would then have finite-dimensional
cohomology. But H^0 of that tensor is M_ell itself (ordinary tensor is
H^0 for modules in degree zero), a contradiction. Therefore

\[
H/\ell\ne0\quad\text{for every prime ell}.               \tag{14}
\]

If ell divides c(P), (12) and exact Q give the nonzero object
\(W_P/\ell=H/\ell\oplus(H/\ell)[1]\). If c(P)=1, the first line
applies for every prime, so every integer acts invertibly on W_P; its
ordinary derived rationalization unit is an equivalence. Conversely a
rational W_P has zero reduction at every prime, excluding c(P)>1.
This proves (13). Rationality does not imply nonvanishing: monic P
has W_P=0, including primitive constants +1 and -1. The permitted central
rational scalars are C tensor_Z Q, not the larger ring Q[[t]][1/t]. No
classification for general
primitive irreducible P is inferred.

## 5. The entire derived equivariant mapping complex

Let V be our native algebraic category (N or K), and write
\(\operatorname{RHom}_{V[z]}\) for coherent polynomial-equivariant
maps. For any two coherent endomorphism objects (X,T),(Y,S), the
**derived** mapping complex is

\[
\operatorname{RHom}_{V[z]}((X,T),(Y,S))\simeq
\operatorname{fib}\left(
\operatorname{RHom}_{V}(X,Y)
 \xrightarrow{\ S\circ(-)-(-)\circ T\ }
\operatorname{RHom}_{V}(X,Y)\right).         \tag{15}
\]

Here V[z] means the ordinary polynomial-algebra module construction
on V; the C-action is inherited. It does not mean only the centralizer
in its homotopy category.

**Actual free-resolution proof of (15).** Let Free(X)=directsum_(n>=0)X
with z shifting the summands forward. There is an augmented two-term
free polynomial-module resolution of (X,T), with map on the nth
summand \(i_nx\mapsto i_{n+1}x-i_nTx\), and augmentation
\(i_nx\mapsto T^nx\). Its underlying split resolution is valid on
complexes: subtraction of the last nonzero coefficient recursively
solves its kernel, with finite sums on every element. The corresponding
contracting formulas use only finitely many maps on each coproduct
summand, so they are valid in V, not just for modules of sections.
Equivalently these are the two-term relative resolution for the free
algebra on one generator. Free-forgetful adjunction and applying native
RHom turn this cofiber resolution into (15), with the displayed sign.

Apply (15) to the jets (9). The underlying mapping complex is the
r-by-s finite matrix object built from
\(M_{ij}=\operatorname{RHom}_{\mathcal K}(W_{a_i,b_i},W_{a_j,b_j})\).
It is rational because its target is rational. The differential is
\(\delta I+D\), where \(\delta=a_j/b_j-a_i/b_i\) and

\[
D(f)=b_i^{-1}fJ_r-b_j^{-1}J_sf,\qquad D^{r+s-1}=0.        \tag{16}
\]

Left and right multiplication commute, so the nilpotence bound follows
by the binomial formula: each term of total degree r+s-1 exceeds at
least one bound. If delta is nonzero, a literal finite inverse is

\[
(\delta I+D)^{-1}
=\delta^{-1}\sum_{k=0}^{r+s-2}(-D/\delta)^k.             \tag{17}
\]

Thus all derived equivariant maps between jets at distinct rational
slopes vanish, in every degree. This proof does not assert that their
underlying mapping complexes vanish.

At an equal reduced slope a/b, write W=W_ab, M=RHom_K(W,W),
and m=min(r,s). The rational matrix f -> J_s f-f J_r has kernel and
cokernel dimensions m: its kernel is
Hom_(Q[x])(Q[x]/x^r,Q[x]/x^s), determined by an image of 1 annihilated
by x^r, a space of dimension m. Its domain and codomain both have
dimension rs. Independent rational basis changes put this finite map
into rank-normal form. Tensoring those **scalar** basis changes with M
in (15) gives a noncanonical equivalence of complexes

\[
\boxed{\quad
\operatorname{RHom}_{\mathcal K[z]}(W_{p^r},W_{p^s})
 \simeq M^{\oplus m}\oplus M^{\oplus m}[-1].\quad}       \tag{18}
\]

This is an additive derived-complex statement, not a calculation of
the full composition algebra or an assertion that M is discrete. For
r=s=1 the second summand M[-1] is already present. A naive centralizer
would miss that extension term. Its identity class supplies a nonzero
degree-one class from H^0(M); independently (11) gives concrete native
extensions. No ordinary matrix count replaces the mapping spectrum.

## 6. Split factors: native filtration first, rational CRT second

Let \(P=\prod_{i=1}^k(a_i-b_i z)^{r_i}\), with b_i>=2,
gcd(a_i,b_i)=1, distinct rational slopes, and positive r_i. A product
of primitive polynomials is primitive: modulo any prime the product
of their nonzero reductions in F_ell[z] is nonzero. Hence (13) applies.

For any two nonzero factors f,g, the actual composable native maps
f(L),g(L) give the coherent cofiber triangle

\[
Z_f\longrightarrow Z_{fg}\longrightarrow Z_g
\longrightarrow Z_f[1].                  \tag{19}
\]

Iterating supplies a native factor filtration, and applying Q supplies
its invisible filtration. Each stratum at a distinct slope is a jet
from (9). By (17), maps in all degrees between disjoint slope strata
vanish. In particular each connecting map is zero, and the space of
compatible splittings is contractible: its ambiguity is the same zero
mapping space. Induction therefore gives the coherent equivalence

\[
\boxed{(W_P,L)\simeq
\bigoplus_i(W_{a_i,b_i}^{\oplus r_i},(a_iI-J_{r_i})/b_i).}\tag{20}
\]

Equivalently rational polynomial CRT gives the spectral projectors:
the ideals (p_i^r_i) in Q[z] are pairwise comaximal, and P acts
coherently as zero by (8). Q preserves that action and the object is
rational by (13), so the CRT idempotents split in K. The native
filtration (19) identifies their factors with the specified jets;
CRT alone would not have supplied those native identifications.

The exact annihilator ideal of the coherent Q[z]-action on W_P is
generated by \(\prod_i(z-a_i/b_i)^{r_i}\). To see minimality, on a
single jet the first nonzero coefficient of a polynomial in J yields
a nonzero scalar multiple of an identity under a suitable coordinate
inclusion/projection. Equivalently J^k times a polynomial in J with
invertible constant coefficient is nonzero for k<r. Apply this on
each summand of (20). Thus the action remembers **each** slope and
its multiplicity, without claiming an underlying-object classification.

Integer-root factors b_i=1 can additionally be inserted: their monic
cofibers are finite R-cellular and their W strata vanish. They are
absent from the invisible annihilator polynomial. Formula (20) and
nonvanishing of the remaining strata do not depend on them.

## 7. Hostiles, provenance, finite companions and remaining debt

* **Integral CRT really fails equivariantly before Q.** Take
  p=1-2z and q=4-3z. Modulo 5 they have the same root 3 and q=4p.
  Hence Z_(pq)/5 has a repeated-root length-two shift block on
  (R/5)^2[1], whereas (Z_p directsum Z_q)/5 has the scalar shift 3.
  The nilpotent L-3 is nonzero in the first object and zero in the
  second, so an L-equivariant equivalence before Q is impossible.
  This can be seen without a section replacement: homogeneous
  sequences x_n=3^n(u+n v) in the actual product of E/5 give the
  native recurrence kernel; L-3 sends (u,v) to (3v,0). R/5 is
  nonzero since its supplied sections are F_5((t)). Rationalization
  after Q removes exactly this obstruction; (20) is not integral CRT.
* **Multiplicity is not semisimplicity.** For r>=2, (10) and (11)
  exclude replacing the L-action by r scalar copies at a/b.
* **Noncoprime coefficients.** (2-4z)^r has content 2^r, so its
  invisible mod-2 cofiber is H/2 directsum (H/2)[1], not rational.
* **Unit-leading factors.** b=1 gives Z_(a-z)^r=R^r[1] and W=0;
  the b>=2 nonvanishing and exact-nilpotence claims cannot be retained.
* **Derived maps versus centralizers.** Even at r=s=1, (18) has the
  additional shifted M. No assertion that degree-zero centralizers
  exhaust equivariant derived maps is made.
* **Finite-prefix and coefficient guards.** A finite sequence cannot
  establish any native limit, infinite-rank argument, or all-index
  recurrence. Integer polynomials do not include t-dependent
  coefficients such as 1-2tL, already invertible by Theory275.
  G is not product_N R; common poles remain mandatory.

The companion `apoly/theory277_solid.py` checks exact integral chain
maps and both homotopies in (5)–(7), nilpotent inverse (3), rational
Jordan identities, Sylvester nilpotence/inverse/rank, split CRT
idempotents, and coefficient-sensitive finite prime recurrences. Its
tests reject noncoprime pairs, b=1 for the nonzero-jet constructor,
nonpositive multiplicities, approximate input and composite prime
labels. All generated receipts belong to one mathematical family;
they do not execute solid categories or prove the infinite statements.

Necessary reviewed local prerequisites and their digests are pinned
in the JSON. The one external primary-source check is Stacks tag 0AMG,
accessed 2026-09-26, only for its nilpotent-unit lemma. Equations
(3)–(20) are receiver-local derivations, not claimed quotations. No
corpus mirror was read or changed by this lane; the main campaign owns
the fresh read-only corpus, benchmark and trajectory-policy lanes.

The new frontier is primitive nonsplit higher-degree integer factors,
their arithmetic coefficient algebras and actual nonvanishing; the
content criterion alone does not solve that. Also open are the native
endomorphism/composition algebra of W_ab, possible underlying
prime-support equivalences, t-dependent classification, and a specified
geometric/perfectoid receiver with effective descent. No standing
global benchmark, ComparisonNerve, or descent obligation is discharged;
the inherited E-product exchange remains unchanged.

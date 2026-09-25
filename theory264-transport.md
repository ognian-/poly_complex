# Theory264 — higher coherence of completed filtered transfer

Baseline at construction-lane entry:
`fd165178f92bef25e3849008eeae6318cf1cdd87`.
This extends the proved Theory263 complete-module construction. Its primitives
and the same construction-role author are reused; this is not a fresh blind
benchmark pass. The parent owns independent adjudication, campaign lanes,
publication and integration. No atlas, grammar, work record or commit is made
by this module. `automatic_promotions = 0`.

## 1. Carriers, hypotheses, and two distinct convergence mechanisms

Use the precise hypotheses of [Theory263 transport](theory263-transport.md),
Sections 1–4: finite free graded modules over R=Q[[t]] at countably many
stages, supplied normalized contractions, and uniformly positive t-order
perturbations. The product has the **uniform t-adic filtration**, not a
finite-prefix tower topology. The initial and transferred H differentials
may both be nonzero. The perturbed product contraction is denoted

\[
 (C,D)\underset I{\stackrel P{\rightleftarrows}}(H,Q),\qquad
 PI=1,\quad DI=IQ,\quad PD=QP,\quad
 1-IP=DK+KD,\quad KI=PK=K^2=0.                     \tag{1}
\]

All operators below preserve filtration, with their displayed cochain
degrees. They may be nonstationary shifted operators assembled from stage
maps. They need not commute with I, P or K. The executor is narrower:
stationary input polynomials in Q[t], evaluated exactly modulo t^A, with an
untruncated shift variable z. A product of two bonds has shift z², not z.

For any degree-zero chain operator F, write R_F for the two-column complex
with differential

\[
 D_F=\begin{pmatrix}D&0\\1-F&-D\end{pmatrix}.
\]

The transferred differential Q_F and normalized I_F,P_F,K_F are exactly
Theory263's corrected formulas, including the lower-left term −KFK in K_F.
No formula discards that term. There are two independent mechanisms:

1. The initial filtered HPL inverses converge because successive terms gain
   t-order uniformly. Completeness and separatedness are necessary here.
2. Lower-left column maps multiply to zero. Cone shears and their inverses
   use this algebraic nilpotence; supplied homotopies can have nonzero
   constant term. No t-gain is attributed to this second mechanism.

The first bond retains its supplied unperturbed bond F⁰; the additional
bonds F_j use their unperturbed reductions F_j(0). These differences have
positive t-order, so Theory263's strict two-route equality applies
separately at every vertex. Thus all five chosen SDR data agree
between stage-first and Roos-first transfer, not only their derived images.

## 2. Conventions and local comparison, including projection

For a homogeneous map a of degree r define
\(\partial a=d_{\rm target}a-(-1)^r a d_{\rm source}\).
Let b(a) denote the lower-left block matrix with a as its sole nonzero block.
Its total degree is one more than the stage degree of a. Direct block
multiplication gives, for any endpoint bonds,

\[
 \partial b(a)=-b(\partial a).                       \tag{2}
\]

The endpoint lower-left terms do not occur in (2), since products of two
lower-left blocks vanish. This fixes every following sign.

Suppose G−F=DS+SD with |S|=−1. Put

\[
 L_S=1-b(S),\quad l_S=1-b(PSI),\quad
 T_S=b(KSI),\quad U_S=-b(PSK).                       \tag{3}
\]

Then L_S:R_F→R_G and l_S:R_{PFI}→R_{PGI} are chain isomorphisms, with
inverses L_{−S},l_{−S}, and

\[
 P_G L_S I_F=l_S,\qquad
 L_S I_F-I_Gl_S=\partial T_S,\qquad
 P_G L_S-l_S P_F=\partial U_S.                       \tag{4}
\]

The first two identities extend Theory263's inclusion comparison; the last
supplies the projection comparison as well. For example its lower-left
residual is

\[
 P(G-F)K-PS(1-IP)=QPSK-PSKD
   =\partial\bigl(-b(PSK)\bigr)_{21}.
\]

This proof does not assume Q=0 or naturality of the contraction with F.

## 3. Strict vertical pasting and an independently supplied triangle

Let S:F→G and T:G→J be supplied degree −1 homotopies. Strictly,

\[
 L_TL_S=L_{S+T},\qquad l_Tl_S=l_{S+T},
\]
\[
 L_TT_S+T_Tl_S=T_{S+T},\qquad
 U_TL_S+l_TU_S=U_{S+T}.                              \tag{5}
\]

Indeed every cross term is a product of two lower-left maps. Hence finite
vertical pasting is strictly associative, with explicit inverse and unit.
This is not a statement that an independently chosen direct homotopy equals
the sum S+T.

Supply a direct V:F→J and a degree −2 filler R satisfying the **additional**
guard

\[
 V-S-T=DR-RD=\partial R.                             \tag{6}
\]

Define W=b(R), w=b(PRI), and degree −2 total maps

\[
 A=b(KRI),\qquad B=b(PRK).
\]

The explicit triangle and its inclusion/projection compatibility are

\[
 L_V-L_TL_S=\partial W,\qquad
 l_V-l_Tl_S=\partial w,\qquad P_JWI_F=w,              \tag{7}
\]
\[
 T_V-(L_TT_S+T_Tl_S)-WI_F+I_Jw=\partial A,             \tag{8}
\]
\[
 U_V-(U_TL_S+l_TU_S)-P_JW+wP_F=\partial B.             \tag{9}
\]

Thus the comparison has a real next coherence filler, not just an
asserted commuting triangle. To prove (8), its lower-left entry reduces to

\[
 K(DR-RD)I-(1-IP)RI=-DKRI-KRIQ,
\]

which is the degree −2 total boundary of b(KRI) by (2). For (9), its
lower-left entry is

\[
 -P(DR-RD)K-PR(1-IP)=-QPRK-PRKD,
\]

the boundary of b(PRK). Equations (7) follow immediately from (2), (6),
DI=IQ, PD=QP and PI=1. This proves the complete-module triangle before
testing any finite coefficient truncation.

The underlying reusable Hom-complex identities, for any homogeneous stage
map a of degree r, are

\[
 (1-IP)aI=\partial(KaI)+K(\partial a)I,
\]
\[
 Pa(1-IP)=\partial\bigl((-1)^r PaK\bigr)
                 +(-1)^{r+1}P(\partial a)K.          \tag{10}
\]

They follow by expanding (1) and retain their degrees for arbitrary r.
They explain rather than erase the higher fillers. No automatic choice of
fillers for arbitrary closed defects or a full coherent-diagram theorem is
being claimed.

## 4. Horizontal composition of supplied homotopies

For S:F₀→F₁ and T:G₀→G₁, two legitimate homotopies of composed chain
operators G₀F₀→G₁F₁ are

\[
 V_\mathrm{left}=G_0S+TF_1,\qquad
 V_\mathrm{right}=TF_0+G_1S.
\]

Both have boundary G₁F₁−G₀F₀, and their difference is

\[
 V_\mathrm{right}-V_\mathrm{left}
   =(\partial T)S-T(\partial S)=\partial(TS).         \tag{11}
\]

Thus R=TS is a *constructed* filler for this horizontal pasting square.
Equations (7)–(9) apply to it. This supplies composed bond homotopies, not
just a reassociation of sums. In the executor, F₀=F,F₁=G,G₀=G,G₁=J; the
composite operators and TS carry z². Retaining that shift order is essential
for an actual countable product. These are legitimate two-step/coarsened
operators; no claim that z²=z or that their Roos object equals the original
one-step Roos object is made.

## 5. Transfer is not strictly multiplicative: binary and triple fillers

Define Φ(F)=PFI on degree-zero chain operators and

\[
 \alpha(G,F)=PGKFI,\qquad
 \beta(H,G,F)=PHKGKFI.
\]

Their degrees are −1 and −2. The exact identities are

\[
 \Phi(GF)-\Phi(G)\Phi(F)=\partial\alpha(G,F),          \tag{12}
\]
\[
 \alpha(HG,F)+\alpha(H,G)\Phi(F)
 -\alpha(H,GF)-\Phi(H)\alpha(G,F)
 =\partial\beta(H,G,F).                             \tag{13}
\]

For (12), insert 1−IP=DK+KD between G and F and move D through the chain
operators and I,P. For (13), the left side factors as

\[
 PH(1-IP)GKFI-PHKG(1-IP)FI.
\]

Substituting DK+KD and using DG=GD cancels the two middle terms and leaves
Qβ−βQ, the correct even-degree boundary. The fixture below makes α, β and
both boundaries nonzero. These are the bounded first coherence identities
of a transfer, not a proof that Φ is a strict functor. We do not claim a
constructed full unital A∞ functor, arbitrary higher arities, arbitrary
solid enhancement, or a supplied simplicial realization.

## 6. Exact fixture and hostile controls

The native input has H=(x₀,y₁,u₂,v₃), with e(x)=y,e(u)=v. Add three
contractible pairs (a₀,b₁),(c₁,d₂),(e₂,f₃), with h(b)=a,h(d)=c,h(f)=e.
Let d=d_c+iep, and

\[
 D=(1+t)d_c+(1+2t)iep.
\]

Thus I=i,P=p,Q=(1+2t)e and K=(1+t)⁻¹h. The geometric inverse really has
arbitrarily high coefficients; nonzero H differential and target change are
not simulated with a zero-target fixture. Define L of degree −1 by

\[
 L(c)=3a+x,\quad L(u)=2y,\quad L(b)=x,\quad L(f)=u,
\]

and F=1+DL+LD. Define

\[
 S(y)=(1+t)x,\quad S(u)=b;\qquad
 T(v)=2d+e,\quad T(u)=3y,\quad T(b)=a;\qquad
 R(u)=x,\quad R(v)=b,\quad R(e)=x.
\]

All omitted entries vanish. Set G=F+DS+SD, J=G+DT+TD,
V=S+T+DR−RD. Every input is an exact polynomial. The output has nonzero
KFK, PSI, KSI, PRI, KRI and PRK, and nonzero boundaries in (8)–(9).
For (12)–(13) the tested triple is (H,G,F)=(the first bond, the first bond,
the third bond), so binary and triple composites retain z² and z³.
For (11), TS and its boundary are nonzero.

Independent coefficient predictions sharpen the regression checks. Write
a=1+t,b=1+2t. For the selected triple,
α(u)=2b²/a·y, α(v)=a·u, β(u)=6b·x, ∂α acts by ab on u and v, and
∂β(u)=6b²·y, with the displayed z²/z³ shifts. Also KRI(v)=a⁻¹a₀ and
PRK(f)=a⁻¹x. The tests compare their individually specified rational
coefficients, not just the evaluator's own boolean flags.

The checker verifies all base contraction, chain, supplied homotopy and
triangle identities in **full Q[t] before quotienting by t^A**. Only then
does it evaluate exact rational coefficient matrices modulo t^A, leaving z
untruncated. Precision/rank/coefficient budgets are explicit: 1≤A≤6,
1≤stage/H rank≤12, input polynomial degree≤9; integers and exact rational
strings only. These bounds are executor limits, not bounds on the theorem.

Hostiles include a degree-seven false triangle witness at A=1, a hidden
high-degree false second homotopy, false direct homotopy, incorrect triangle
sign, missing supplied filler, bad degree, invalid rational, float,
coefficient/topology substitution, and omission of either higher filler.
The high-order defects must be rejected even when their requested jets are
zero. Strict zero-filler triangles and precision reduction are positive
controls.

There is also a mathematical obstruction, not just bad input: take C=H with
one basis vector in degrees 0 and 1, D=Q=0, I=P=1,K=0, all three bonds
identity, S=T=0, and V the nonzero degree −1 map from degree 1 to degree 0.
The endpoint homotopy conditions hold, but V−S−T cannot equal ∂R: every
boundary is zero (and every degree −2 map is zero). Therefore triangles
cannot be inferred from their endpoints. A supplied filler or a separate
vanishing/solvability argument is genuinely necessary.

The JSON receipt losslessly retains the exact input, all computed maps,
all residuals, checks, and file digests. Tests are in
`apoly/test_theory264_transport.py`, run with
`PYTHONPATH=apoly python apoly/test_theory264_transport.py -v`.
No new Lean proof is claimed: the new graded identities have complete
algebraic derivations and exact positive/hostile checks; Theory263's small
resolvent Lean kernels are inherited, not a formalization of (6)–(13).

## 7. Named derived realization and a genuinely solid, source-scoped pilot

**Ordinary derived realization.** Forgetting the topology of the explicit
complete R-modules leaves actual R-linear complexes, maps and homotopies.
The normalized SDR is a chain-homotopy equivalence, hence a quasi-isomorphism
and an isomorphism in D(R). Equations (4), (7)–(9), (12)–(13) are already
chain-level statements before this localization. This is a realization of
these *specific underlying complexes*. It neither identifies their uniform
completion with every derived completion nor asserts that an embedding in
a solid category preserves products.

**Exact source contact.** Brav–Konovalov, *Beilinson–Parshin adeles via solid
algebraic geometry*, arXiv:2403.08472v3, mirrored read-only at
`../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex`.
The complete 162-line file was read; SHA256 is
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
The scope is static commutative A finite type over Z (lines 14–20), and
compact C in Mod_(A solid). Lemma `lem-tensor-vs-prods` (117–162) says that
C⊗solid− preserves products of objects with a *uniform cohomological upper
bound*. Its proof uses foundational results on exact products, AB6 and
t-structure completeness; these imported foundations were not re-proved by
the matrix checker. Lines 21–26 explicitly warn that the discrete embedding
does not generally preserve infinite products. We retain this blocker.

**Source-scoped local corollary.** For an actual countable tower M_n in that
solid category, uniformly bounded above, and compact C,

\[
 C\otimes_{A_\bullet}\lim_n M_n
 \simeq \lim_n(C\otimes_{A_\bullet}M_n).             \tag{14}
\]

Proof: in a stable category the sequential limit is the fiber of 1−shift
on the categorical product. Tensor is exact, hence preserves this finite
fiber. The cited lemma identifies its tensor of the product with the
product of the tensors, naturally with respect to the shift. The result is
the fiber defining the right side. This is an actual theorem in the named
receiver under source-scoped hypotheses, not an analogy with formal series.

**Actual solid objects for a pilot.** Take A=Z[t], let
C=∏_(i∈N) A where the product is computed *inside the solid category*, and
M_n=cofiber(t^(n+1):A→A) with the natural quotient transition maps. The
source lists these products of copies of A as compact generators. Each M_n
is the embedded discrete A/t^(n+1), concentrated in degree zero, so the
uniform bound is verified. Equation (14) therefore applies to this
non-finite-product compact coefficient, without an unproved dualizability
assumption. Exactness of products and of tensor gives
C⊗solid M_n≃∏_i M_n, and commuting categorical limits gives the more explicit

\[
 C\otimes_{A_\bullet}\lim_n M_n
 \simeq\prod_i\lim_n M_n.                           \tag{15}
\]

No discrete Z[[t]] is substituted for the solid limit, no infinite ordinary
product is moved through the discrete embedding, and Q[[t]] is not treated
as finite type over Z. Equations (14)–(15) are mathematical constructions
using the pinned source, not native execution by our rational-matrix API.

**Remaining receiver obligation.** To transport the formal-series HPL
fixture itself into that solid setting one still needs an explicit
realization of its complete stage complexes and maps, the correct solid
product/completion comparison, and a valid convergent-resolvent construction
there (or already supplied SDRs). The native code does not produce these;
`solid_fixture_realization_verified` stays false. Once supplied, the finite
algebraic coherence identities can be checked in the chosen chain model,
while the source lemma applies only to its own compact/right-bounded
product exchange. No arbitrary solid/perfectoid HPL, unbounded tensor-limit
exchange, or ordinary-limit equality is asserted.

## 8. Stronger stationary receiver: finite-type algebraization and solid model

This is a separate, stronger scoped construction added after the v1 receipt.
The complete Q[[t]] receiver and the source-scoped pilot in Section 7 remain
unchanged. The new receiver is an algebraization of **stationary finite
polynomial input**, not a product-preserving embedding of the completed
receiver. Its receipt is `theory264-transport-v2.json`; v1 is preserved.

**Finite-type algebraization proposition.** Take any accepted polynomial
input of `exact_input`, independently of the requested finite precision.
Choose a positive integer N clearing the finitely many rational coefficient
denominators in all supplied matrices. Put A₀=Z[1/N,t] and define

\[
 U=1+h\delta,\qquad V=1+\delta h,\qquad
 q(t)=\det(U)\det(V),\qquad B=A_0[q(t)^{-1}].          \tag{16}
\]

Then B is a static commutative ring of finite type over Z, and all stage
transfer, corrected Roos, specified triangle and composition-coherence data
are defined over B by exact matrices. The ring homomorphism

\[
 B\longrightarrow\mathbb Q[[t]]                     \tag{17}
\]

sends these stage coefficient matrices to the complete formal-series ones.
It is **not** asserted that (17) induces a product-preserving scalar-extension
comparison of the corresponding countable complexes.

**Proof.** Since δ has zero constant term, det(U)(0)=det(V)(0)=1, and
q(0)=1. In particular q is not the zero polynomial, and B is the indicated
localization of a subring of Q[t]. It is finite type over Z: invert the
single integer N and adjoin the inverse of the single element q. Both
determinants are units in B because their product is a unit. Adjugate
formulas therefore give genuine matrix inverses U⁻¹ and V⁻¹ over B.
The exact guards were verified in full Q[t], and the given polynomial
matrices already lie in A₀, so their identities hold in B before any
completion. Apply the algebraic HPL proof of Theory263 Section 2, which
requires these inverses but no topology once they exist. It gives

\[
 I=U^{-1}i,\quad P=pV^{-1},\quad K=U^{-1}h,
 \quad Q=e+p\delta I
\]

over B, with all normalized identities (1). The corrected Roos maps and
every witness in (3)–(13) are finite sums and composites of these matrices
and the supplied polynomial matrices. Thus they also lie in B and satisfy
the displayed identities by the same algebraic proofs.

The element q has constant term one, so it is a unit in Q[[t]], and (17)
exists. In that ring the adjugate inverse and the convergent t-adic inverse
are equal by uniqueness of a two-sided inverse. Hence their matrix entries
have exactly the same coefficients at every order. This proves the
coefficient-level compatibility. It says nothing about commuting (17), a
solidification functor, or ordinary tensor with an infinite product. End
of proof.

**An actual solid receiver.** Apply the source framework of Section 7 with
base ring B from (16). The stationary C_B and H_B are bounded finite free
complexes. Regard their terms as actual solid B-modules via the supplied
discrete embedding, and form their countable products **inside**
Mod_(B solid). The source states exactness of these products; since the
complexes have a common finite degree range, the degreewise products
represent their categorical products. Matrix entries and the shift define
actual maps of these products by the product universal property.

All inverses needed at the stage level were already supplied by adjugates
over B. Consequently the stage SDR, corrected two-column complexes,
L,T,U,W,w,A,B witnesses of (3)–(9), and α,β of (12)–(13) are actual maps
and homotopies of complexes of solid modules. In this paragraph the last
B in the witness list denotes the projection triangle filler of (9), not
the coefficient ring. Their identities are strict matrix identities in
this concrete chain model. They yield the corresponding equivalences and
homotopies in the stable solid category. No convergence of a solid
Neumann series is needed or inferred.

For a compact solid coefficient E, the source's right-bounded product lemma
applies to the stage families: the fixed finite degree range supplies the
uniform upper bound. Together with exactness of E⊗solid− it identifies
tensor of the corrected two-column/fiber constructions with their
construction after tensoring the actual solid diagrams. Naturality of the
product comparison and preservation of finite sums/composition transport
the displayed specified homotopies. This use of the source concerns
actual bounded-above solid diagrams over B. It is not an assertion about
the image of the original completed countable product under (17).

**Explicit integral fixture.** For Section 6 every supplied polynomial has
integer coefficients, so N=1. The maps hδ and δh are t times the projections
onto the three contractible sources and targets respectively. Therefore

\[
 \det(1+h\delta)=\det(1+\delta h)=(1+t)^3,
 \qquad q=(1+t)^6.
\]

The localization in (16) is exactly

\[
 B=\mathbb Z[t,(1+t)^{-1}].                           \tag{18}
\]

Over B take the same ten basis vectors and four retained vectors, with
the exact D,L,S,T,R of Section 6, and

\[
 I=i,\quad P=p,\quad Q=(1+2t)e,\quad K=(1+t)^{-1}h.
\]

Here K is a literal scalar inverse times h. For instance
DK+KD=1−ip because D on each contractible pair is (1+t)d_c; the other
normalized identities follow from the direct-sum decomposition. All bonds
and higher fillers are therefore exact over (18), including

\[
 \alpha(u)=\frac{2(1+2t)^2}{1+t}y,\quad
 \alpha(v)=(1+t)u,\quad \beta(u)=6(1+2t)x,
\]

and KRI(v)=(1+t)⁻¹a₀, PRK(f)=(1+t)⁻¹x, with their previously specified
shift orders. These are full rational-function formulas, not equations
inferred from the first four coefficients. The integral finite free
complexes and their actual solid products over (18) instantiate the
preceding receiver. This is an actual integral-model solid realization of
the bounded coherence fixture.

**Authority and remaining distinction.** This subsection is a local proof
of finite-type algebraization plus a categorical realization using the
pinned solid framework. There is no new native evaluator of solid objects
or Lean verification. The v1 tests and their pins are retained unchanged;
their computational authority concerns the exact polynomial guards and
jets, whereas the full localization and solid claims use this proof.
`solid_fixture_realization_verified = false` in v1 refers to identifying
the original Q[[t]] complete-product fixture with a solid completion; that
comparison is still absent. It does not deny the distinct integral model
now explicitly constructed. Arbitrary nonstationary coefficients need not
admit one finite-type algebraization, and neither arbitrary solid HPL nor
formal-completion/product base change is being promoted.

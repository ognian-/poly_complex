# Theory267 — E-localization, derived completion, and polynomial coefficients

Construction baseline: `adbdfe6c2d8649c8313ca526bf6851d23c9f1c9c`.
This is an advisory receiver-local proof packet. Main-campaign adjudication,
not this packet or its native checker, controls atlas admission.
`automatic_promotions = 0`. Theory265/266 evidence remains unchanged.

## 1. Pinned foundations and the two different functors

The entire 163-line `general_solid.tex` of Brav–Konovalov,
*Beilinson–Parshin adeles via solid algebraic geometry*,
arXiv:2403.08472v3, was read from the read-only mirror
`../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex`.
SHA256: `ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
The companion [source packet](theory267-solid-source-review.md) separates
the source statements from the new deductions below.

Fix

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad
\mathcal S=\operatorname{Mod}_{B_\bullet},\quad
\iota:D(B)\hookrightarrow\mathcal S,\quad
E=\operatorname{Rlim}_{n\ge1}^{\mathcal S}\iota(B/t^n).
\]

Every tensor in S is derived solid tensor; complexes are cohomological.
For M in S define, with the natural unit maps,

\[
L_E M=E\otimes M,\qquad
Q_nM=\operatorname{cofib}(t^n:M\to M),\qquad
\Lambda M=\operatorname{Rlim}_n Q_nM.                 \tag{1}
\]

The tower Q has the Koszul bonding map `(t,1)` on degrees `(-1,0)`.
There is no blanket replacement of a solid object by the discrete image of
its sections. The external functor
\(\Gamma=\operatorname{RHom}_{\mathcal S}(B,-):\mathcal S\to D(B)\)
preserves limits and finite exact constructions; compactness of B also
makes it preserve filtered colimits. It is **not assumed conservative**.

Theory266, Sections 2–3, supplies these necessary inputs, with full proofs:
E is compact; \(Q_aE\simeq\iota(B/t^a)\), with the equivalence induced by
B→E; and E is an idempotent commutative B-algebra. The compactness proof uses
the uniformly two-term free resolutions `[B --t^n→ B]`, solid products of B,
and the Roos fiber. Idempotence uses the source's compact-coefficient,
uniformly right-bounded product lemma. These inputs are checked here as
dependencies, not replayed merely to accumulate receipts.

## 2. Intrinsic relation of the receivers: an all-object theorem

**Theorem.** For every M in S, without an amplitude restriction:

1. \(Q_aM\to Q_a\Lambda M\) is an equivalence for every a≥1; hence
   \(\Lambda\Lambda M\simeq\Lambda M\).
2. \(\Lambda M\) is E-local, meaning the unit
   \(\Lambda M\to E\otimes\Lambda M\) is an equivalence.
3. The completion unit factors canonically through a map
   \(\theta_M:E\otimes M\to\Lambda M\). Its cofiber is E-local and
   t-invertible. The same is true of its fiber.
4. \(\Gamma\Lambda M\simeq\Lambda_t^{D(B)}\Gamma M\), where the right side
   is ordinary derived t-adic completion, not an underived inverse limit.

**Proof of reduction and idempotence.** The object
\(K_a=\iota(B/t^a)\) is dualizable: it is a finite cofiber of units, since
t is a nonzerodivisor in B. Thus \(K_a\otimes-\) commutes with **all**
limits. This uses dualizability of K_a, not a false assertion that every
compact solid object is dualizable. Compute

\[
Q_a\Lambda M\simeq\operatorname{Rlim}_n
  \bigl(K_a\otimes K_n\otimes M\bigr).               \tag{2}
\]

Discard the finite prefix n<a. Represent K_n by its two-term free
resolution, and K_a by the actual quotient algebra. On tensoring with K_a
the differential t^n is literally zero, and the tower splits into a constant
copy of \(K_a\otimes M\) with identity bonds and a shifted copy with bonds
t. On the product of the latter tower its shift S has \(S^a=0\), because
t^a is zero on K_a. The finite inverse

\[
(1-S)^{-1}=1+S+\cdots+S^{a-1}                        \tag{3}
\]

kills its entire Roos fiber, including any derived lim¹. The other summand
has limit \(K_a\otimes M\). The map induced by M→ΛM is precisely its
constant-summand inclusion, so this is the **unit-compatible** reduction
equivalence, not an unnamed isomorphism. Applying Rlim_a gives idempotence.
No product-exchange theorem for unbounded M was used.

**Proof of E-locality and the defect.** Because E⊗E≃E compatibly with the
unit, L_E is an idempotent localization. Its local objects can equivalently
be described as the underlying objects of E-modules; forgetful inclusion is
fully faithful. For completeness, the localization property follows from
the two equivalent unit maps L_E→L_E²: maps M→N with N local factor uniquely,
in the mapping-space sense, through M→L_EM. This also shows that local
objects are closed under arbitrary limits: mapping spaces into a limit are
limits of mapping spaces. Thus this closure is **not** inferred by applying
the bounded source tensor lemma to an unbounded family.

Every Q_nM is E-local, since
\(E\otimes K_n\simeq K_n\). Therefore ΛM is E-local, giving θ_M by the
localization property. It follows from reduction preservation and
\(K_a\otimes E\simeq K_a\) that Q_aθ_M is an equivalence. In particular the
cofiber D(M) has Q_1D(M)=0, exactly the assertion that t:D(M)→D(M) is an
equivalence. The E-local subcategory is stable, so D(M) is also E-local.
This identifies a **typed obstruction object**, not just a failed bound:

\[
D(M)=\operatorname{cofib}(E\otimes M\to\Lambda M)
\quad\text{is E-local and t-invertible}.             \tag{4}
\]

An equivalent useful test is that θ_M is an equivalence exactly when
L_EM is derived t-complete. Indeed ΛL_EM≃ΛM follows from their canonical
reduction equivalences. In particular every derived-complete solid object
is E-local, but the converse fails in Section 4. This is an intrinsic
reflective-subcategory relation, not a classification from underlying groups.

**Proof of the ordinary comparison.** Gamma preserves each cofiber defining
Q_n and preserves the inverse limit, so

\[
\Gamma\Lambda M\simeq
\operatorname{Rlim}_n\operatorname{cofib}
  (t^n:\Gamma M\to\Gamma M).                         \tag{5}
\]

In D(B), K_n is the same two-term resolution, so this is ordinary derived
completion. In particular \(\Gamma\Lambda\iota N\simeq\Lambda_t^{D(B)}N\)
for every ordinary complex N. No implication from complete ΓM to complete
M is asserted. Global sections certify the negative examples below because
every functor preserves equivalences, without needing conservativity.

**Compact-input guard.** For every compact C in S, θ_C is an equivalence.
Apply the source compact-coefficient lemma with coefficient C and the
uniformly degree-zero tower K_n, express Rlim as a Roos fiber, and obtain
\(C\otimes E\simeq\operatorname{Rlim}_n(C\otimes K_n)\).
There is no new amplitude restriction on C beyond its source compactness;
the factors K_n have the required common upper bound. Section 5 shows that
compactness is sufficient but not necessary.

## 3. Complete coefficient classification for a single polynomial

Let \(0\ne q(t)\in\mathbb Z[t]\), \(c=q(0)\), and
\(M_q=\iota(B[1/q])\). Then

\[
\boxed{\quad\theta_{M_q}\text{ is an equivalence}
             \quad\Longleftrightarrow\quad c\in\{1,-1\}.\quad} \tag{6}
\]

This is a polynomial-coefficient extension, not the old constant-prime
fixture with labels changed. For example q=2−t already allows unbounded
p-denominators from a **single** q-denominator.

First compute the two sides with their actual maps. Localization is the
filtered colimit of multiplication by q, and tensor preserves colimits.
Compactness of B allows Gamma to commute with this filtered colimit; the
inherited surjective integral quotient tower gives ΓE=Z[[t]][0]. Hence

\[
\Gamma(E\otimes M_q)=\mathbb Z[[t]][1/q][0].          \tag{7}
\]

Ordinary localization B[1/q] is flat over B and t acts injectively, so Q_nM_q
is the discrete quotient \(\iota(B[1/q]/t^n)\), with no negative Tor term.

If c≠0, in any ring where t^n=0 the elements q=c+tr and c become invertible
simultaneously. For one direction use
\(q^{-1}=c^{-1}\sum_{k<n}(-tr/c)^k\); for the other use
\(c^{-1}=q^{-1}\sum_{k<n}(tr/q)^k\). Consequently, compatibly with all bonds,

\[
B[1/q]/t^n\cong\mathbb Z[1/c][t]/t^n,
\qquad\Lambda M_q\simeq E_c:={\operatorname{Rlim}}_n^{\mathcal S}
  \iota(\mathbb Z[1/c][t]/t^n).                       \tag{8}
\]

The quotient tower on ordinary sections is surjective by lifting
polynomials and appending zero coefficients. The ordinary Roos map is
surjective by recursive lifting. Thus ΓE_c=Z[1/c][[t]][0], with no hidden
lim¹. Naturality makes Γθ the injective map

\[
\mathbb Z[[t]][1/q]\ \lhook\joinrel\longrightarrow\
\mathbb Z[1/c][[t]].                                 \tag{9}
\]

When c=±1, each q acts invertibly on every K_n, with compatible finite
geometric inverses. It therefore acts invertibly on E itself. Localizing E
at q changes nothing, and (8) is E as well. Unit compatibility of the
finite-stage identifications proves θ is the equivalence E→E **in S**.
This positive statement was not deduced from Gamma.

When |c|>1 choose a prime p dividing c and write a=v_p(c)>0. Any section on
the left of (9) has form f(t)/q(t)^e, f∈Z[[t]], e≥0. Its degree-j coefficient
has p-denominator exponent at most

\[
                         a(e+j).                    \tag{10}
\]

For e≥1 expand q=c+tr and use
\[
q^{-e}=c^{-e}\sum_{k\ge0}(-1)^k
  {e+k-1\choose k}t^k r(t)^k c^{-k}.
\]
Only k≤j enters degree j. Integral numerators cannot increase the bound;
e=0 is immediate. This proves (10) for arbitrary integral formal f, not
only polynomial numerators tested by the checker. The bound is necessary,
not a sufficient membership classifier.

The single section
\[
                         w(t)=\sum_{j\ge0}p^{-j^2}t^j               \tag{11}
\]
belongs to the right side of (9) and not the left. For every proposed e,
choose j=a+e+1. Then j²>a(e+j), directly contradicting (10). Every finite
truncation of w is present at the corresponding localized quotient stage;
no finite-precision test proves the infinite exchange. Thus (9), and hence
θ in S, fails. Unlike Theory265's uniform-denominator hostile, this handles
denominators depending nontrivially on t, whose inverses may themselves have
linearly growing coefficient denominators.

When c=0, q=t^r u for r≥1. Inverting q makes t invertible, so Q_nM_q=0
for all n and ΛM_q=0. But the domain Z[[t]] localizes nontrivially at the
nonzero q; (7) is nonzero. Thus θ again fails, proving the remaining case
of (6). No surjectivity or Gamma-conservativity issue is hidden here.

## 4. Strict E-local/complete separation and what finite reductions miss

Take \(M=\iota(B[1/t])\), and set \(N=E\otimes M\). Idempotence of E proves
N is E-local in S. Multiplication by t is an equivalence on N, hence
ΛN=0, whereas

\[
\Gamma N=\mathbb Z[[t]][1/t]=\mathbb Z((t))\ne0.     \tag{12}
\]

The notation Z((t)) here means formal Laurent series with only finitely
many negative powers and integral coefficients. This explicit nonzero
E-local t-invertible object proves that the subcategory relation in Section 2
is strict. All its derived t-power reductions vanish. Consequently even the
**entire** list of finite t-adic quotients fails to detect objects in the
E-local category, not merely a finite sample. This does not contradict the
conservativity of reductions on the derived-complete subcategory.

For q with |q(0)|>1, (4) refines the obstruction again: the actual comparison
defect is E-local and t-invertible, and its ordinary H⁰ is the nonzero
quotient Z[1/c][[t]]/Z[[t]][1/q] from (9). Both terms of (9) sit in degree
zero and the map is injective, so Γ of the cofiber is precisely this quotient,
not an unexplained extra derived group. Positive equivalences in S still
come from their object-level constructions, never from this description.

## 5. A genuinely enlarged coefficient receiver, without a finite-type model

Let T be any multiplicative subset generated by polynomials with constant
term ±1 and put C=T^{-1}B, viewed only as an **ordinary B-algebra**. There is
no assumption that C is finite type, and no use of a new category of solid
C-modules. Work throughout in the original S. Every generator is invertible
on E and on K_n by the finite geometric formulas above. Therefore

\[
E\otimes\iota(C)\simeq E,\qquad
\Lambda\iota(C)\simeq E,\qquad
\theta_{\iota(C)}\text{ is an equivalence}.           \tag{13}
\]

One proof of the first statement takes the filtered localization diagram
inside S; all its maps become equivalences on E. The second follows from
C/t^n≅B/t^n and flatness of localization. Naturality identifies the map.
Since both L_E and Λ are exact and preserve retracts, (13) extends to the
restriction to B of **every perfect C-complex**, by its finite construction
from C. Here finite projective C-modules, shifts, cones and retracts are
allowed. This is a coefficient-controlled extension of the comparison, not
a claim for all C-modules: C[1/t] immediately retains the hostile of Section 4.

For a concrete infinite family, let
\[
q_m=1+(m+1)t\quad(m\ge1),\qquad
C=B[q_m^{-1}:m\ge1].                                \tag{14}
\]

The primitive linear q_m are pairwise nonassociate irreducibles in Z[t] and
remain so after inverting 1+t. Any finitely generated B-subalgebra of C has
generators whose denominators involve only finitely many q_m. Unique
factorization prevents it from containing the inverse of an omitted q_m.
Thus C is not a finite-type B-algebra: the **specified complete coefficient
family** has no one finite-type B-subalgebra containing it. The native
controls independently check the inverse coefficients
\((-1)^j(m+1)^j\) and products for finite windows; the all-index result is
the algebraic proof just given, not a conclusion from those windows.

This extends coherent coefficient realization to arbitrary supplied diagrams
of perfect C-complexes, including countable diagrams using successively new
q_m. The maps are genuine E-linear maps in S because C acts on E by its
localization universal property. Natural equivalences are objectwise, so their
actual limits are equivalent. **No** assertion interchanges E⊗− with an
outer inverse limit of noncompact C-complexes; that is a different comparison.
No full higher coherence is manufactured beyond the input diagram.

Even the finite localization at q=1+t² supplies a noncompact positive example.
Let P=∏_i^S B. If \(\iota(B[1/q])\) were compact, the pinned source lemma
would imply its tensor with P equals ∏_i^S iota(B[1/q]). Applying Gamma gives
\((\prod_i B)[1/q]\to\prod_i B[1/q]\). Its image has one global q-denominator,
and the array q^{-i} is outside it because q is a nonunit prime in B. Hence
that localization is not compact, although (6) proves its comparison with
completion succeeds. Compactness is not a necessary condition; the constant
term is decisive for this precisely specified coefficient family.

## 6. Authority, validation, hostile controls, and residuals

The all-object receiver theorem and polynomial classification are new local
proofs importing the pinned solid foundations and Theory266's idempotent E.
They are not quotations from the source. The exact checker tests inverse
recurrences, rational coefficient bounds, superlinear falsifier coordinates,
unit-constant products and Roos geometric inverses. The bounds in code are
implementation caps, never mathematical nonexistence bounds. No solid category,
unbounded limit, or arbitrary formal series is numerically simulated.

Guard changes are explicit: `(1,0,7)`, `(2,0,7)` and `(0,0,7)` belong to the
three different comparison classes. The old constant-p obstruction remains
valid but is a strict special case of (6). The unbounded theorem of Section 2
uses dualizability and idempotent-localization mapping properties; it does
not remove the source lemma's uniformly right-bounded hypothesis. Infinite
quotients can have derived tails; they were killed explicitly in (3), while
the coefficient towers used actual surjective ordinary bonding maps.

Non-claims: Γ conservativity; discrete identification of E or E_c; all-object
smashing t-completion; an unrestricted tensor/limit or tensor/product theorem;
perfectoid descent or ComparisonNerve realization; arbitrary supplied analytic
coefficients; automatic atlas promotion; Lean verification; hard benchmark
discharge. The condensed-perfectoid client gains a sharper receiver obstruction
and a coefficient extension, not its hard comparison gate.

The strongest successor is a receiver-local description of the t-invertible
defect (4) for coefficient modules not generated by the unit-constant
localization class, and a criterion for the **outer** tower comparison with
those coefficients. Reopen finite-type restrictions only with a specified
coefficient action such as (14); do not identify exotic-category objects from
their global sections. The main campaign owns halo/trajectory-policy receipts,
independent review, and authoritative publication.

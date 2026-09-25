# Theory271 — all-solid exchange via uniform compact depth and AB6

Advisory source-conditioned reconstruction. Baseline
`5ae54e5242d25db93bb6edf98750a9483f1044e6`; `automatic_promotions = 0`.
Main-campaign mathematical adjudication alone decides admission.
This argument was discovered **after** the main agent confirmed the blind
four-client freeze and after all 163 lines of mirrored
`2403.08472v3/source/general_solid.tex` were read. The earlier convergent-cell
proof is preserved in `theory271-solid.md`, not retrospectively attributed to
the source. The theorem below is not stated in the source.

## 1. Statement and additional inputs

Retain the exact Theory266–270 receiver

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad\mathcal S=\operatorname{Mod}_{B_\bullet},
\quad E=\operatorname{Rlim}_n\iota(B/t^n),\quad L=E\otimes-.
\]

**Theorem.** For every small family of arbitrary solid objects M_i, with no
amplitude, construction-depth, or ordinary-realization bound, the canonical
comparison is an equivalence:

\[
                      L\prod_iM_i\xrightarrow{\sim}\prod_iLM_i.    \tag{1}
\]

Consequently every actual countable inverse tower in S satisfies

\[
L\operatorname{Rlim}_iM_i\xrightarrow{\sim}\operatorname{Rlim}_iLM_i,
\qquad O(M_\bullet)=0.                                           \tag{2}
\]

The new source inputs, beyond the bounded-above tensor/product lemma used
in Theory270, are compact generation by solid products of B, the synthetic
fully faithful dual embedding of bounded ordinary projective complexes,
and derived AB6 with **independently indexed filtered colimits**.
The local new step is that **every compact solid object has a Theory270
presentation of depth at most two**, uniformly despite arbitrarily long
cohomological amplitude. No solid-heart Tor bound, flatness assertion, or
dualizability conclusion is used or inferred.

## 2. Precisely imported source statements

Let C be the full subcategory of D(B) represented by bounded complexes of
ordinary projective B-modules, with arbitrary ranks. The source's
`gen-solid-synthetic-functor` and `lem-solid-synth-cmp-obj` state that

\[
\mathbb D:\mathcal C^{\mathrm{op}}\longrightarrow\mathcal S^\omega,
\qquad F\longmapsto\underline{\operatorname{Hom}}(\iota F,B)        \tag{3}
\]

is fully faithful and symmetric monoidal, and its image generates S.
In particular the ordinary free module B^{(J)} maps to the **solid**
product B^J. The functor (3) is exact on the opposite stable category:
internal Hom in its first variable sends cofiber triangles to fiber
triangles. The source explicitly calls B^J compact generators.

The source's `lem-ab6-for-complexes` states, for any index set I, filtered
categories J_i, and diagrams N_{i,j} in S, that the canonical map

\[
\operatorname{colim}_{\alpha\in\prod_iJ_i}\prod_iN_{i,\alpha_i}
 \xrightarrow{\sim}\prod_i\operatorname{colim}_{j\in J_i}N_{i,j}  \tag{4}
\]

is an equivalence. It has **no amplitude hypothesis**. Its proof uses
abelian AB6, completeness, and exact products and filtered colimits.
Each coordinate alpha_i is chosen independently. This is not a claim
that a single diagonal filtered colimit commutes with products.

The source's compact-coefficient product lemma itself remains restricted
to uniformly bounded-above inputs. We retain its exact scope. Equation (1)
is a new local consequence in this finite-global-dimension B receiver,
not a broadened quotation of that lemma.

## 3. Every compact object has uniform finite envelope depth two

Use precisely Theory270's supplied A_d-presentations: A_0 comprises
retracts of arbitrary solid products of iota X_j for arbitrary ordinary
derived X_j; A_{d+1} comprises retracts of cofibers of actual maps between
A_d-presentations. These classes are nested, retract closed, and shift
closed. Theory270 proved canonical L-product exchange for every family
whose A_d depth has one common finite bound.

**Lemma 1.** Every compact object of S admits an A_2-presentation.

**Proof, dual-image step.** Theory270 proves gldim B<=2 for arbitrary
ordinary modules. Given F in C, its cohomology is supported in some finite
interval [a,b]. Its two-syzygy construction may choose the formal free
complexes P_0,P_1 only in these degrees, giving actual triangles

\[
Y_1\longrightarrow P_0\longrightarrow F,\qquad
Y_2\longrightarrow P_1\longrightarrow Y_1,\qquad
P_j=\bigoplus_{q=a}^bP_j^q[-q].                                \tag{5}
\]

Here Y_2 has projective cohomology supported in [a,b], and
\(Y_2\simeq\bigoplus_{q=a}^b H^q(Y_2)[-q]\). All objects and maps
in (5) lie in C: cones and fibers of maps between bounded complexes of
projectives are again bounded complexes of projectives. There is no
splitting assertion for F and no finite-rank requirement.

For any ordinary projective Q, choose its actual retract presentation
inside an ordinary free module. Applying (3) gives D(Q) as a retract of
a solid product of B's. Consequently D(P_0), D(P_1), and D(Y_2) belong
to A_0: they have only finitely many shifts per object; finite direct
sums equal products. Arbitrary variation of the finite interval [a,b]
across different F's is allowed in A_0. Explicitly a finite product of
shifted retracts of products B is a retract of a solid product of the
ordinary shifted inputs B[q]. No common degree window is needed.

Dualizing (5) gives triangles

\[
\mathbb D(Y_1)\longrightarrow\mathbb D(P_1)
                         \longrightarrow\mathbb D(Y_2),\qquad
\mathbb D(F)\longrightarrow\mathbb D(P_0)
                         \longrightarrow\mathbb D(Y_1).         \tag{6}
\]

The first makes D(Y_1) a fiber between A_0-objects, hence an A_1-object
using shift closure. The second makes D(F) an A_2-object. The number
two is independent of [a,b], all ranks, and F.

**Compact closure step.** C is stable under finite sums, shifts, and cones.
Because (3) is exact and fully faithful, its essential image is stable.
It contains the compact generators B^J. The compact objects of a compactly
generated stable category form the thick closure of its compact generators.
Therefore every compact is a retract of an object in this stable image.
A_2 is retract closed, proving the lemma. This argument does not assume
without proof that the dual image is already idempotent complete; the last
retract data remain part of the presentation.

## 4. Independent filtered AB6 gives all-object exchange

Since S is compactly generated, each arbitrary solid object admits an
Ind-presentation

\[
M_i\simeq\operatorname{colim}_{j\in J_i}C_{i,j},\qquad
                              C_{i,j}\in\mathcal S^\omega,        \tag{7}
\]

with J_i filtered. This is the standard characterization of a compactly
generated presentable stable category as Ind of its compact subcategory.
It does not assert a sequential presentation or a shared filtered index.
Fix a universe containing the family and these small presentations.
With the usual choice principle the product of these nonempty filtered
categories is filtered: each finite diagram acquires a cocone coordinate
by coordinate. The independently indexed category, never its diagonal,
is the filtered index in the uses of (4).

For each multi-index alpha in prod_i J_i, **all** C_{i,alpha_i} have
A_2-presentations by Lemma 1. Theory270 supplies canonical exchange for
this family without any cohomological bounds. Thus

\[
\begin{aligned}
L\prod_iM_i
&\simeq L\operatorname{colim}_{\alpha\in\prod_iJ_i}
                               \prod_i C_{i,\alpha_i}\\
&\simeq\operatorname{colim}_{\alpha\in\prod_iJ_i}
                               L\prod_i C_{i,\alpha_i}\\
&\simeq\operatorname{colim}_{\alpha\in\prod_iJ_i}
                               \prod_i LC_{i,\alpha_i}\\
&\simeq\prod_i\operatorname{colim}_{j\in J_i}LC_{i,j}
 \simeq\prod_iLM_i.                                             \tag{8}
\end{aligned}
\]

The first and fourth steps use exactly (4); the second and last use
colimit preservation by L. The middle step uses the **same depth two**
for every compact in every multi-index. Its comparisons form a natural
transformation as alpha varies. No functorial choice of the syzygy or
retract presentations is needed: it is always the canonical comparison
that is inverted. Projection to each i identifies (8) with the actual
map (1), proving the theorem.

Replacing prod_i J_i by a common diagonal n would be wrong. Compact
complexity at a multi-index can be unbounded over i, which is precisely
why the uniform depth proof is necessary. Merely knowing that each
compact has some finite presentation would not justify the middle step.

## 5. Actual outer bonds, induced shifts, and completion separation

For any actual countable inverse tower, (1) makes its product defect F
zero. Naturality intertwines the actual Roos shifts on the two products;
exactness identifies their fibers and proves (2). In the inherited formula

\[
O\simeq\operatorname{fib}(1-s_F:F\to F),
\]

both F's are zero. The induced-shift obstruction has therefore been
evaluated in the native receiver; it is not being replaced by an argument
about growing presentation depth. No nonzero O example can satisfy these
pinned hypotheses. This is a theorem conditional on the stated source
foundations, not a bounded-search impossibility conclusion.

The distinct completion defect need not vanish. The inherited triangle now
gives for every countable tower

\[
D(\operatorname{Rlim}M_i)\simeq\operatorname{Rlim}D(M_i).          \tag{9}
\]

The constant identity tower on U=iota(B[1/p]) still has nonzero D(U).
Nothing asserts L=Lambda on all objects, smashing completion, E
dualizability, product preservation by iota, or conservativity of Gamma.
No solid Tor-amplitude bound, perfectoid realization, descent, or native
ComparisonNerve is obtained. All products above remain solid products.

## 6. Hostile checks, authority, and changed frontier

* The diagonal birth family in the pre-source packet still gives the
  nonequivalence sum B -> product B. Independent AB6 indices do not give
  that diagonal colimit, so the hostile and (4) are compatible.
* The Koszul two-term complex on (p,t) from Theory270 remains nonformal
  with its nonzero Ext^2 k-invariant. Only Y_2, not F, is split in (5).
* Thick closure and its final retract cannot be replaced by a claim that
  arbitrary colimit generation is itself finite generation.
* The argument cannot be transported to a singular finite-type base ring
  without replacing the actual finite-global-dimension input.
* Finite checks validate support arithmetic and guard distinctions only.
  Sections 2–4 are the infinite proof; independent mathematical review and
  source checking, not a code label, decide authority.

The complete mirrored source was read without modification; its SHA256 is
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
Anchors are lines 21–33 (compact generators and solid formulas), 36–55
(synthetic dual embedding), 117–125 (the original bounded-above product
lemma), and 130–138 (derived AB6 and its t-structure foundations).
The finite-global-dimension and syzygy arguments remain attributed to the
pinned Theory270 local proof, not to this paper. No Lean proof is asserted.

Subject to main admission, the fixed-receiver search for a nonzero countable
outer defect closes by a theorem; its prior bounded attempts and the
pre-source convergence route remain useful historical and alternate proof
evidence. Successor work concerns the persistent nonzero completion defect,
its realizations, or an explicitly changed receiver where uniform compact
depth fails. Such a receiver change needs its own typed comparison and
guards. Perfectoid, descent, and ComparisonNerve obligations remain open.

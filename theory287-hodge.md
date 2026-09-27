# Theory287 — a cycle-compatible compact-support lift survives nearby

ADVISORY receiver-local proof, baseline
4a719a077e991d952d7a7a534bce4a0eb481b29b. Design frozen in
theory287-hodge-design.md; automatic_promotions=0. Coefficients Q, field C,
and EXACT Theory269/286 model. Main alone adjudicates. The specified pair
has an injective cohomological nearby comparison whose image is limiting
Q(-2)^2. Smooth-fibre Hodge type and nearby algebraic cycles remain open.

## 1. The same cycles and the entire local boundary

Let f:mathcal X' -> Delta_R be the proper semistable original split-octic
family, Y'=f^-1(0), E=E_p the named first endpoint component, and

    X=E\D=Y'\(union of all components other than E).

Theory286 identifies E with the specified Theory285 Ydagger, literally
identifies X with its affine r=1 open, and exhausts the intersections.
The full SNC boundary D has 29 components: Dstar, four Estar_lambda,
and 24 toric F_j (three over each of eight quotient points).

Keep the LOCAL commuting finite actions G,tau,e and the elements
sigma=(2,2,2,2), eta=(2,2,0,0), both in tau G. They preserve E and D.
The projector e=(1-tau*)average_G/2 is idempotent because tau^2 belongs
to G. These local actions are NOT assumed to extend to mathcal X'.
The global deck action delta:R->iR does extend and commutes locally with e.
Keep the ACTUAL Chow cycles

    z_i=epsilon_delta e[Kbar_i] in CH_2(E)_Q,
    epsilon_delta=(1-delta+delta^2-delta^3)/4,
    alpha_i=cl_E(z_i) in eH^4(E), i=0,1.

The known alpha_i span eH^4(E)=Q(-2)^2, have delta=-1, and have pairings
M=[[-1,1],[-1,-1]] with the inherited Gamma pair, det M=2.

### All boundary degrees and all intersections vanish after projection

For EVERY q and alternating intersection level r,

    e H^q(D^[r],Q)=0, hence e H^q(D,Q)=0.               (1)

D^[r] is the disjoint union of (r+1)-fold boundary intersections, retaining
every connected component. This is stronger than Theory285's degree-two
component statement, and is not inferred from Picard ranks. Partition
the stratum summands by these exhaustive G-stable rules:

- A stratum containing Dstar is pointwise fixed by sigma, since sigma fixes
  the entire strict Dstar. Sigma preserves each component label, so adds
  no sign to the alternating intersection convention.
- A stratum not containing Dstar but containing an Estar is pointwise fixed
  by eta. The weighted scalar calculation fixes the dense exceptional open;
  its lift is therefore identity on the entire strict Estar. Eta preserves
  component labels, including both quotient vertices and each repair ray.
- A remaining stratum contains only F components. Components over distinct
  quotient points are disjoint. At a single point their nonempty
  intersections are orbit closures of cones spanned by the corresponding
  inserted rays in the fixed smooth fan. They are complete smooth toric
  varieties, and sigma acts through their connected torus, hence trivially
  on ALL rational cohomology.

For either sigma or eta, identity on a G-invariant class forces tau to act
as identity because that element belongs to tau G. Thus e kills all three
G-stable sums. G may permute endpoint/quotient labels; sigma and eta
individually preserve labels, so this argument on orbit sums does not omit
permutation signs. The exact companion lists every purely inserted-ray
cone, including present and absent intersections.

The proper SNC intersection resolution computes H*(D). Applying the
exact rational projector kills its entire first page, proving (1) without
needing degeneration. Nothing about unprojected boundary cohomology follows.

## 2. Canonical compact support and a central cap-product identity

The localization sequence for X in smooth proper E is a sequence of mixed
Hodge structures (MHS). By (1), its map

    r_e:e H_c^4(X,Q) -> e H^4(E,Q)                     (2)

is an isomorphism: the adjacent eH^3(D),eH^4(D) vanish. Put
a_i=r_e^-1(alpha_i). These are canonical for the specified E,X,e and
cycles, and span Q(-2)^2 in H_c^4(X).

X is actually OPEN in the proper singular Y'. Extension by zero gives
the actual MHS morphism

    j_!:H_c^4(X,Q) -> H^4(Y',Q), lambda_i=j_!(a_i).    (3)

Equivalently use H^4(Y',Y'\X), identify by excision with H^4(E,D),
and forget relative support. No action of G on Y' is needed: e is used
BEFORE j_!. Restriction of lambda_i to E is alpha_i; restriction to every
other component is zero. Hence lambda_i are independent pure central
(2,2) classes and are delta-anti.

Do NOT assign singular Y' Poincare duality. Use ordinary cap product and

    [Y']=sum_j (i_j)_*[Y'_j].

Naturality and the computed restrictions give

    lambda_i cap [Y']
      = sum_j (i_j)_*(lambda_i|Y'_j cap [Y'_j])
      = (i_p)_*(alpha_i cap [E])
      = cl_Y'((i_p)_*z_i).                            (4)

Only smooth-component duality is used in the final equality. Thus (3)
lifts the SPECIFIED central homology pair, not a pair chosen by rank.
The cap map need not be an isomorphism on all of H^4(Y').

## 3. Exact middle-weight terms and elimination of support cancellation

Let H_lim^4 be the actual limiting cohomology, and let
sp:H^4(Y')->H_lim^4 be natural COHOMOLOGICAL nearby specialization.
There is no reverse algebraic-cycle specialization. In the semistable
weight spectral sequence, with Y'^[r] denoting (r+1)-fold intersections,

    E1^{p,q}= directsum_{k>=max(0,-p)}
                H^{q-2k}(Y'^[p+2k],Q)(-k).

The relevant terms are exactly

    E1^{-1,4}=H²(Y'^[1])(-1) + H⁰(Y'^[3])(-2),
    E1^{ 0,4}=H⁴(Y'^[0]) + H²(Y'^[2])(-1)
                                    + H⁰(Y'^[4])(-2),
    E1^{ 1,4}=H⁴(Y'^[1]) + H²(Y'^[3])(-1).            (5)

Terms requiring more than five components are empty: total dimension is
five. The differential is signed restriction plus Gysin with a fixed
component order. Signs do not affect the zero tests below; no unsigned
incidence map is substituted. Each term in row q is pure of weight q;
strictness kills d_r for r>=2, so E2=E_infinity.

The comparison sends Gr4(lambda_i) to the tuple with alpha_i in the
H^4(E) slot and zero in all other slots. This is the zero-depth
restriction part of semistable comparison: (3) has precisely those
restrictions and its support avoids every other component.

Outgoing differential: alpha_i restricts to zero on ALL pair
intersections, by (1) and equivariance on the full local boundary sum.
There is no outgoing Gysin term from this k=0 component slot.

Incoming differential: the ONLY source reaching H^4(E) is

    directsum_j H²(E intersection Y'_j)(-1)
                    --sum signed Gysin--> H⁴(E).     (6)

The H⁰ quadruple-stratum source enters higher-depth slots, not H^4(E).
Apply local e to (6). Its degree-two boundary-component source is zero
by (1), already by the necessary Theory285 calculation. All local
boundary components and their G-translates are included. This does not
require G to act on the other Y'_j: projection of a global boundary to
the E slot first gives the actual sum of local boundary Gysin maps.
Alternatively, the global delta is trivial on H² of all overlaps meeting
E, by the actual Theory285/286 overlap description, whereas alpha_i
are delta-anti. Hence every incoming boundary has zero e-projection to
E, whereas e(alpha_i)=alpha_i. No nonzero combination of the pair can
be a boundary. Higher-depth terms cannot conceal a cancellation.

Thus the ACTUAL composite

    L:span_Q(z_0,z_1) --cl_E--> eH⁴(E)
       --r_e^-1--> H_c⁴(X) --j_!--> H⁴(Y')
       --sp--> H_lim⁴                                 (7)

has kernel zero and rank-two image. On its image, Gr4 followed by the
eE-slot detector recovers alpha_i. If the inherited Gamma pairings give
(x,y), the coefficients are -(x+y)/2 and (x-y)/2. This is a detector
on the displayed image, not a projection from ALL nearby cohomology.

All maps after cycle class in (7) are MHS morphisms, and the source is
Q(-2)^2. Therefore the image is a PURE limiting Q(-2)^2, not merely a
graded subquotient. The canonical lifts (2)-(3) are the essential extra
input beyond a Gr4 rank computation. The local invariant-cycle sequence
gives N sp=0. These are monodromy-invariant underlying rational classes
for the base-changed R-family. A marking identifies them with two
independent rational classes of a chosen sufficiently small smooth fibre.

## 4. Smooth-fibre Hodge type and algebraic lifting remain separate

Theory286's contraction still kills both central cycles and homology
classes. Map (7) is different and does not factor through that contraction.
It supplies no relative algebraic surface and no Chow specialization
preimage.

The limit Hodge filtration is not the marked smooth-fibre filtration.
One must separately show the flat transports of L(z_i) lie in F²(t).
Even then, algebraicity needs actual cycles or a receiver-specific theorem.
Limiting Tate type, N=0 and central algebraic cycles do not supply either.

An exact hostile model illustrates the guard. On Q³ take the bilinear
form Q=diag(1,1,-1) and

    h(t)=(1+t², i(1-t²), 2t).

Then Q(h,h)=0 and Q(h,bar h)=2(1-|t|²)²>0 for |t|<1. They define a
polarized weight-two variation with H^{2,0}=C h(t), its conjugate
H^{0,2}, and the orthogonal H^{1,1}; transversality follows by
differentiating Q(h,h)=0. Its local system is constant and N=0.
The rational vector v=(0,0,1) is (1,1) at t=0 but Q(v,h(t))=-2t, so
is not (1,1) for t!=0. Twisting by Q(-1) makes a weight-four
limiting-(2,2) countermodel. This is a Hodge-variation guard, not an
assertion that this exact variation is realized by the octic.

## 5. Source scope, authority and reopening

Read-only source intake followed main's blind release. Virk,
2509.03700v2/source/clemens-schmid.tex:306-330,418-450,462-469, supplies
the support/nearby maps and the proper smooth-total unipotent comparison,
and explicitly distinguishes limit from smooth-fibre Hodge structures.
The local-invariant display at451-453 has an apparent support-index
mismatch with its own Proposition4 at418-421; we use the consistent
latter construction, not that display as a new index formula.

Dimca–Saito, 0810.4896v3/source/main.tex:359-389,503-519,941-945, identifies
the standard semistable first part of its weight sequence and records
strict weights and restriction/Gysin differentials. Its broader
quasi-semistable theorem is not applied with unmatched hypotheses: the
present model uses the identified smooth-total/reduced-SNC part.
Receiver-local all-stratum vanishing, compact-support inverse, cap identity
and injection are new written arguments, not quoted source results.
Exact digests appear in the companion.

The companion checks group cosets, inserted-ray intersection cones, E1
indices, coefficient maps and hostile Hodge identities. It does not
execute MHS, sheaf functors, toric cohomology, spectral comparisons or cap
products, and these are not Lean-verified geometry. Reopen for a changed
resolution/stratum list, changed action, integral coefficients, or an
actual filtered-period/relative-cycle construction. The residual is now
smooth-fibre filtered Hodge persistence plus algebraic lifting, not the
cohomological survival of the specified two-class pair.


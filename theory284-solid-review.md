# Theory284 solid — signed independent reconstruction of the native product

Reviewer: `/root/w38_search_review`, a reused instance previously responsible
for Wave38 search review, Theory284 sentinel/search, and the paid AC lane.
This role is independent of the solid author, but is conditioned on the
submitted manuscript and inherited Theory282/283 proofs; it is NOT a fresh
blind agent. Advisory verdict: accept the stated native normal-order product,
commutator ideal, quotient and underlying nonscalar unit at written-proof plus
independent-reconstruction authority. Root alone admits them.
`automatic_promotions=0`.

Reviewed proof SHA256:
`85b1d5d332e4ef373dd5eb5e6ed80788206b425c3b667186cded81838d74c5db`.
Author companion attempt001 SHA256:
`645e5f41dd8d875aac6f832a8b37bca54008dad258cb18f33223fc23c2f712b3`.
The exact dependency/source pins are retained in the companion review JSON.
I read the complete submitted proof and companion implementation, the
relevant inherited actual-counit, centralizer and canonical-j arguments,
the complete 162-line native-duality source, and the precise WPR comparison
and principal-torsion anchors. I did not replay the author's finite tests.
Those tests cannot resolve the native realization question; the review below
reconstructs that argument rather than treating the printed passes as proof.

## 1. Injective objects and native duality really have different roles

The injectivity proof for `Tt(A)` is valid. B is noetherian. If a map from
an ideal I has t-torsion image, finite generation supplies one exponent N.
Stabilization of `(I:t^r)` supplies r0, and
`I intersect t^(r0+N)B subset t^N I`. Thus extension by zero to the latter
principal ideal is well-defined. Extending into the coinduced injective
`Hom_Z(B,A)` gives an element annihilated by that same power of t, hence an
extension inside its torsion part. The coefficient-dual basis identifies
the torsion part with the specified lowering-action `Tt(A)`. No exactness
of an uncontrolled infinite direct limit is being assumed.

The divisible groups Q, Q/Z and Q2/Z2 therefore give bounded injective
models of `Tt(Z)[-1]` and `M[-2]`. These are used to compute DERIVED MAPS.
They are not claimed to lie in the project's native-duality source class.
That separate guard is checked on Tt(Z) and M using bounded free resolutions.
The source lemma at general_solid.tex:38-54 allows arbitrary-rank projectives,
so the countable free resolutions do satisfy it; compactness is not being
mislabelled finite-rank dualizability. Shifts agree with the inherited
`E_t=D_B(Tt(Z))[1]` and `U=D_B(M)[2]`.

Full faithfulness identifies enriched maps and their composition, not just
the cohomology groups. Replacing the guarded ordinary objects by bounded
injective resolutions thus gives an equivalent two-object dg model; taking
the dg opposite is the correct variance. The opposite carries the Koszul
sign for homogeneous reversal. This is enough to preserve the native
composition data that the old bimodule-only argument lacked.

## 2. Mapping-table reconstruction and the decisive strict zero

In ordinary complexes, `J_R` has Q-torsion coefficients in degree1 and
Q/Z coefficients in degree2, with differential `-pi`; `J_V` has M in
degree2. Consequently native `C_RV` is ordinary `Hom(J_V,J_R)` and native
`C_VR` is ordinary `Hom(J_R,J_V)`. The latter has differential `+inclusion`
from degree0 to degree1, while the endomorphism differential on pairs is
`(a,b) -> b-a`. These signs match the manuscript.

For coefficient maps, `Hom_Z(Q,Q/Z)=Af`: each primary component is encoded
by a p-adic number; landing in Q/Z's direct sum for every rational argument
means integrality at almost all primes. The exceptional primes may vary
with the coefficient of a formal series. Coefficientwise `Af=Q+Zhat` gives
the asserted surjection and kernel C in the RR complex. Every t-localized
series has one finite lower t-bound; nothing introduces unbounded negative
t-exponents across primes. The same torsion-kernel argument gives the
Q2 and Z2 entries in RV, VR and VV.

I checked the actual endpoint composition rather than only its degrees.
`r_b:R->V` is, in the ordinary opposite, the 2-primary inclusion into I1.
`l_x:V->R` is supported on I0. Hence `r_b l_x=0` ON COCHAINS. The reverse
`l_x r_b` is the adelic degree-one cochain supported only at prime2. Also
`r_b c_d=bd` and `d c_d=l_d`. No Koszul minus is lost in these products
because one factor has degree zero. These identities establish the strict
zero and the primitive used by the new construction.

## 3. Central localization and the actual quotient bridge

An integral series acts locally finitely on each t-power-torsion ordinary
source. Every B-linear cochain commutes with that action. This gives STRICT
central C-linearity, not merely centrality of H0. Compactness of both native
source objects permits central t-localization of their mapping complexes.
After this, localizing at `S=C minus {0}` similarly computes the native
mapping complexes of R_k and V_k. Neither step t-localizes the ordinary
torsion objects, and neither step inverts noncentral elements of L in E.

The critical realization at manuscript:221-234 is justified by the actual
cellular adjunction, not just a comparison of dimensions. More explicitly,
the dg algebra A=`End(R_k)` has its central unital quasi-isomorphism
`k -> A`. The derived bar tensor of RV and VR over A computes
`RHom(V_k, R_k tensor_k L)`. Here it is V_k's compactness (already established
for BOTH objects), together with exactness, that moves Hom through this
copower. Thus its augmentation to `RHom(V_k,V_k)` is exactly the actual
counit map, and its cone is `RHom(V_k,W)`.

The quotient adjunction identifies the latter with `RHom(W,W)`. Adjoining
a contraction e of degree -1 with de=1 gives that same bar cone: the
word-length differential contracts adjacent arrows with their actual
composition and supplies the counit augmentation. The induced functor to
the native quotient preserves concatenation. Over k the bar terms are flat,
so no missing derived flat replacement invalidates this comparison.
Consequently it is a quasi-isomorphism of the relevant mapping model,
compatible with product, not merely an additive H0 isomorphism. W is
unchanged by central localization because the inherited theorem makes every
s in S invertible on W.

Minor expository precision for root: manuscript:228 names R_k compact while
applying Hom(V_k,-). The surrounding proof already establishes V_k compact
at:204; the expansion above makes its exact use explicit. This is not a
missing hypothesis or a mathematical blocker.

## 4. Both cofinality recurrences and the new coefficient regime

The coefficient splitting `H=D0+G` is legitimate with coefficientwise
dyadic denominators and one common lower t-bound. A dyadic rational that
is 2-integral is an integer, proving `D0 intersect G=C`. Replacing G by
`Z[[t]][1/2,1/t]` would break this argument; the manuscript does not do so.

For nonzero f in D0, first remove t-order. With `f0=2^v u`, the displayed
recurrence has `q0=u^-1` and each later q_n in Z2 because its numerator is
divisible by 2^v. Thus q is a unit, `fq=c` is integral and nonzero, and
`1/f=q/c` is obtained by CENTRAL C-denominators. This includes v=0 and
arbitrary, not finitely approximated, 2-adic coefficients.

For G, powers of t and 2 are units. Normalize the constant term to a nonzero
odd integer m. Multiplication by m is bijective on the Prüfer group
`Z[1/2]/Z`, allowing the stated q_n; q0=1 makes q a formal unit and gq is
an integral nonzero series. This proves `S^-1G=Frac(G)=T`, without uniform
2-denominator bounds. Therefore `S^-1D0=L`, `H=L+T`, and clearing CENTRAL
denominators in a common element proves `L intersect T=k`. None of these
facts follows merely from native invertibility; they have been proved here.

## 5. Phi signs, normal multiplication, ideal and units

Since `r l_x=0`, `Phi(x)=[r e l_x]` is closed. The Leibniz calculation
`d(r e c_ell)=ell-r e l_ell` gives Phi(ell)=ell, with the stated plus sign
in the counit boundary. Strict right multiplication gives
`Phi(x)ell=Phi(x ell)`.

The proposed `k_g=(-g;0 at2,-g at odd primes)` is an ACTUAL degree-zero
RR cochain: dyadic coefficients are integral at every odd prime, and -g
lies in Q((t)) even without bounded denominators. Its differential is
the prime2 cochain `l_g r`, while `r k_g=0` and `k_g l_y=-l_(gy)`.
The signed Leibniz identity therefore reads

    d(r e k_g e l_y) = -Phi(g)Phi(y) + Phi(gy).

This proves multiplicativity for g in G and then T by central denominators.
Phi(1)=1 and W is nonzero, so the resulting field map is injective.
No multiplicativity of Phi on arbitrary H is being assumed.

The comparison of `0->k->T->H/L->0`, tensored with L, and the ACTUAL native
boundary sequence proves eta is a vector-space isomorphism with the exact
stated boundary. The product formula follows by moving the middle scalar
using `Phi(u)m=Phi(um)` and splitting um in L+T. Changes of splitting are
precisely k and cancel by tensor balancing. This checks the full formula,
including its noncommutative normal ordering; it is not the usual tensor
product algebra law.

The coefficient multiplication chi is therefore a surjective algebra map.
The inherited canonical-j theorem says `j(J)` is the span of all scalar
commutators, and chi kills that span. Conversely chi(f)=0 forces its
boundary into J; subtracting its canonical j-lift leaves a scalar with
chi zero, hence zero. This proves `ker chi=j(J)` and actual ideal closure.
It is stronger than, and does not follow from, the inherited bimodule
alone. Products in this ideal are computable from the new normal law; no
square-zero assertion is made.

The series h has constant term1 and dyadic coefficients, so its formal
inverse remains in G. The inherited affine valuation bound excludes h
from L. Thus Phi(h) is an ACTUAL nonscalar unit with the specified inverse,
not a unit in a hostile ordinary model. The F-linear restriction is also
correctly narrower: projecting lifts by the existing separability
idempotent preserves chi, proving surjectivity and canonical ideal closure
in E1. There is no unjustified T embedding into E1, or F-linear unit claim.

## 6. Source correction and residual authority

The read WPR theorem at 2002.04901v5/main.tex:1201-1218 compares two derived
completion constructions for the same ring, ideal and module complex;
the principal criterion at:1543-1549 is bounded torsion. Neither supplies
localization/completion commutation. The manuscript's correction is accurate
and its native counterexample is retained, not overridden by that source.

The finite companion receipt reports 1716 rational splits,780 D0 associates,
130 G associates,13 inverse coefficients and11 malformed-input rejections,
plus formal dg-word signs. I verified its pins and read the code, but these
remain finite algebra checks, not execution or formal verification of native
categories, infinite adeles, arbitrary transcendental coefficients or h.
This review introduces zero extra native calls and no rerun of old searches.

No substantive blocker found for the manuscript's stated claims. Remaining
debt is stronger unit/ideal structure (including nilpotence), F-linear
nonscalar-unit production and geometric/perfectoid realization. No H scalar
action, global benchmark discharge, Lean native-category theorem, changed
atlas/grammar record or automatic promotion is inferred.

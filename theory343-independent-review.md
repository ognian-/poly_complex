# Theory343 — fresh independent skeptical review

Advisory review at foundation HEAD
`f15b1c50c96c401e3232a5c4019dfb87cc44d49b`, after the root's release. Scope:
the module transport, all-section torsor, nonflat truncation, joint Schur
wall, Fox/Mellin model, and subsequently requested native4D §§3–4. Root
also requested review of its source-prompted pointed square-zero addition.
The reviewer changed only this packet, its JSON companion and the review-only
script `apoly/theory343_review.py`. No author file, atlas, grammar or commit
was changed by this reviewer. `automatic_promotions=0`.

## Verdict and exact scope

No substantive mathematical defect was found in the reviewed written
arguments under their stated native guards. This is not another vote for
automatic promotion, nor a replay of the old campaigns. Necessary old
inputs were read to identify the actual coefficient actions, Smith classifier,
fixed heat realization, strict force independence and remainder premises.
Their historical suites were not rerun. The new receiver suites passed:
15 module tests and 11 joint-wall tests. The geometry author's suite was
read, but this reviewer used a separate reordered-stage control rather than
reexecuting that entire suite.

One small geometry wording defect was communicated to root: the five-term
pentagon has three internal terms and two outer terms, not four internal
terms. The final pinned text now says three. This never changed the formula
or the computation.

## Module mathematics reconstructed independently

For `D'T=PD` with actual two-sided R-linear inverses, restriction of T gives
the kernel map, restriction of P gives the image map, and `[v] -> [Pv]` is
well-defined on the cokernel because `PDu=D'Tu`. Their inverses restrict and
descend likewise. This proves the intrinsic transport; equality of field
dimensions would not prove the required arrows. Composition of transported
sections follows from ordinary matrix composition with the reversed target
inverse order, not from equality of independently selected Smith sections.

If `DSD=D`, put `E=DS`. On the image, E is the identity. A section difference
h extends as `H=hE`; then `DH=0` and `HE=H`. Conversely these conditions
recover exactly a map from the image to the kernel. Thus
`T_H=I+HD` has inverse `I-HD` and, for every image section s,
`T_H s-s=HDs=h`. A nonzero h therefore fixes no section. This all-sections
claim is valid even though a single ambient extension need not translate by
the same whole matrix H on vectors outside the image.

A fresh hostile makes the distinction explicit. For `D=diag(1,0)` over
`F2[x]/x^2`, there are 64 ambient matrices S with `DSD=D`, but just four
image-section classes. There are 16 matrices with `DH=0`, only four of
which also satisfy `HE=H`. All 12 merely off-image directions are rejected
by the native torsor receiver. Translation by `(0,x)` moves all 64 ambient
extensions on the image, while for some extensions the global matrix
difference is not the fixed H. No off-image parameter is counted as a
torsor direction.

The independent classifier used actual coefficient field matrices and x
actions, then computed kernel/image/cokernel x-power ranks. It did not use
Smith to obtain its expected answers. It checked 209 fresh rectangular
presentations: 64 of size1x2 over `F2[x]/x^3`, 64 of size2x1 over that ring,
and 81 of size1x2 over `F3[x]/x^2`. Another 144 typed squares range over
ell=2,3, B=1..4, six rectangular/square shapes through4x4, and three fixed
seeds. There are 123 applicable section-composition checks, including
nontrivial target maps, independently reconstructed inverses and actual
transported matrices.

Nonflat reduction was independently checked for `D=x` over `F2[x]/x^3`:
its image length2 reduces to image length1 at b=2 and zero image at b=1;
its kernel length1 persists in the profile but the reduced ambient kernel
has different realization. All eight scalar extensions fail `DSD=D`
upstairs. More concretely, at b=1 the tensor of `(x)` is `(x)/(x^2)`, a
one-dimensional module whose induced map into the reduced ambient target
is zero, whereas the image of the reduced D is zero. The natural map on
tensoring the original kernel `(x^2)` into the reduced source is also zero,
whereas the reduced kernel is the whole field. Cokernel base change remains
right exact. This supports exactly the written non-lifting guard.

The pointed square-zero addition is mathematically valid. Expansion of
`(r,v)(s,w)=(rs,rw+sv)` shows that every R-linear map induces an algebra
map preserving both inclusion and augmentation. Conversely those two
structures force a map to have form `(r,v)->(r,f(v))`, and multiplication
by `(r,0)` forces f to be R-linear. Sections therefore correspond over
`R plus im(D)`, not the whole ambient target algebra. A new population of
4096 products over `F2[x]/x^3` independently checks the nonunit map
`v -> (xv,0)`. This is source-prompted composition as stated in the author
record, not retroactive search-first origin of the preceding module proof;
the historical source declarations were not re-audited in this review.

## Joint Schur wall and its analytic limits

The determinant -1 basis is invertible for every complex epsilon, so the
same exterior forcing measure and Delta survive exactly. Write
`F=t^-4(b0|epsilon|^2+q0 t)`. The diagonal remainders are bounded by a
common constant times `sqrt(t)*F`. Weighted AMGM gives

    2|epsilon| K t^-3/F <= K sqrt(t)/sqrt(b0 q0).

Thus one epsilon-independent small-time interval makes the denominator
relative error at most1/2; inversion and the inherited Delta remainder
give the stated uniform Schur law. Uniformity is in this force-basis
parameter on one fixed operator/domain, not in metric, cutoff, Abel
parameter or boundary changes.

117 synthetic positive-definite Gram controls cover real, imaginary,
mixed-sign and arbitrarily large diagnostic epsilon choices. These are
conditional premise stresses, not actual Abel coefficient extraction.
A useful counter-control keeps exact EB and EQ and
`Delta/(b0 q0 t^-7)=1-sqrt(t)/(b0 q0)`, but replaces the required cross
bound by `C=t^-13/4`. On `epsilon=sqrt(t)` the Schur error divided by
sqrt(t) grows without bound. Hence the stated `C=O(t^-3)` guard cannot
be silently weakened even if the determinant leading remainder survives.

The diagonal exponents follow from comparing `|epsilon|^2` with t. They
describe a changing force family. They are not an ordinary spectral
exponent for one fixed new force or a supplied positive Schur spectral
measure. Fixed nonzero epsilon still has threshold3; epsilon=0 has
threshold4. Constant basis transport preserves the exterior measure, not
the first-force denominator.

The beta substitution proves the Mellin identity of `1/(1+u)` in exactly
`0<Re(w)<1`. Holomorphic domination and vertical gamma decay justify
inversion there with the stated real-positive branch. This identifies the
leading scaling kernel's Fox packet, not the actual full Schur function.
45 integer moment coefficients were independently reconstructed by
polynomial division of `t^(k-4)` by `t+z`, rather than by replaying the
author's recurrence. Eight complex/boundary receiver observations preserve
the model-versus-actual and fixed-measure guards.

The actual local-moment singular coefficient is justified, but its compact
interval premise should stay explicit. For any fixed delta>0, inherited
heat smoothness gives finite `max_[delta,1] ||heat B||` and strict
independence gives positive `min_[delta,1] ||heat Q||`. For sufficiently
small |epsilon|, the reverse triangle inequality bounds
`||epsilon heat B+heat Q||` below by half that latter minimum. Delta is
bounded on the same compact interval. Thus the actual Schur integral on
`[delta,1]` is uniformly bounded as epsilon->0. On `(0,delta)`, the
relative remainder is at most `C sqrt(delta)` times the model integral.
Divide by `z^(s-4)`, first send z->0 and then delta->0. This proves the
lower-order remainder for real3<s<4 without inventing a full gamma packet.
Small-time asymptotics alone, for an arbitrary unrelated family, would not
provide that compact-interval bound. No numerical cutoff integral is
supplied by this review.

After this observation was delivered, root added the explicit compact-interval
argument to the pole proof, using a fixed admitted upper endpoint t0. The
final JSON pin includes that clarification; the original reviewed pole pin
is retained in revision history. The same argument on `[t0,1]`, if the local
integral is extended to1, is bounded and does not change the singular coefficient.

## Native4D recursive Q and pentagon S

The Hom recursion is correct: for a degree-r cycle C, the proposed filler
uses `h(C+(-1)^(r+1)F∂)`. Taking a boundary and applying the face equation
cancels the two input-boundary contributions. Positive carrier degree
licenses local contraction, not global acyclicity. For J, r=1 gives the
plus input term; for Q, r=2 gives the minus input term; for S, r=3 gives
the plus recurrence with Hom differential `dS-S∂`.

The full-right bracket signs in the written formulas are consistent.
The five pentagon terms combine to `-epsilon ∂[m0,m1,m2,m3,m4]`.
After matching this `(3,4)` component with `dS`, the residual on a4-input
is a carrier-supported cycle with only bidegree `(4,3)`. Its `(3,3)`
boundary at the base face deleting the least vertex has coefficient
exactly its right3-chain. Disjoint full-lift vertex sets let this be read
sheet by sheet, so the whole residual vanishes. This establishes the
full equation; equality of the full-right component alone would not.

The fresh reordered witness doubles y,w,x,z and uses seam axis word
z,x,w,y. Its actual base cell is `(0,6,60,62,80)`, index82, with full
source cell `(518,554,555,771,777)`. Review-local signed tensor/Hom
boundaries check all31 face-closure Q equations, all31 S equations and
all31 pentagon cycles. The explicit formula is `S=-tau tensor sigma` and
Pi has all10 tensor-boundary terms. Q on this4-input has three `(3,4)`
and three `(4,3)` terms. Keeping only the full-right terms leaves25 exact
residual terms in its Hom equation. The five route ASTs have five distinct
values at this one top column.

The geometry constructor supplies reconstructible global meshes and lazy
map recipes; the execution receipt checks an addressed slice. These are
different claims. Distinct slice values prove distinct full maps; equal
slice values do not prove equality and must not collapse global routes.
The review materialized1519 kernel-column addresses, but does not promote
them to exhaustive global Hom-column coverage. Local top boundary
injectivity does not apply globally: the fundamental4-cycle tensor square
is a nonzero degree8 global cycle.

## Residuals and reopening

Written guarded arguments, new exact finite controls, inherited analytic
premises, and any separate Lean kernels remain different authority classes.
The review does not certify arbitrary covers, arbitrary-dimension higher
functors, solid/completed realization, global map equality from slice
grouping, numerical cutoff coefficients or a positive actual Schur measure.
All standing benchmark hard gates remain unchanged.

Reopen after a change to actual coefficient actions, Smith implementation,
heat remainders/operator domain, carrier contraction/signs, indexed lift
rules, or the authority schemas; or after a concrete counterexample. The
strongest successors remain guarded nonisometric heat transport and the
typed arbitrary-dimension carrier hierarchy, not unbounded conclusions
from these bounded receipts. Complete file pins and commands are in the
JSON companion.

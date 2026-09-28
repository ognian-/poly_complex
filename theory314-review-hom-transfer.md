# Theory314 independent review — complete Hom and separate scalar transfer

Reviewer: the Hodge/map-lane author, not the Hom/transfer producer. Baseline
`1e1f4b9be4e50ef5af3a9d0f988155d41af599a4`. Read both complete proof records,
companions, implementations and tests, the necessary Theory313 Hom
contraction/native-client proof, and the actual mirrored
`2609.21034/source/DB-Massey.tex` lines623–742. No producer, atlas, grammar,
source mirror or publication file was edited. `automatic_promotions=0`.

Verdict: the stated bounded rational mathematics passes. The Hom claim is
complete at fixed f1=id, not a selected f2 slice. The scalar transfer is
independent of the noncommutative native client and does not acquire MHS
authority. An additional false printed Bernoulli recurrence and a typed
summation-range correction are recorded below; neither invalidates the
independently reconstructed producer formulas. This review is advisory,
not an automatic promotion or full-paper erratum.

## 1. Hom completeness, equations and logarithmic coordinates

The four arity equations at `theory314-hom.md:58` are the corestriction of
`B_T F=F B_S` for strict source/target with identity f1. The binary target
has exactly the partitions (1,n-1),(n-1,1) and the displayed remaining
partitions (2,2), (2,3),(3,2); no higher target operation or block is omitted.
Source binary insertion carries the shifted prefix sign, whereas all
f-blocks have degree0. Once lower equations hold, square-zero source and
target coderivations give closedness of the next residual.

The complete Hom contraction has
`delta H+H delta=1-IP`. For any solution, `z=f_n-HR_n` is closed and
`z=IPz+delta Hz`. Thus all homogeneous theta coordinates and every exact
gauge are indeed retained, while the recovered gauge is only one
representative of a redundant parameter. The coordinate counts are raw
graded Hom counts, not dimensions of the joint solution space. The sparse
native H realizes both terms of the inherited Hom homotopy, including the
output projection and earlier-input projectors. There is no unnoticed
replacement of the active source/target differential by zero.

The all-arity F0 support proof at `theory314-hom.md:99` is valid: source
binary outputs cannot enter a support slot labelled a or b, higher outputs
are u with u*u=0, and only u*b=v remains in the target. Ordinary source
differential insertions also cannot enter an a/b support slot. This proves
the displayed all-finite-arity basepoint independently of finite testing.
Its inverse Taylor components really are negatives above arity1 because
nested supported higher maps vanish.

The logarithm argument at `theory314-hom.md:132` is sound on each finite
conilpotent truncation over Q. G-id and a zero-unary coderivation lower
length, so all series terminate. The identity
`exp(m log G)=G^m` at every nonnegative integer m makes the coalgebra
identity a polynomial identity in m; differentiation at0 gives the
coderivation law. Exponential and logarithm preserve commutation with B.
Consequently F0 times the exponential identifies all comparisons with the
linear centralizer kernel. This relies on the supplied invertible F0 and
fixed identity linear part; it is not arbitrary strictification, a theorem
over Z, or a varying-f1 moduli result. Calling this locus intrinsically
nonlinear would be wrong; the producer explicitly avoids that claim.

Implementation nuance checked: after the first multiplication, powers of
Z need not be coderivations. Nevertheless the producer's insertion routine
correctly computes their corestrictions followed by the genuine rightmost
coderivation Z. The logarithm separately composes full coalgebra maps, not
Taylor components independently.

I reconstructed the full bar-operator exponential independently by
applying Z at every contiguous subword and summing its actual operator
powers. For an arbitrary nonclosed Z with nonzero components in arities2–5,
it agrees with the coalgebra extension of the producer Taylor exponential
on1493 words of length1–5, including active u/v inputs. This is an exact
implementation control, not the proof of the general logarithm theorem.

## 2. Nonlinear witnesses verified as polynomials, not interpolation

A fresh coefficientwise calculation over Q[s] keeps each coefficient as a
full native Hom map. It reconstructs the full F0 exp(s C2) coefficients,
recovers all SDR theta/gauge coefficients, and verifies zero morphism
defects through arity5. With theta3 prematurely zero, the reviewed
projected arity4 coordinate is exactly s^2. With the recovered theta2,
theta3 and all gauges but theta4 prematurely zero, the reviewed arity5
coordinate is exactly -s^3/2. No finite list of scalar samples is used to
infer these identities. The reproducible review scripts and outputs are
embedded in the companion JSON.

These are genuine lower-choice failures in f-coordinates, compatible with
the linearized full moduli. They neither restrict the chart to those
examples nor prove intrinsic singularity. The negative transferred source
remains blocked at arity3 for every allowed f2 by the inherited independent
ac and -bc detectors; no arity4/5 source truncation is smuggled past that
first failure.

## 3. Scalar contraction and source audit

The interval formulas give pi=id, d eta+eta d=ip-id and all side conditions
on the full rational polynomial algebra, by direct integration. The native
homotopy is h=-eta. Comparing the split recursions, including the degree
1-j of the right source lift, gives the stated sign bridge

    b_n=(-1)^(n+sum_j (n-j)|x_j|) s m_n^src, n>=2;
    b1=-d.

The source coefficient corrections are valid in this declared scalar
receiver. From b2=(t^2-t)/2, integral b2=-1/12; the printed source740
instead yields0. The k-ary root sees b(k-1), as source704–710 itself
shows, not the b_k printed at738. Thus the corrected coefficient is
`(-1)^k B^-_(k-1)/(k-1)!`, and the printed663 ternary coefficient
-1/180 cannot be used. The exact native values +1/12,0,-1/720 and their
source/native sign changes are consistent with the complete identities.

### Additional source correction retained by this review

Source733 prints

    B^-_k = -sum_(s=0)^k binom(k,s) B^-_s/(k-s+1).

This identity is false, independently of the errors at738/740/663. At
k=2 the left side is1/6 and the right side is
`-(1/3-1/2+1/6)=0`. The correct upper endpoint is k-1:

    B^-_k = -sum_(s=0)^(k-1) binom(k,s) B^-_s/(k-s+1), k>=1.

Equivalently `sum_(s=0)^k binom(k+1,s) B^-_s=0`. The producer's
`bernoulli` function uses this correct recurrence, so its computations do
not import the printed false identity. This finding supplements, rather
than retrospectively rewrites, the producer's two operation-index
corrections. The companion independently evaluates the k2 counterexample.

Also, source681/703 display a split sum through i=k although only
eta*p1=id is defined, leaving p0 undefined. The implemented and mathematically
typed recursion sums over the nonempty splits 1<=i<k. This is the intended
well-defined interpretation, not a literal execution of the printed range.
No additional mathematical operation is supplied to make a p0 term legal.

The full mixed-Hodge diagram, filtrations, rational/complex splitting and
DB-to-relative-cyclic comparison were not reconstructed. The finite
commutative scalar receiver and noncommutative14D Hom receiver remain
separate. No geometric cycle or benchmark discharge follows from their
shared use of homotopy transfer.

## 4. Checks, boundaries and handoff

Both focused suites were rerun for this explicit independent audit:
14 Hom tests and7 transfer tests passed. This includes the3770 complete
binary/ternary degree-zero contraction controls, full sparse exhibited
arity4/5 families, exact-gauge changes, exp/log inversion and hostile guards.
The transfer receipt independently covers363 coderivation-square,
1278 shifted-shuffle,360 sign-conversion and351 source-formula checks.
The companion pins the exact reviewed source and producer bytes and
contains the two additional review programs (Q[s] and full-bar checks).

No independent joint-centralizer basis or its dimension was computed;
136096 raw fifth-component coordinates were not exhaustively replayed.
The complete moduli result rests on the SDR/logarithm proofs, not those
finite controls. No new Lean compilation was performed; the source's
selective centralizer formal kernels must retain their separately recorded
scope and cannot certify the geometric source or all tensor-sign claims.

Main integration may accept the bounded mathematical claims with the
additional source corrections linked to this review. The source-facing
records should not describe the printed Bernoulli recurrence as valid or
the split recursion as literally well-typed as printed. No producer
mathematical repair is needed for the formulas and code reviewed here.

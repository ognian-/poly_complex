# Theory314 — independent review of metric and source-linked receivers

Verdict: **PASS with scope** for the named metric, filtered, finite and
weight-two quotient claims. No blocking mathematical gap was found.
This is a bounded independent review, not authority by test counts.
The reviewer owns the separate Work2 geometry lane, not these producers.
No producer, source mirror, atlas or grammar was edited.
`automatic_promotions=0`; the parent owns integration.

Baseline commit: ce8e4c6379ad3306f962720e7da13d6ad492826e. The companion
JSON pins the checked proofs, code, tests, active v2 receipts (filtered
remains v1), and mirrored source files. It also freezes the independent
calculation, which did not import any producer, separately from receipt
replay and the eleven existing tests.

## 1. All-integer metric family

Receiver anchors: theory314-metric.md:19 (identity and periods), :46
(complete fibre parameterization), :53 (uniform bound), :76 (spectral
scope); apoly/theory314_metric.py:31, :43, :48, :75.

The positive principal minors are A:(48,704,12800) and G:(8,16,32).
Thus the stated completion of the square really is positive definite.
Since Av=alpha b and b^t v=1, the correction is exactly the squared
distance from nv in the A metric on the integral fibre. Translation by pv
is an integral fibre bijection. Correction zero is equivalent to nv being
integral; hence any integer period must be divisible by the least such p.
This proves both the unbounded boundary quantifier and minimality of the
displayed periods. It does not merely fit a finite table.

Each chosen port has a literal unit coordinate, so solving that coordinate
gives the whole integral fibre. For H positive definite, rounding both
free coordinates bounds the correction by tr(H)/4+abs(H12)/2, and
det(H)/tr(H) is a valid lower bound for its smallest eigenvalue.
The code's extra one-unit margin around the floor-centered box is safe.
Integer floor division at the anchor is exact because the divisor is +/-1;
the v2 implementation introduces no floating arithmetic there.

I independently enumerated all residue fibres using a different bounding
shape: complete the square inside the binary quadratic form,

    H11 (d1 + H12*d2/H11)^2 + det(H)*d2^2/H11.

An independently rounded feasible state supplies U. The second term
bounds d2, then the remaining U bounds d1. This exact Schur-ellipse
enumeration agrees with every minimum and every minimizer in the frozen
receipt, including all ties:

| Port | Minimal period | Residue fibres | Total minimizers | Maximum tie |
|---|---:|---:|---:|---:|
| coupled | 76 | 76 | 87 | 2 |
| x1 | 5 | 5 | 5 | 1 |
| x2 | 59 | 59 | 59 | 1 |
| x3 | 22 | 22 | 25 | 2 |

The pencil determinant is -32(z^3-24z^2+176z-400). Independently computed
adjugate responses agree and all have reduced cubic denominators.
This establishes equal visible mode COUNT, not equal response functions,
isospectral-port indistinguishability, arbitrary-port optimization, or a
new CW realization. It supplies no new staged Schur pivot-domain theorem.

Cheap falsifiers retained: dropping the embedded integral lattice or
port changes the problem; equality of mode counts cannot recover these
different arithmetic periods. Removing positive definiteness would break
both the zero-correction argument and the finite enumeration bound.

## 2. Filtered bracket and singular approach memory

Receiver anchors: theory314-filtered.md:12, :27, :36, :48, :60;
apoly/theory314_filtered.py:13, :18, :28.

The Heisenberg vector-field bracket and bilinear central cocycle give
an actual Lie algebra and associative group law. Weighted dilation is an
automorphism for nonzero t and an endomorphism at zero. Ordinary
pullback dilation instead multiplies the central cocycle by t.
The determinant t^4 is a homogeneous volume exponent; the manifold is
still three-dimensional. A Lie-algebra section of the horizontal
quotient would send its commuting basis to X+lambda Z,Y+mu Z, whose
bracket is Z, so no such section exists. This does not prohibit a smooth
section of the underlying trivial bundle.

For the Grushin module, X,Y are a free local module basis: if fX+gY=0,
then f=0 and xg=0, forcing the smooth germ g=0. Thus both survive in
F1/mF1 at the singular point. Z survives in F2/(F1+mF2); the relation
Y=xZ does not kill Y in degree one because Z is not in F1 there.
These are germ-module fibres, not pointwise image ranks.

For t>0 the presentation anchor has kernel represented in the Y,Z plane
by [t:-x]. Taking x=a t realizes Y-a Z and x=sqrt(t) realizes Z.
Compactness of the projective line and the displayed formula prove
exhaustiveness of the RP1 limit fibre. For a general line
L=span(pY+qZ), [X,L]=span(pZ); its failure to lie in L is measured by
the determinant p^2. Over R, L is an ideal exactly when p=0.
Thus the finite-slope fibres are homogeneous spaces, not quotient groups.

Exact source attribution matters here: 2609.29331 explicitly gives the
Baouendi-Grushin germ fibres at source lines229–245, its projective
kernel-limit fibre at376–410, and brackets/non-normality at787–810.
Our N=2 construction swaps the source's coordinate names and independently
checks that specialization. It is not a newly discovered source theorem.
Source line48 promises the geometrical part; the full pseudodifferential
calculus is not imported. No analytic domain, measure, heat kernel,
fractional cell, trace dimension or native Hodge producer follows.

The certificate uses symbolic exact SymPy inputs. The internal group()
helper's Python division is not reviewed as a general exact-arithmetic
API for arbitrary raw numerical inputs; only its symbolic certificate
and stated geometric proof are claimed.

## 3. Finite escape census and exact trace guard

Receiver anchors: theory314-finite.md:8, :18, :26, :41, :46;
apoly/theory314_finite.py:5, :17, :21.

Independent factorization gives leading coefficient e^2, constant
coefficient -e-1 and discriminant e^4(e-1)^2. Therefore precisely the
named guard e outside {0,1,-1} gives three distinct nonzero roots.
The Newton-segment Minkowski sum has Euclidean area3; both summand areas
are zero, so the lattice-normalized BKK mixed volume is3 with the
standard two-polynomial convention. This count is also proved directly
by the factorization, without requiring genericity from BKK.

At e=0 the cubic degree drops to one. In the coordinate u=ex the initial
polynomial u(u-1)^2 has one nonzero support point but two branches there;
the branches u=1 and u=1+e have different next coefficients.
Their original (x,y) valuations are both(-1,-1). The literal
factorization proves accounting3=1+2, not just a heuristic tropical count.

The important source non-application is genuine. Alt.tex:1633 and :1662
require the specialization to have the SAME Newton polytopes, with only
interior monomials possibly missing. This family loses the x^3 endpoint
at e=0, and its e dependence is not the specified generic straight-line
homotopy either. The receiver is an independently proved adaptation of
the accounting idea, NOT an instance of that bookkeeping lemma.

For u^3-3u=t, the regular total space is the complex line minus finitely
many points, so the degree-three cover is connected. Its two simple
critical points have distinct values +/-2; loops generate transpositions
and transitivity forces S3. Independently, the critical resultant is
27(t-2)(t+2). On a simply connected regular base a nonempty proper
subset trace is one branch or minus one branch. Substituting an affine
branch gives a coefficient ideal equal to(1); hence identically affine
trace really characterizes the whole nonempty fibre in this example.

This is a whole-function condition on consistently continued local
branches, not a single sample or jet. The branch through u=0 at t=0
has value0 and second derivative0. The opposing pair for u^4=t has
identically zero trace and is the retained cyclic-monodromy hostile.

Restricted-monodromy source main.tex:829–840 allows more general
one-swappable or 2-transitive hypotheses, and :877–882 states a guarded
restricted-cover theorem. Therefore “S3 is sufficient here” is sound;
“full symmetric is universally necessary” is not claimed. No finite
parameterization of all algebraic cycles, numerical sample-completeness
algorithm, or generic monodromy algorithm follows.

## 4. Quotient realization is exactly weight-local

Receiver anchors: theory314-quotient.md:9, :16, :22, :27, :34;
apoly/theory314_finite.py:44, :67.

The invariant ring has generators u=x^2,v=xy,w=y^2 and relation uw-v^2.
The weight-two image of quotient Kahler differentials has the full
three-column matrix displayed in the receipt: no positive-weight
coefficient can appear at this weight. Its rank is3 in the
four-dimensional invariant space. The row(0,-1,1,0) annihilates that
image and takes value2 on eta=x dy-y dx.

For the general form a x dx+b y dx+c x dy+d y dy, exterior derivative
is(c-b) dx wedge dy. Thus the three-dimensional closedness kernel is
exactly the image, with primitive a u/2+bv+d w/2. This independently
reconstructs the positive restoration law, not merely the hostile.
It is a Q/C characteristic-zero, homogeneous-weight-two statement;
the integer-coefficient API is a narrower exact executable receiver.

Off the origin the action is free and descent is etale; normality gives
the reflexive extension. Non-realizability at the singular point is
specifically Kahler non-realizability. Since d eta=2 dx wedge dy,
eta is not a cohomology class. The A1 polynomial positive control uses
k>=0, whereas its Gm Laurent version uses all integer k.

Source2609.21043 main.tex:512–518 defines fixed-point-free as free off
the origin and adds G nontrivial, dim V>=2 for the singularity assertion.
The small computation is independently valid and does not import a
claim that an everywhere-free quotient has this obstruction. It has no
identified relation to the unrelated logarithmic-sheet response.

## 5. Exact receipt and test validation

The entire canonical JSON output, including producer hash, was regenerated
in memory and compared with each active receipt: metric-v2, filtered,
finite-v2 and quotient-v2. All four agree. No module main or installer
was run. Eleven existing tests pass (metric5, filtered2, finite4).
Seven additional literal-type rejections pass. These are consistency
checks supporting, not replacing, the mathematical arguments above.

The only requested geometry wording check needed no edit:
theory314-geometry.md:48 already says every TOP flag contains the singleton
v. No old geometry receipt was changed.

No blocking repair is requested. Preserve the exact source hypotheses,
the named receiver scope, and the distinction between independently
checked specialization and a new theorem. Reopen if the lattice, port
set, filtration, coefficient/weight, family support, cover or active
receipt bytes change.


# Theory432 independent analytic and integral-history review

Advisory status: mathematical checks passed within the scope below; the one
public-interface rejection defect was corrected and independently rechecked.
Root remains the sole admission authority;
automatic promotions, native constructions and formal kernel proofs are zero.
This review used the final analytic seal SHA256
`e96dcf0595d7d6c8ad99ae2d7566e3ecfac8ed1b7f93b92f33daa8da6e391561`
and final integral-history advisory SHA256
`29e957e5f4c07d23422791c6b5f145afcba76fc663f849e8d47ceee93cb06d6f`.
The root opening remains OPEN-RESEARCH. The reviewer observed repository commit
`fa1d23d191586e33c0d8db9d8eb31b693553940f`; this is the review observation,
not a replacement for the campaign's pinned baseline. All 741 distinct file
references traversed in the two seals and selected source receipts match.

## Public guard finding and verified correction

`gamma_fisher_v1.py` accepts the structurally valid request alpha=4,
selection_shape=2 and normalizer_lower_bound=1/1000 under its rational parser,
then fails the independent normalizer certification with an uncaught
AssertionError. The CLI exits 1, emits no JSON and prints a traceback. A request
whose claimed lower bound is not certified must receive a typed rejection.
This does not refute the Fisher theorem or imply that the actual normalizer
is below the request: the implementation has only failed to certify the
requested bound. Evidence is in `selected-cli-calls-v1.json` and the three
`gamma-normalizer-too-strong-*` files. The threshold request alpha=5/4,
selection_shape=3/4 returns PASS with infinite full Fisher information; an
extra-field hostile returns the expected typed REJECT. Author files were not
changed by this review.

Root subsequently supplied the append-only
`root/runtime-corrections/gamma_fisher_v2.py` and service contracts version3.
The reviewer independently executed the same strong-bound request: it now
returns JSON REJECT with exit2 and no stderr, explicitly distinguishing failure
of this estimate from falsity of the true bound. The same alpha=4,a=2 with
the weaker1/1000000 bound returns PASS and finite Fisher information. The
correction and contract pins are in `gamma-correction-review-v1.json`.
There is no outstanding guard blocker if root integrates that corrected code
and contract; the original sealed analytic evidence remains immutable.

## DGR surface, divisor and original marking

The primary source was independently extracted and its printed pages
2978–2985 read at the exact normalization, equivariance, compactification and
tangent-action windows. The Laurent/Painleve action is x -> rho*x,
y -> rho^4*y. The actual substitution xi=1/x and
lambda=1/(x^2*y-x^6) therefore gives xi -> rho^5*xi and invariant lambda.
Both actual elliptic maps transform as X -> rho^2*X, Y -> rho^3*Y,
so their local parameter -X/Y has character rho^5. This matches the actual
projective tangent action at P, not merely an abstract order-six action.

The fresh algebraic reconstruction cleared the elliptic equations on both
(h,g)=(1,1) and (1,-2), retained the exceptional d=0 chart and verified the
three distinct nonzero tangent slopes. The rational inverse follows directly
from subtracting X0 and X1 and using Y0; it is valid on a dense open since
b0 differs from b1. Thus the product image is irreducible and its normalization
is the actual curve. Independent exterior-algebra multiplication gives
divisor square12 and the adjugate/cup pairing. It also rejects use of U alone:
GU preserves the original form, U with the divisor form does not. The original
Riemann form has Pfaffian -6 in the original real basis, independently
supporting the first-generator orientation reversal in the Gysin comparison.

The source surface proof is mathematically valid conditional on its explicitly
pinned source compactification theorem and the completed431 primitive Prym
embedding. Choosing P as zero makes sigma a group automorphism. Its primitive
sixth-root scalar differential implies sigma^2-sigma+1=0; sigma-1 is a unit.
The fixed normalization points therefore all map to P. Equivariance kills the
elliptic order-two and order-three factors: the respective annihilating
polynomials evaluated on sigma_A are nonzero isogenies, so their kernels cannot
contain a positive-dimensional connected image. Duality for the embedded Prym
then gives a quotient with connected kernel equal to that elliptic product.
Factoring the actual boundary map produces an isogeny phi. Birationality of both
normalizations makes the kernel translates distinct, and etaleness gives
phi*D as their reduced sum. The equation 12m=12m^2 forces m=1. These are a
source-scoped written argument and fresh exact algebraic calculations, not a
formal proof or an executed formula for phi's six projective coordinates.

## Infinite entropy, Fisher and cable domains

The faithful entropy construction is valid in the actual finite tracial
amplification. The block graph-norm proof needs no finite-dimensional ancilla
exhaustion: approximate by the reference state on all sufficiently high
central blocks. Each remaining perturbation is a genuine original coherence
eigenvector, and sum 2^-n lambda_n^2 is finite from lambda_n=O(n). This gives
the L2 generator domain, hence the L1 domain by finite trace and consistent
semigroups. Each block has support1 and r<=2sigma, so the countable state is
faithful, bounded and has relative entropy at most log2. There is no uniform
lower comparison.

The independent changed pair (7,63), at levels2,4,6, verifies the unequal-head
two-eigenvalue entropy formula and the lower bound. Analytically, Delta>=c*m,
so (m+Delta)/(m-Delta)>=(1+c)/(1-c)>=1/(2epsilon); c>=1/2 then gives the
stated production bound. After weighting, the lower bound is a positive
constant times lambda_n*(1-2^-n), and the sum diverges. Blockwise nonnegative
entropy losses and Fatou prove the infinite right entropy-loss rate without
assuming an integrable logarithmic derivative. The same finite-block/Fatou
argument validates divergence under fixed-marginal regularization. This is an
actual obstruction to the proposed infinite-dimensional extension of the
finite support criterion, not a refutation of that finite criterion or a
classification of the maximal logarithmic domain.

The Gamma source formulas28–38 independently support the positive
Gamma-times-Dirichlet-mean representation and the base density constant.
Jensen applied to the random probability measure gives all negative moments
of M, with first two bounds8/3 and128/3. These justify differentiating the
mixture near zero, the posterior-square estimate, and
x*s_selected(x) -> alpha+a-1. Combining the explicit global upper estimate
with the positive density asymptotic gives the exact full-score threshold
alpha+a>2 on alpha>1,a>0, including logarithmic divergence at equality.
The scalar score does not construct the missing original81 observer map.

The cable argument correctly starts in the closed form domain. For arbitrary
retained coefficient vector c, form Cauchy-Schwarz yields
||G c||^2<=a(Pc,Pc), hence the trace-energy bound. The spectral maxima of
lambda^(m+1) exp(-t lambda) give every derivative order, including orders
beyond the service's bounded0..4 window; orders0,1,4,9 were independently
evaluated. The hidden-initial-force maximum gives the stated t^-1/2 bound.
The shift rescales the original kernel by exp(st), because the form coupling
between orthogonal retained and hidden spaces is unchanged. Retained edge
constants failing the endpoint operator condition correctly prevent replacing
this by a bounded QHP block or claiming a time-zero kernel. Near-zero solution
interpretation remains a real residual.

## NPT family infimum

The reflection formula for P-2D has the claimed sign outside(q,1-q): f'' is
decreasing below1/2, increasing above1/2, and the reflected difference has sign
2m-1. The reversed integration orientation handles w<q. The compact Taylor
coefficient formula and derivative-tail ratio bound after140 terms were
inspected independently. Fresh direct logarithmic derivatives, without the
author's Taylor evaluator, checked selected outer and inner points and both
minimizer bracket signs. This review does not claim a second independent
whole-interval subdivision. The author's outward subdivision plus its stated
tail bound establishes global strict convexity on the compact interval.
Entropy additivity makes the product quotient an entropy-weighted average.
Since its quantum quotient is at least17/5 while the classical minimum is
below2, the latter is the global infimum of this declared product family,
approached only at delta=0. No unrestricted quantum minimization follows.

## Gysin model, chain markings and A2 correction

Morgan1978 Corollary9.7/Theorem10.1 and the entire1986 correction were read.
They support a noncanonical rational minimal-model statement for the smooth
compactification with normal-crossing exceptional divisors. The correction
changes the Hodge filtration in the non-simply-connected statement to one
defined up to inner automorphism; it explicitly preserves the other results
of Sections9 and10. The integral geometric E-infinity assertion is correctly
left open.

The exceptional signs satisfy the geometric projection formula:
e_i^2=-omega and u_i e_i=-v_i give d(u_i e_i)=-omega. The proposed algebra has
the stated cohomology ranks; the compact top class becomes exact, and the
80 differences v_i-v_0 survive. Using the original cubical cell constructors
directly, the review reconstructed both full84-by84 H3 period matrices, their
unimodularity and their nonzero difference with denominator3. The original
complex orientation is consistent with the independent Pfaffian calculation
above. This verifies an actual marked chain comparison, not a rank match.

The universal A2 homotopy identity is correct. For the tensor contraction
H=h_s tensor id+p_s tensor h_s, its Hom differential is id-p_s tensor p_s.
Consequently delta(h_t D+p_t D H)=D-p_t D(p_s tensor p_s). The last term
vanishes because the induced compact exterior/residue cohomology-ring map is
the actual one. The new checks independently rebuild the exceptional pairs
i=17,69, both rational and integral, from the literal cubical contraction:
D(u_i,e_i)=-Beta_i,
K(u_i,e_i)=-h_t Beta_i and K(e_i,e_i)=-p_t Beta_i. Their differential identity
holds and omission of K fails. Integral seam representatives change the Hodge
section; they cannot be declared chain homotopic to the rational Hodge map.
All higher coherences between these two DGAs remain pending.

## Exact Work2 wall and central cover

The reviewer rebuilt the85-by324 Work2 matrix directly from original boundary
and coordinate cycles, without importing the optimizer. Independent coordinate
boxes give576 sectors. Every prewall exclusion/crossing dual has norm<=1 and
the necessary exact affine inequalities through s*. The crossing primal
satisfies all85 equations. Every one of the576 successor dual certificates
and both endpoint bounds of its affine primal also checks. Thus the first
crossing after59/100 and the constant global primary branch through3/5 are
certified; the previously proved interval before59/100 is an explicit inherited
input. The exact old KKT inequalities hold at both new interval endpoints.
Three selected secondary least-squares competitors were recomputed from
(BB^t)^-1 and are strictly above the old energy. At3/5, the new winner's full
period equations, energy and KKT system independently check. The complete
107 secondary energy exclusions were inspected as receipts/code rather than
all independently recomputed. There is no assertion of a whole postwall
secondary branch.

For the actual admitted free central double cover, the adapted cut-and-glue
marking gives one fixed handle and24 exchanged handle pairs. The reviewer
independently reconstructed the98-dimensional deck action, invariant and
anti-invariant pairings, sum index2^48 and anti-projector denominator2.
The restricted anti-polarization is2^24. Its half is the canonical principal
Prym polarization, which must not replace the restriction silently. The source
Prym window expressly retains the induced polarization. This proof uses the
root's actual free-cover identification as an input and produces an adapted
marking, not an adapter to the original98 ribbon cycles or the fullQ8 action.

At root's additional request, the all-arity denominator exponent was checked
against the actual recursion. Its f2 contains at most one h and one f1, so
denominators divide D^2. Every n>=3 recursively cups h(first input) with
f_(n-1)(remaining inputs), adding at most one factor D. Induction gives D^n
for this recursion. The generic transferred-tree bound would not suffice,
but is unnecessary here. The minimal prime localization and degree-zero
determinant obstruction remain valid with the explicitly fixed f1.

## Limits and effort

This review did not re-execute every service or independently reconstruct the
secondary physical curl, detector/Nygaard, arithmetic recorder, projective
transport and all consumer joins. Their stronger claims remain subject to
root's other checks and the packet's stated guards. Nothing here closes an
original compound parent or supplies native/physical clocks, filtered Cech
gluing, an original98 adapter, full81 Fisher coordinates, or the unrestricted
quantum entropy optimum. Failed development runs in this review were Sage
constructor/JSON serialization issues; final exact reconstructions pass.

Estimated active review effort is16 minute-equivalents, with50% uncertainty:
6 mathematical reasoning,5 independent implementation/checks,3 primary-source
reading and2 packaging/communication. Protected paper-to-execution credit is0
throughout; these are independent review costs and must not be credited again
to the authors' execution families. CPU waits and peer/root effort are excluded.

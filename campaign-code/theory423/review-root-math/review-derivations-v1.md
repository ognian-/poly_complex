# Independent review of the Theory423 root geometry

This is an advisory mathematical review. Root adjudication remains the only
publication boundary. I found no material defect in the operative C49 and
octic-v3 claims at their stated scope. The two earlier octic coordinate/sheet
versions must remain rejected for the selected receiver. The new results have
written and exact-computational support, not formal verification or native
atlas-constructor authority.

## C49: actual cycles, period values and intersections

I reviewed the actual Theory422 field identification used as an input. The
new argument works on its degree18 C2×C3×C3 cover of E0, not on a proxy
superelliptic curve. On both proposed circles, the displayed formula for w
squares algebraically to (v²+1)(v²+9). Every principal square root is confined
to a right-half-plane argument. Consequently these formulas select one
continuous branch throughout each circle.

The interval method is sufficient to certify the winding, not merely sample
it. Each function's entire image arc lies in a convex rectangle avoiding0.
The true arc and the chord between its true endpoints are homotopic relative
endpoints in that rectangle. Strict interval signs certify the ray-crossing
signs for those endpoints. Multiplication by1+i/7 has positive real determinant
and therefore preserves winding. The endpoints at0 and2π represent the same
exact point even though their interval enclosures need not be identical.
No topological claim depends on numerical agreement of those enclosures.

The changed valid operands R=11/6 and9/4 for the first circle, with1536 arcs,
and R=7/6 for the second, with2304 arcs, reproduce the winding vectors. The
branch-touching first radius1 and invalid second radius3/4 are rejected.
Thus the first monodromy is(1,1,0), the second(1,2,1), and both have order6.
Choosing a starting radical point and continuing six times gives a genuine
closed lift. The phrase “positive real radicals” is meaningful for the first
basepoint since its t and all three radical inputs are positive.

The first period follows by absolutely convergent Laurent multiplication on
1<|v|<3. In the constant term the two signs cancel and the denominator is
4²·9=144. Six turns give4πi times the positive series. The successive-term
ratio is strictly below1/9, justifying9/8 times the first omitted term as an
upper tail. For the second circle the chosen branch on the right of the cut
is+i times the positive square root. Its counterclockwise direction goes
upward there, so the period is positive real. The substitution
y²=1+8sin²φ gives the claimed denominator18 and ratio below8/9. The two
resulting real-linearly independent periods prove independence of the two
cycle classes. They do not identify any historical marked cycle.

For a character h^εs^jp^k, the first loop's six segments multiply a segment
integral by the geometric sum of(-1)^εζ3^j. Only ε=j=0 survives. The accepted
49-form dimensions leave1+4+2=7 allowed forms and42 forced zero forms.
This selection is a pairing calculation, not an assertion that all remaining
seven periods are nonzero or have been computed.

The exact two circle-intersection coordinates satisfy both circle equations.
At the positive-real crossing the w branches agree; at the other they differ
by sign. Because the branch ratio squares to1, the strict interval real sign
is decisive. The tangent determinant is−2Re(v), so the unique actual E0
crossing has sign−1. Independently, the two order6 deck subgroups intersect
in2 elements and generate all18 deck elements. Every coset pair therefore
has2 common sheets at that crossing. The constant−2 cross matrix, rank2
alternating six-cycle pairing and transfer intersection−18 follow. The
transfers also satisfy the degree18 projection formula independently of any
choice of a symplectic basis. The restricted radical is not evidence for four
homology relations; pairing2 does not establish primitivity.

The source adaptation is appropriately limited. Molin–Neurohr
[1707.07249](https://arxiv.org/abs/1707.07249), §§3.2–3.3 and5, supplies the
branch-continuation and branch-comparison mechanisms. Its complete
superelliptic homology-generator theorem is not being imported into this
elliptic-base radical tower. I read the pinned primary text and verified the
public paper identity. The receiver-local calculations above supply the
missing adaptation.

## Octic branch and stable-map reconstruction

The selected-origin sign is mathematically essential. Independent rational
function computation verifies that

    R = D2²(ell+1)/(D1²(ell−3)(2ell+3))

satisfies R²=(u²−1)/(ut²−1), and R(−1−sqrt(−2))=1. Thus it is the
fourth-power ratio on the component with ds=dt at the origin. At ell=sqrt3,
the place with s=2 has c²=1/[4(3+2sqrt3)]. Evaluating R D1²c² gives
dt⁴=−8sqrt3 and ut·dt⁴=14. Reversing the sign gives−14, the rejected
other-sheet receiver. This is stronger than comparing j invariants.

The native source and target curves have good elliptic reduction at this
place. Scaling the inherited normalized2-isogeny gives X+16/X. Scaling
the inherited3-isogeny gives the stated w,r,Lambda,R3. In particular the
native translation r is ds² times the old normalized translation, and
Lambda is the limit of lambda²ds². Therefore beta2=d/Lambda and the
retained gamma=(dt/(lambda ds))³ have the correct normalization. The exact
v3 replay verifies both isogeny identities, coprimeness and degrees6/5, and
the target coefficients. Since the maps send infinity to infinity and are
nonconstant, these identities define the actual degree6 elliptic morphism.
Its differential sign remains fixed by gamma; choosing another square root
would select another graph.

The independent native-target substitution vanishes modulo C14 and does
not vanish modulo the opposite-sign curve with all coefficients unchanged.
This is an actual hostile receiver test rather than a metadata guard.

The substitution z=rho Z, x⁴+s/2=rho⁴H, rho⁸=(s²−4)/4 gives the exact
local equation H²=Z⁸+1. It is smooth after compactification, has genus3,
and has two distinct points at infinity. The local x-change is étale near
each eta⁴=−1. The odd-An stable-tail mechanism in Casalaina-Martin–Laza
[1007.0265](https://arxiv.org/abs/1007.0265), Example4.1 and§7.5, applies
to A7. Its generic tail statement is not being used to guess this special
tail's modulus: the actual local equation identifies the modulus and is
smooth. The normalization has the two quartics, four tails, eight nodes,
and genus6+12+3=21.

On each quartic the map to E has degree4: given a generic elliptic point,
the x-coordinate gives two x/y choices and the y-coordinate then gives two
z/y choices for each. On the tail, the independent identity verifies E's
equation and W=Z²=2sqrt2 eta X/Y. Hence the quotient by Z↦−Z is birational
to E and the map degree is exactly2. It is not inferred from genus.
At the two points at infinity, X tends to±4eta² and Y to0, matching
the C± maps at their attaching nodes. This supplies a useful gluing check
which the affine identities alone would not establish.

There is also a standard extension justification needed by the relative
pullback argument. Resolve the source's semistable total surface and the
rational map to the good elliptic model. Exceptional rational curves map
constantly to the smooth elliptic special fiber; the map therefore descends
through the resolution. Equivalently the explicit matching node values
above give the special-fiber stable map. This uses the good elliptic target;
it would not justify the same statement for an arbitrary singular target.
Regular refinement may insert rational components, all with constant maps.

## Specialization, ideals and multiplicity

The target curve remains smooth at t=14. Its extended degree16 map to the
good elliptic model is finite flat: its degree remains positive, it is
proper and quasifinite, and the regular-surface finite-map criterion gives
flatness. Pulling this map back along alpha f_s makes the graph divisor
finite flat of degree16 over the semistable source. Since that source is
flat over the local base, this graph divisor is flat over the base too.
This is the needed reason that the cycle limit is the componentwise
fiber-product cycle.

Each quartic contributes projection degrees(16,24). Each tail contributes
degree12 over C14, because alpha has degree6 and its tail map degree2.
The tail is contracted to P_eta by the original plane map. Proper pushforward
therefore gives12[P_eta×C14], including its multiplicity. Constant rational
components have zero-dimensional image after this pushforward and contribute
no divisor. This proves the claimed special divisor, rather than merely
checking a total degree after the fact. The degree ledger is24+24+4·12=96.

The same projective-line-bundle construction commutes with proper pushforward.
It is generically one-to-one on each horizontal image, since the two target
coordinate triples recover the original pair of curve points. Each horizontal
support has degree4·16+8·24=256. A vertical support gives a cone of degree8,
retaining multiplicity12. The result is256+256+4·12·8=896. Omitting tails
gives512 and reducing their multiplicities to1 gives544, both incompatible
with the actual degree calculation.

I checked the homogenization of both graph equations. If Xsigma=4sigma x²/y²,
then N(Xsigma)=Nh/y¹², D(Xsigma)=Dh/y¹⁰ and
R6'(Xsigma)=Hh/Dh². Together with Ysigma=8sigma xz²/y³ this gives exactly
the v3 bidegrees(12,6) and(23,9), with the displayed V²W⁴ and V³W⁶
native target denominators. The operative expansion replay reproduces all
four generators and their term counts3,4,17,46 for both signs.

On the open set y V W Dh≠0 these equations are precisely the two smooth
elliptic graph-coordinate equalities. Every component of the fiber product
dominates both curves, so it meets this open set. Saturating and taking the
biprojective closure therefore recovers the whole graph divisor, not a
chosen component. The same bihomogeneous closure gives the projective join.
This proves an explicit saturated ideal specification. It does not mean
that a minimal Gröbner basis of the saturated ideal has been computed.
The polynomial containment identity in the actual native fourfold is exact.

The added ambient projection is valid on the smooth degree8 fourfold:
Lefschetz identifies H6 with one ambient line and intersection with H² gives
coefficient deg(Z)/8. Thus112 for the ruled cycle and2 for a degree16
complete intersection are distinct ambient coefficients. Specialization is
additive and preserves the hyperplane class, giving the stated subtraction
64+4·12=112. On the singular fiber this is a specialized degree-zero cycle
expression; no smooth primitive decomposition, Chow inverse, or identification
with the old ambiguous quartic is inferred.

## Monodromy and its boundary of authority

The local smoothing really has the weighted-homogeneous model needed by the
source. In y=1, put a0=x⁴+s/2. The family equation becomes the local weighted
polynomial equal to (s²−4)/4, up to the immaterial choice of an overall sign.
The latter is a local parameter at s=2. Thus the native transverse smoothing
is analytically equivalent, with an invertible base change, to this weighted
smoothing. Smoothness of the total projective family also follows because
the s derivative x⁴y⁴ is nonzero at all four singular points. The target
t²≠4 condition is necessary for the isolated singularity calculation.

The exact spectral polynomial is T⁴(T+...+T⁷)⁴. Independent coefficient
counting gives2401, eigenvalue1 multiplicity300, eigenvalue−1 multiplicity301,
and300 for each other eighth root. With the source's stated half-open Hodge
interval convention the nonunit dimensions are(0,325,1451,325,0).

The source [2609.12849](https://arxiv.org/abs/2609.12849), §§2.1–2.2 and
2.5.2, provides an equivariant exact sequence for a flat projective smoothing
with smooth total space and isolated central singularities. Taking nonunit
generalized eigenspaces kills the two neighboring special-fiber terms.
Strictness for mixed Hodge structures then gives the claimed global
isomorphism and Hodge dimensions, not merely the sum of four Milnor numbers.
No Calabi–Yau or analytic-torsion theorem from this source is used.

The smooth degree8 fourfold has b4=14708, leaving6304 unit dimensions after
the8404 nonunit dimensions. On the unit part, the map to the1200-dimensional
local unit space has T-fixed kernel and T-fixed image. Consequently
(T−I)²=0 there and rank(T−I)≤1200. On the nonunit part T is semisimple
of order dividing8. This proves (T⁸−I)(T−I)=0 and the stated rank bound;
it does not determine the rank or extension class.

Locally ds⁸ has D1-valuation4 and lambda² valuation−1, while dt⁸ is a
unit. Over C the combined normalized cover therefore has ramification2.
The native smoothing parameter has order4 in D1 and order8 on this cover.
Motion of t near14 stays in a small smooth t-disc and adds no monodromy.
Hence the pulled-back family monodromy is T⁸. Its invariant sections need
not be T-invariant; nonunit eigenvectors also become T⁸-fixed. The proof
correctly preserves that distinction.

## Residuals and execution accounting

The original98-cycle symplectic marking, full144 action, integral Prym
gluing, original18/84/134/Work2 comparisons, original24/Pham integral octic
marking, signed-projector cancellation on the boundary, the exact global
unit monodromy, and the broader Chow inverse remain open. No local result
here closes any of those parents.

Independent exact checks and changed-operand interval runs are recorded in
independent-checks-v1.json. The two operative algebra replays are explicitly
labeled as replays in operative-replay-v1.json; they are not independent
training samples or new mathematical families. During development of the
review checker, an unnecessary relative-number-field Gröbner call was
replaced by exact monic division, a reviewer-written denominator-clearing
assertion was corrected, and Sage integer serialization was fixed. These
were reviewer implementation failures, not failures in the root construction.

Estimated substantive reviewer effort is14 minutes, with uncertainty±4
minutes, including mathematical/source review and independent checking.
Source reading alone receives zero paper-to-execution credit, and this
review requests zero such credit in the campaign numerator. It belongs
in the substantive-effort denominator. Administration and output formatting
are excluded. These estimates are not claims of CPU time or novelty.

# Theory418 independent mathematical review A

This is an advisory review, with `automatic_promotions=0`. The checkout at
the start of review was `4827d39b342866f6a68809c23634838dc0a11786`; the
campaign's mathematical baseline remains Theory417 at
`29ea7331d07a737bbf9f784f8464263b10a11704`. The assigned root prospective
contract and repository AGENTS were read. Inputs are pinned in the companion
packet. No producer file or seal was modified.

**Disposition:** the moving isogeny, native source divisor and ruled-image
arguments, cover-to-tau map, restricted Q8-preimage H2, full normalized NPT
derivative, clock result, entropy measure, W2 kernel, and conditional GEM
bound pass within the scopes below. The **v1 noninteger Mellin numerical
certificates fail review**. Its mathematical identity and tail derivation
survive. A minimal corrected standalone v2 is supplied and passes independent
comparisons and branch/input hostiles. Only that corrected implementation
may be considered for admission after root adoption.

## Moving degree-six isogeny and native source curve

I reconstructed the three-isogeny using the ordinary addition law, without
executing the producer. If `f2(X)=X^3+aX^2+bX`, and the nonzero kernel points
have x-coordinate w, the sum of the translated x-coordinates gives

    R(X)=2*(f2(X)+f2(w))/(X-w)^2-2*a-X-4*w.

This equals the producer's Velu expression and Sage's generic isogeny over
Q(ell), not merely finitely many specializations. Combining it with the
degree-two quotient gives a reduced rational function of degree six. The
curve identity, target translation and scale, parameter derivative, and
both coordinates of the literal origin alpha all agree exactly. Reversing
the y-coordinate fails the alpha comparison. Characteristic zero, source
and target smoothness, the denominators and chosen square-root branch are
essential. This is not a bare j-invariant match. Identification with the
earlier native parameter germ additionally uses the inherited rigidity
statement; no new independent theorem about that moduli problem is claimed.

The native weighted-coordinate polynomial identity checks independently.
There is also an independent proof of degree16 which does not rely on the
old degree-eight/degree-two factorization. Write c=d^2 and c^4=s^2-4.
The x-coordinate is

    2*x^2*(2*x^4+(s+c^2)*y^4)/(c*y^2*z^4).

At y=0 it has pole order two at each of eight points. At z=0 put
v=x^4/y^4. The two roots are (-s+c^2)/2 and (-s-c^2)/2. The numerator is
nonzero over the first root, giving four poles of order four. Over the
second, the factor 2v+s+c^2 vanishes to order eight: the curve equation
v^2+s*v+1=z^8/y^8 has nonzero derivative 2v+s=-c^2. Those four points
are zeros after cancellation, not poles. Thus the pulled-back elliptic
x-coordinate has total pole degree32. Since x on the elliptic curve has
degree two, the curve map has degree16. This also exposes why counting only
the y=0 poles would give a wrong answer.

## Source divisor, projective image and intersections

Let h=alpha*f_s-f_t. The divisor D=h^{-1}(0) is the fiber product of maps
of degrees96 and16 to the target elliptic curve. Both source curves are
smooth on the stated open set. Finite maps of smooth curves are flat;
the pullback of the diagonal is Cartier. Both projections of D are finite,
of degrees16 and96 respectively. Each component dominates both curves.
Over the complement of the finite branch loci the fiber product is etale,
so it is generically reduced. A Cartier divisor on a smooth surface is
Cohen--Macaulay with no embedded associated points. Hence D is reduced.
No irreducibility or smoothness of D follows or is needed.

On the chart retained by the product denominator, the two graph equations
are precisely equality of the two affine elliptic coordinates. The map
equations are bihomogeneous with the stated source degrees. Every D
component meets this chart because both projections are dominant and the
excluded sets on each curve are finite. Saturation and biprojective closure
therefore recover the full reduced Cartier divisor, not a hidden selected
component. The ordinary projective saturation similarly describes the
ruled image in P5: on the open where the two coordinate triples are
nonzero it is the relative scaling bundle over D, and closure adds its two
endpoint sections. This is an exact ideal specification. It is not a
computed minimal generating set or component decomposition.

The direct map from D times the Fermat line has the stated rational inverse
on the dense chart. Thus each component has generic pushforward
multiplicity one. The total ambient map degree64 is irrelevant to this
restricted generic degree. The projective line bundle over D maps
generically one-to-one onto the ruled surface S, and its endpoint fibers
remain finite. Its tautological square is the sum of the degrees of the
two source line bundles, namely 8*16+8*96=896. Possible singularities or
several components do not invalidate this intersection computation.

Since D is a fiber of h to a curve, D^2=0. The canonical class of each
plane octic has degree40, so adjunction gives p_a(D)=1+40*(16+96)/2=2241.
This is the arithmetic genus of the whole divisor.

For a bihomogeneous polynomial of bidegree(a,b), restriction to the curve
product has degrees8b and8a on the two fibers. If it vanishes on D and
not identically on the product, its divisor is D plus an effective residual.
Consequently a>=12 and b>=2. In total degree14 both equalities are forced;
the residual would have degree zero for both projections and hence would
be empty. That would identify D with O(12,2), whose square is3072, a
contradiction. Thus all equations of total degree<=14 are generated by
the two source octic equations. The torus scaling of the two triples
ensures the ideal decomposes bihomogeneously, so non-bihomogeneous sums
cannot evade this conclusion. A scheme-theoretic codimension-three complete
intersection would need generator degrees8,8,d with d>=15 and therefore
degree>=960. This contradicts896. The non-CI conclusion passes.

The signed line combinations have the indicated row/column cancellation.
Indeed each source factor divisor pushes to a cone depending only on its
one line phase; the other phase rotates the entire corresponding plane
octic into itself. Thus these chosen factor cycles cancel as cycles, and
the Kunneth factor classes disappear. This does not establish that the
remaining signed class is nonzero, compute its original24 coordinates, or
identify it with the prescribed marked class. The inverse pullback formula
still needs its own exceptional corrections. These residuals must remain.

## Actual coefficient-cover functions

The original equations give

    2e-3b=(b-2)^3/L,  c^3=r^5/(2e-3b),  r^2=a.

Thus `(c*(b-2)/r)^3=r^2*L=(a-1)^2`, proving the s_minus cube equation.
I separately reconstructed the two-root resolvent using the divided
difference quartic equation over Q(a), and checked its discriminant is
nonzero generically. It gives

    rho^3=L^2*(L+4)=(a-1)^4*(a+1)^2/a^3.

The displayed s_plus formula then cubes to a+1. Valuations at a=1 and
a=-1 give the identity matrix modulo3 for the two Kummer classes; hence
the target field has degree9. Consuming the inherited actual selected
degree144 component gives relative degree16. Relative ramification is2
over the nine tau points above0 and three above infinity, with eight source
points per target point. Total different degree is96, agreeing with genus49.
The phase assignment and actual loop permutation data were read as pinned
certified input, not regenerated as independent analytic continuation.

This result concerns rational functions on that selected NS cover. Its
normal compactification extends the function-field map. It supplies no
expanded prime ideal, coefficient boundary charts, catalog-function Chow
descent, original134 marking, or transcendental rank4 comparison.

## Central-sign LHS and actual Q8 preimage

For the actual central C2 acting by -1 on the torsion-free integral M,
the periodic resolution has alternating differentials -2 and0. Therefore
H^{2k}=0, including H^0, and H^{2k+1}=M/2M. The central extension LHS
spectral sequence has only E2^{1,1}=H^1(H,M/2M) in total degree two.
There is no incoming differential (negative first index), d2 lands in
the zero q=0 row, and later outgoing differentials have negative q.
There is just one filtration piece, so no hidden extension ambiguity.
This is an isomorphism of groups, not merely an order comparison.

I built an independent Fox crossed-homomorphism evaluator with all eight
section generators plus the22 N generators. I then imposed the identity
and central section relations explicitly, rather than eliminating their
variables in advance. The271 original N/conjugation/factor relators were
also checked against their actual rational 2x2 lifts. The resulting matrix
has shape2184x240, rank232, and principal crossed-homomorphism rank4.
Thus H^1(H,M/2M) has dimension4 and H^2(G,M)=(Z/2)^4.

Completeness of the old N22/31 presentation is an inherited proved input;
matrix equality alone would not prove presentation completeness. The
crossed-product construction supplies completeness from that input.
The left coefficient action is the declared inverse transpose of the
right representation. Its central element acts by -I8 integrally and by
I8 modulo2. Trivial central action on an integral module would invalidate
this LHS proof. This does not extend M to the full120 quotient, calculate
the coefficient-one higher detector, or construct geometric cup/de Rham maps.

## Analytic checks and the Mellin correction

**NPT:** independent full27x27 Hermitian spectral reconstruction gives the
displayed gradient in both corners with maximum numerical difference below
1.9e-13. The reset adjoint is

    L_r - sum_j p_j L_j,

which equals the stated (1-p_r)(L_r-L_other). Self-adjointness of Dlog for
the trace pairing gives the other term. The state/log/generator/block
decomposition forces all offblock and imaginary first derivatives to zero;
explicit complex hostile directions confirm this diagnostic. The entire
real tangent dimension is2*27^2-1=1457. Both steps have negative derivative,
positive spectral floor, trace one and a smaller quotient. Exact positivity,
NPT principal minors, and outward log certificates are supplied by the
producer's inspected exact code; the independent matrix diagnostic is not
mislabelled as an interval proof. The normalized full-gradient claim passes;
no global optimum, all-spatial result or M54 enlargement follows.

**Mellin identity and bounds:** Tonelli applied to
Z^{-(a+b)}P(a,Z) yields the stated positive kernel. The independent
expression is `r^(a+b-1)*B_min(1,1/r)(a,b)/(Gamma(a)Gamma(b))`.
The high-tail bound, strict strip b<u/2, low omission and short interval
omission are valid under the stated guards. For integer a an independent
normalizer is `1-sum_{j=0}^{a-1}(-1)^j L_u^(j)(1)/j!`.

**Mellin v1 failure:** at u=6,a=1,b=1/2, independent positive quadrature
at30,60,90 digits and both coarse/unit logarithmic partitions gives

    0.0249653509297989353161260465880130113927571745894...

The v1 fine interval is

    [0.0249653482042382825895..., 0.0249653487072793826840...].

It excludes that value. Independent Arb diagnostics isolate the high
integral: the original callback reports0.0033017701722553154042, whereas
both guarded logarithmic powers and a rationalized square-root expression
give0.003301772382790923351. The original callback uses principal fractional
powers without honoring the integrator's `analytic=True` contract on
complex disks that can cross r=1. The displayed tiny integration radius
is therefore not a valid certificate. All certificates from this unguarded
implementation must be withheld, even if some coarse intervals happen to
contain the correct answer.

The supplied correction rejects analytic disks unless Re(r-1)>0 and
forms both fractional powers through `log(analytic=analytic)`. The changed
callback preserves the mathematical formula and public input interface.
Four original cases, the public positive/changed/strip-hostile/duplicate
cases, a tighter1e-10 request, and direct branch-disk hostiles pass. All
three independently integrated cases lie in the corrected intervals.
`mellin-correction-validation-v1.json` is the precise adoption qualification.
The correction is separately callable, not native composition or a formal
theorem. Root/runtime must append its own adoption and replacement routing.

**Clock:** an independently reconstructed PF eigenvector and conditional
expectations reproduce G. The stored perturbation gives a strictly positive
unital state-preserving rank2 J with BJ=(264/185)JG; the same-time equation
fails. The5/2 eigenspace of G has dimension77 and the maximum nonzero
algebraic eigenvalue multiplicity of B is8. Every positive-scale
intertwiner therefore has kernel dimension at least69. Algebraic
multiplicity bounds geometric dimension; diagonalizability is unnecessary.
This says nothing about nonlinear maps, changed generators or a physical
clock identification.

**Entropy measure:** data processing gives monotonicity. Weak continuity
of the normal state trajectory and lower semicontinuity of relative entropy
give D(t)<=liminf_{h down0}D(t+h); monotonicity gives the reverse bound.
Thus D is right continuous and defines the claimed positive Stieltjes
measure. The inherited CP floor gives its window bound and convergence of
D to zero, hence total mass D(0) on(0,infinity). This written proof passes
conditional on the named inherited normal-semigroup and finite-entropy
hypotheses. It does not prove absolute continuity, an instantaneous density,
MLSI, or an optimal constant.

**W2:** the ring map kernel is exactly e9*F3[t]. The length-two Witt
polynomials follow directly by solving equality of ghost coordinates over
the integers and then reducing modulo3. On I x I their addition correction
vanishes since I^2=0. The coordinatewise ring map therefore has kernel
I x I additively. F to length one kills it, R and V have the displayed
forms, and multiplication of [t] with V(e9) gives V(t^3 e9), not V(t e9).
This proves the stated degree-zero length-two result, not positive-degree
differential forms, higher length or a smooth AS3 global comparison.

**GEM:** independently summing the beta-stick moments gives

    sum_i E W_i^p = E V^p/(1-E(1-V)^p)
                  = Gamma(alpha+1)Gamma(p)/Gamma(alpha+p).

Multiplication by the mark moment (3/4)^p Gamma(1-2p) gives the stated
constant8.6499275... at alpha=3/2,p=1/4. Subadditivity and conditional
Markov prove the tail bound with upper G and residual-stick values.
The prefix selection comparisons are valid only under the explicitly
external future-iid premise. This is not deterministic tail control or
an iid-law theorem from finite bits.

## Record and coverage qualification

The five root proposed records were read. Review approves the octic
mathematical subclauses77/79, Q8 subclause83, the already constructed
octic/cover subclauses88, and cover result89 with the guards above.
The mixed-P15/metric subclauses83 are assigned to review B, not approved
by this review. The ongoing pencil calculation in88 was not reviewed as
a completed result. Receiver77 still had inherited order-eight-jet wording
when read; current records should identify the new exact branch and pin
its stable-subgroup/twist source separately from inherited source IDs.

This review did not re-execute every analytic consumer receipt or every
other analytic mathematical family. It does not award independent
mathematical credit to repeated receipts. The actual review work, fresh
Fox/Velu/pole/intersection/differential reconstructions and discovered
quadrature correction are charged as a separate review lane; no original
producer or paper-to-execution credit is duplicated. Broad benchmark and
marking parents remain pending.

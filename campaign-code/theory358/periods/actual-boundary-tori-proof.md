# Actual SNC tori, phase marking, integral lattice and periods

This is the bounded alternate of the previously frozen all84 period question,
with no separate registration request. Prior Theory357 already constructed
four chosen coordinate tori and the SNC boundary incidence. Those are inputs,
not new source credit. Theory358's changed dependency is the actual
deck-marked phase comparison. It now allows the full boundary-torus family to
be marked against the literal retained integral complex.

## Literal maps into X

LetI be an ordered coordinate triple in{0,...,4}; let(j,l) be its ordered
complement. On projective Fermat barX, use chartZj=1. For0<3epsilon^3<1
and three positive circle coordinates q_i=epsilon exp(2pi*i*t_i), put
Zi=q_i fori inI andZ_l=eta_k h(q), where
eta_k=exp(pi*i/3) exp(2pi*i*k/3), k=0,1,2, and
h(q)=(1+sum q_i^3)^(1/3) is the unique holomorphic root with
Re h>0 and(Re h)^2>3(Im h)^2. The argument of1+sum q_i^3 stays in
(-pi/2,pi/2), so this branch exists on the closed polydisc. Every coordinate
is nonzero on the real three-torus. Passing toz_i=Zi/Z0 therefore gives a
literal smooth oriented mapT3->X={1+sum z_i^3=0} in(C*)4. The torus
orientation is increasingI, each circle positive. Thirty exact algebraic
sample points substantiate the point ingress; the whole map follows from
this explicit formula and disk branch proof.

## Exact native class through the actual phase comparison

Shrinkepsilon towards0. For everyepsilon>0 these remain actualX cycles.
The coordinate phase maps extend at0 because h tends1. Their limiting
projective phases are q_i phases, chart phase0 and remaining phaseeta_k.
They avoid every excluded cube-grid center. Composing the extended phase
homotopy with the chamberwise radial retraction gives a homotopy in|K3|,
including the endpoint0; the endpoint at0 is not asserted to be anX map.

If0notinI, j=0 and the original affine limiting torus has coordinate
theta_l=(k+1/2)/3. This is a literal native grid wall. Its chain is the
sum of27 increasing-axis native cells at fixed originv_(l-1)=k.

If0inI, the limiting affine torus is
theta_l-theta_j=(k+1/2)/3. Its parameter tangent matrix has rows
dtheta_r/dt_i=delta_(r,i)-delta_(0,i), original coordinatesr=1,...,4.
Let n=e_l-e_j; its oriented cofactor vector islambda*n, lambda=+1 or-1.
For a native3-face atoriginv omittingaxisr, the dual oriented center edge
is from(v+1-e_r)/3 to(v+1)/3. A transverse dual-edge intersection
with an oriented hypersurface determines its integral native face
coefficient: local radial deformation is a homotopy in the torus minus the
centers, and the dual edges' endpoints remain the deleted centers. Equivalently,
each incident4-cube supplies the radial local degree on that face; overlapping
portions cancel when both centers lie on the same side, while opposite-side
centers give the single crossing degree. This computes the whole native
top chain, whose coefficients are constant on open3-faces after cellular
approximation. No native4-cell is attached.

Onlyr=j-1 orl-1 can intersect the slope torus. Forr=l-1, take origins
v_l-v_j=k+1 mod3, coefficientlambda*(-1)^r. Forr=j-1, take
v_l-v_j=k mod3, coefficient-lambda*(-1)^r. Each slope torus has54
signed cells. Exact boundaries vanish for all30 chains. All81 deck
elements act as literal cell translations; the torus sheet changes by
k->k+d_l-d_j mod3 (d0=0). All2430 such comparisons are checked.
This geometric marking argument is separate from the finite boundary
checks; it is not inferred from ranks alone.

## Relations, saturation and integral choices

For every pairS of projective coordinates, the signed sum of norms

    sum_(r notinS) (-1)^position(r in sorted(S union{r}))
                       sum_(k=0)^2 T_(S union{r}),k

is the zero literal native chain. These ten relations have rank6 and
give all relations of the30-cycle family. They are also the geometric
Leray boundary relations of the ten boundary elliptic curves. The retained
integral top-coordinate matrix is84x30. Exact Smith reduction has rank24
and twenty-four unit factors, so the generated lattice is primitive in
the nativeH3 lattice. The relation matrix also has six unit factors.
No period-value conditioning or cyclotomic projection proves this integral
saturation; its authority is the exact native integer calculation.

The first12 cycles (0notinI) have disjoint27-cell supports, which supplies
an independent integral left inverse and primitiveZ12 proof. Four regular
Z[mu3] sheet families appear. Within each such regular family, the norm and
two differences have index3, not1. Thus the invariant-plus-augmentation
choice has index81 in thisZ12 lattice. The old four chosen sheet0 tori
are a primitiveZ4 choice, not an integral deck-invariant splitting.
The full family likewise retains its3-primary norm/difference obstruction;
there is no integral character decomposition or MHS splitting.

## Actual global forms and exact periods

For a receiving tripleI with complement(j,l), use the global algebraic
three-form onX

    Phi_(I,a)=(Z_l/Z_j)^a wedge_(i inI increasing) dlog(Z_i/Z_j),
    a=0,1,2.

All ratios are nonzero functions onX. Every holomorphic top-degree form
is closed. On its own torus, successive Cauchy integrals extract the
constant coefficient ofeta_k^a(1+sum q_i^3)^(a/3), giving
int_T Phi_(I,a)/(2pi*i)^3=eta_k^a. This is an actual cycle integral,
not a numerical approximation or a Gamma-value inference.

For another tripleJ, write the chart functions on its polydisc. The
dlog wedge determinant isD0+sum_i D_i q_i^3/(1+sum q_i^3), where
D0 is the3x3 determinant(delta_(r,i)-delta_(j,i)), rowsr inI and
columnsi inJ. The monomial has exponentsa or-a only at receiving
complement coordinates lying inJ. Every analytic correction uses multiples
of3. Ifa=1 or2 andI!=J, at least one such exponent is nonzero modulo3,
so there is no constant Laurent coefficient and the period is0. Fora=0
the period isD0. This proves every cross-stratum value used by the port.

The twenty formsPhi_(I,1),Phi_(I,2) detect the twenty nontrivial top-weight
characters, with charactera_l=a,a_j=-a mod3 and a0 omitted from the
original affine deck coordinates. Eight have support1 and twelve have
support2 with sum0. Four independent logarithmic forms supply the trivial
rank4 part. The24x30 exact cyclotomic period matrix has rank24. Rational
SNC weights imported in the inherited record identify this as the complete
top-weight6 character family. This does not identify an integral filtered
weight lattice, provide its extensions, or make these forms a full84 basis.

## Exact source boundary: why generic Pham/Gamma is insufficient

Looijenga1005.1733v1, section2, proposition2.1 and corollary2.2, supply the
integral Milnor-fibre module R4=Z[mu3^4]/(1+gi+gi^2) of rank16 and
the compact primitive rank10 quotient. The affine Milnor fibre allows
zi=0, whileX removes all four such divisors. Sertoz1803.08068v2,
definitions4.1 and4.12, theorem4.4, lemma4.15 and proposition4.17,
give the literal Pham difference simplex and its Dirichlet/Gamma periods.
Its boundary cancellation uses gi fixing the coordinate-zero faces. The
face maps themselves still contain excluded zeros; cancellation is not a
map of singular chains intoX. A genuine regularization retaining collar,
corner, integral deck and branch data is not implemented here.

For an ordered a=(a1,...,a4) withai=1 or2, define onX
omega_a=prod zi^ai dlogz1 dlogz2 dlogz3/z4^3. On the positive open
simplex zi=eta*t_i^(1/3), sumti=1, its pullback is

    -eta^(sum ai)/27 prod ti^(ai/3-1) dt1 dt2 dt3.

Hence the convergent open-chamber integral is
-eta^(sum ai)/27 *prod Gamma(ai/3)/Gamma(sum ai/3).
The algebraic form extends as a polynomial-residue form on the Milnor
fibre (up to the fixed residue normalization); its Pham cycle integral
has the appropriate product of monodromy differences. These are useful
source-scoped period targets for all16 nonzero four-coordinate characters.
Ten have sumai!=0 mod3 and are compact primitive; six have sum0 and
are resonant at infinity. Coordinate-zero characters make a monodromy
factor vanish; Gamma(0) and analytic continuation do not manufacture their
missing cycles. The all64 remaining nontrivial characters now divide into
twenty concrete top-weight characters and forty still-unconstructed
lower-weight boundary characters. Together with the16 generic characters,
the remaining actual-cycle debt is60.

Dwork--Loeser, section6 (pages9–11 of the pinned PDF), supplies exponential
module and congruence-indexed hypergeometric period-series machinery with
generic coefficients and positivity restrictions. It is a guarded
deformation/ODE proposal for the future period receiver, not a literal
regularizedX-cycle or an integral full84 comparison.

## Strongest successor probes

Construct actual regularized finite-sheet Pham3-cycles for the16 generic
characters, retaining all corner homotopies and native dual-edge marking.
Construct the20 weight5 producers from boundary elliptic1-cycles times two
normal circles, using rank2 Fermat-curve Pham recipes with their coordinate
punctures repaired. Construct the30 weight4 producers from boundary cubic
surface2-cycles times one normal circle, keeping integral saturation and
Gysin relations. These different carriers should feed the geometric
compiler and original poly period line, with the already-built Hermitian
finite-field surface and characteristic-zero cubic receiver kept distinct.
Full84 periods, integral MHS extensions and cross-line analytic adapters
remain pending. Automatic promotions are0.

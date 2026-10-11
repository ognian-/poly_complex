# Theory378 geometry: actual producers, exact executors, and their boundaries

All records here are advisory until root adjudication. The six prospective questions
and their current reviewed-library responses were frozen before selecting these
constructors. Source theorems, written deductions and computer algebra have separate
authority. `automatic_promotions=0`; no native atlas port is installed by this lane.

## G1. Rational H1 maps on a genuine nonproduct CM15 surface, with zero switch cup

The source is the pinned OpenAI CM paper, `02-tensors.tex`, definition of U(v)
and equation(cm-types), lemma(weight-one-maps), and `03-surface.tex`,
proposition(surface-switch). It requires four **rational Hodge maps** on one
smooth connected projective surface, and a nonzero **ordered** four-cup in the
slots (1,1,c,c). The algebraic surface pushforward is a functional; only the
four divisor kernels convert it into a degree-four tensor. A complex period
without rational-Hodge-image membership does not meet the premise.

Here is an actual construction, rather than a H1 dimension surrogate. Let
E=Q(zeta15) and G=(Z/15)* in the order (1,2,4,7,8,11,13,14). For a in
{1,2,3,4,5,6}, set

    v_a(u)=+1 if 1<=a*u^{-1} mod15<=7, and -1 otherwise.

These are exactly the source-inverted sign functions previously fixed for the
two CM15 switches. Their ordered labels are (1,6,5,2) and (1,6,4,3).
For each tuple, v1+v2=v3+v4 at every embedding, as checked in the stored eight
integer columns. None of the six pairs of the **selected** slot functions
(v1,v2,-v3,-v4) sums to zero at all eight embeddings. The exact functions,
pairwise sums, and explicit algebraic Betti generators are in
`hodge-and-gram-execution-v1.json`.

The source Riemann construction supplies an actual polarized abelian fourfold
B(v_a) with H1(B(v_a),Q)=E carrying this Hodge structure. This includes
imprimitive types; substituting only the primitive X15 factor would discard
necessary lower/auxiliary factors. More explicitly, the already supplied
Hermitian polynomials b_a(t), t=zeta+zeta^{-1}, have signs -v_a at the four
positive-imaginary embeddings. Thus xi_a=(zeta-zeta^{-1})b_a(t) has the
required imaginary signs. The integral alternating form

    psi_a(x,y)=Tr(E/Q)(xi_a*x*conjugate(y))

is a polarization on U(v_a); the source constructs the abelian variety from
the dual homological lattice. We retain these actual lattice/polarization
choices. The source positivity/Riemann argument is an imported theorem, not
something a matrix identity alone certifies.

For one switch put A=product_{i=1}^4 B(v_i), a sixteen-dimensional polarized
abelian variety. Choose a product ample line bundle L and a sufficiently ample
power L^N. A general complete intersection of fourteen members of |L^N|
provides a smooth connected projective surface S with inclusion j:S->A.
Here "general" means a choice in the nonempty Bertini open; this is a proved
algebraic construction over C, with specified parameter space and open
condition, **not** an explicit numerical coefficient certificate for fourteen
hypersurfaces. One can fix coefficients algebraically independent over a field
of definition. The theorem dependencies are Bertini and weak Lefschetz.
Successive weak Lefschetz gives

    j*:H1(A,Z) -> H1(S,Z) is an isomorphism,
    pi1(S)=pi1(A)=Z^32.

This surface is not a product of two curves: an abelian product-of-curve
fundamental group forces both genera at most one and therefore rank at most
four. Define the four actual morphisms f_i=pr_i composed j. Their pullbacks
are the four rational Hodge inclusions U(v_i)->H1(S,Q), with integral map
matrices and denominator clearing 1. This construction does supply the
auxiliary universal modules, not just the mixed target A15. Applying it to
both tuples gives two fully specified families of valid surfaces/maps. If one
wants a common surface for both tuples, take the product of all six B(v_a),
dimension24, and a smooth ample complete intersection surface in that product;
the same argument applies to all six projection maps. The arithmetic executor
below materializes each four-factor rank32 instance separately.

The maps nevertheless fail the decisive period premise. The simplest proof
uses the product polarization: each of the four selected H1 vectors lies in a
different factor, whereas each polarization contributes even degree in that
factor, so integration of their product times c1(L)^{14} is zero.

There is a stronger bounded statement, useful for future producer selection.
Let any four rational Hodge maps from these U(v_i) land in H1 of any abelian
variety A. Any rational Hodge pairing of two selected images has value zero.
Indeed their value is algebraic in Betti coordinates. At an embedding where
the two type signs agree, the pairing has type(2,0) or(0,2), so is zero;
rationality of the pairing implies the original value is zero. The six
stored sign tests establish such an embedding for **each** pair.

For any ample class theta on A of dimension g, the alternating form

    B_theta(x,y)=integral_A x*y*theta^{g-1}/(g-1)!

is a rational Hodge pairing. In a symplectic basis, expansion of theta shows
that integral_A x1*x2*x3*x4*theta^{g-2} is a fixed nonzero scalar times

    B_theta(x1,x2)B_theta(x3,x4)
     -B_theta(x1,x3)B_theta(x2,x4)
     +B_theta(x1,x4)B_theta(x2,x3).

Its value is consequently zero. The scalar depends on the polarization
volume and factorial normalization; no equality with scalar1 is asserted for
an arbitrary lattice. Vary theta as a positive integral linear combination of
g-2 ample divisor classes and compare coefficients. All mixed intersections
also vanish. Hence **every smooth ample complete-intersection surface in an
abelian variety**, with these four source Hodge slots and arbitrary rational
Hodge maps, has zero exceptional four-cup. Weak Lefschetz identifies its H1
with that of A, so no extra surface H1 maps evade this conclusion.

This does not exclude general irregular surfaces, non-divisor Albanese cycle
classes, the normalized arithmetic ball surface, or the source theta
construction. It adds a producer-class obstruction beyond simply checking
that S is not a product. The ball common Weil level from Theory377 remains a
valid input; it gives neither a cell presentation, a marked rational H1 Hodge
basis, nor a nonzero ordered cup on that ball quotient. The next constructive
operand is an Albanese surface class with an exceptional four-cup, or actual
theta-derived rational H1 maps **and** that period on the ball surface.

Work2/object-per-dimension can therefore contribute real H1 matrix proposals,
relations, lattice marks and retained choices. It cannot replace the surface
fundamental class/four-cup. The original X3 still has H4=0. The new Theory378
rank2/rank3 native maps may have nonzero second/third actions, but a factorization
through X3 still kills four-cups. These are two different obstructions: no
fourth cohomology in X3, versus zero exceptional Pfaffian on the genuine
projective surfaces constructed above. The twelve exceptional cycle targets,
index625 target lattice, H1 isogeny2025 and cross-piece integral5 gluing remain
separate unsolved comparisons.

## G1 executor: marked Hodge matrices and ordered cup

`hodge_cup_checker_v1.py` accepts the schema
`MarkedCyclotomicHodgeFourCupInput-v1`. It checks exact rational/algebraic
coordinates in Q(zeta_m), 3<=m<=60, even matrix dimensions at most32,
P^2=P and P+conjugate(P)=I, rational H1 pullback matrices H satisfying the correctly typed identity
R*H=H*P, nonzero selected Hodge vectors, and
an explicitly supplied alternating four-cup. A sparse tensor contracts by the
ordered determinant. A declared polarization-Pfaffian tensor contracts by
B12 B34-B13 B24+B14 B23 and its supplied rational multiplier. Alternating,
nondegenerate and Hodge-bidegree conditions on B are checked. Positivity,
projectivity, source CM sign relation, realization and correctness of the
supplied geometric cup tensor remain independently proved premises.

For each actual CM15 universal receiver, the embedding matrix
N_{u,k}=zeta^{uk} identifies the E power basis with split coordinates.
P=N^{-1}diag((1+v(u))/2)N and alpha_lambda=N^{-1}e_lambda are literal
algebraic Betti matrices/vectors. The executor verifies both rank32 receivers
and obtains zero. Its multiplier1 describes a normalized Lefschetz tensor;
zero is independent of the actual nonzero geometric normalization. The
separate written proof above establishes the geometric zero.

On the actual E_i squared, with oriented integral coordinates
(dx1,dy1,dx2,dy2), the checker also executes a positive four-cup. The maps are
rational multiples (1/2,3,5,7) of the two projections, using holomorphic slots
on the first two and antiholomorphic slots on the last two. This is a
permutation/pairable switch control, not an exceptional CM15 solution.
Changing 1/2 to2 changes the computed period by4. Non-Hodge rational maps,
wrong selected slot, zero alpha, degenerate pairing, false projector and
boolean coefficients are rejected. All inputs and actual responses are
retained. The public CLI is

    campaign-code/theory361/run-python.sh campaign-code/theory378/geometry/hodge_cup_checker_v1.py campaign-code/theory378/geometry/hodge-CM15-switch1-v1.json

## G2. Exact cycle coordinates with integral and Chow guards

The precise source is 2610.01731, HodgeStd-padic.tex1721--1749, proposition
Qstructure. Given already supplied algebraic cycle generators spanning the
specified cohomology and an invertible rational intersection Gram matrix G,
actual rational intersection numbers b yield coordinates G^{-1}b. This
constructs coordinates, not missing cycles or a missing spanning theorem.

The pure-Python `cycle_gram_checker_v1.py` implements exact rational Gaussian
elimination with strict symmetric nondegenerate input, bounded dimensions and
coefficients, equation rechecking and least common coordinate denominator.
It reports integer-coordinate membership **conditional on the supplied
spanning premise**. Neither Chow equality nor full lattice saturation follows.

A live new receiver is E x E with actual divisors A=E x{0}, B={0}x E and
3Delta. Their Gram matrix is [[0,1,3],[1,0,3],[3,3,0]], determinant18.
For the actual diagonal Delta, b=(1,1,0) and coordinates(0,0,1/3).
For the changed actual target A+B, b=(1,1,6) and coordinates(1,1,0).
Thus the source theorem executes and exhibits a genuine index3 failure in
the supplied integral generator lattice. It does not identify the entire NS
or Chow group. Singular and nonsymmetric matrices are rejected.

    python campaign-code/theory378/geometry/cycle_gram_checker_v1.py campaign-code/theory378/geometry/gram-E-square-index3-v1.json

## G3. Actual nonplane surfaces on the literal cubic329 and liaison closure

Use exactly F and I_S=(x5,q1,q2,q3) in theory329-scroll-receiver.json, where
q1=x0*x2-x1^2, q2=x0*x4-x1*x3, q3=x1*x4-x2*x3. For each of
Q=q1, q1+q2+q3, q1+2q2+3q3, compute

    I_T=(F,x5,Q):I_S over Q.

The stored exact rational ideal quotients are saturated, have affine cone
dimension3 and Hilbert polynomial (3/2)t^2+(5/2)t+1, and contain F.
They differ from I_S and satisfy I_S intersection I_T=(F,x5,Q) exactly.
Thus these are actual proper nonplane degree3 surface schemes on the
unchanged cubic, not candidate roots of an incidence approximation.

They are integral. The smooth cubic and smooth scroll give a locally
Cohen--Macaulay codimension2 linkage in X by the regular sequence x5,Q;
the residual is locally Cohen--Macaulay and pure. Total degree3 could have
several components or a generically nonreduced component only if a degree1
plane occurred. The completed Theory377 exclusion of **all** geometric
characteristic-zero planes rules this out. The residual has one degree3
component with generic multiplicity1; an unmixed generically reduced scheme
is reduced. This uses the old no-plane theorem as a necessary input, not a
replayed plane search.

Their class is [T]=2h^2-[S] in CH2(X), by the actual complete intersection
cycle. Hence their residual modulo V=Qh^2+Q[S] is zero. With the existing
Gram matrix [[3,3],[3,7]], T has pairings(3,-1), coordinates(2,-1), degree3
and square7. Linkage acts by reflection of the primitive direction S-h^2.
More generally if a surface class already lies in V, any actual residual
linkage by divisors ah,bh has [R]=ab h^2-[T], still in V. Iterated such
linkage cannot enlarge V. This is a bounded compiler-closure obstruction,
not an exclusion of all surfaces/correspondences on X or a claim that an
independently prescribed Hodge target has already been supplied.

## G3. All 306 symmetric CM19 special fibres and their actual factor maps

For integers 1<=a,b<=18 with a+2b not0 mod19, let C_{a,b} be the smooth
projective normalization of

    y^19=x^a(x^2-1)^b.

Its four fully ramified points are0,1,-1,infinity, so g=18. The genuine
involution tau(x,y)=(-x,(-1)^a y) commutes with the E19 action and fixes
exactly the ramification points over0 and infinity. Its quotient has genus9.
Invariants u=x^2,v=y/x^a give the actual quotient map and equation

    v^19=u^(-9a)(u-1)^b.

The invariant and anti-invariant rational Hodge projectors (1+tau*)/2 and
(1-tau*)/2 therefore come from an actual quotient/Prym decomposition; their
integral denominator2 is retained.

For j=1,...,18 put f=floor(ja/19) and
D=floor(j(a+2b)/19)-floor(ja/19)-2floor(jb/19).
A basis of holomorphic character -j differentials is

    x^(f+m) (x^2-1)^floor(jb/19) dx/y^j, 0<=m<D.

Finite-branch orders and the order at infinity directly prove holomorphicity
and completeness. Tau acts by (-1)^(f+m+1-aj). Consequently these formulas
compute the actual quotient/Prym CM types, each with nine distinct labels.
For all306 admissible (a,b), neither type equals the target
Phi={1,2,4,5,7,8,9,13,16} under any of18 Galois relabelings:11,016 exact
comparisons, no hits. These are 306 presentations in one symmetry class,
not 306 independent research families. No arbitrary special fibre,
nondeck correspondence or CM19 seed outside this class is excluded. This
new result does not reuse varying-family irreducibility to reject isolated
fibres; it computes their actual maps and types independently.

## G3. Full ruled-jet splitting and the global section obstruction

Consume the actual full 11x11 fibre-infinity transition M(y) from Theory377
for E_{3,5} on S=P(O_E directsum L), deg L=1. Its coordinates split into
singleton indices0,1,5 and blocks(2,6),(3,7,9),(4,8,10). Rather than dropping
lower terms, solve the full clutching equations. For a block twisted by k,
old/new coefficient frames obey U(y)=y^k M(y)^T V(1/y).

`ruled-E35-explicit-splitting-gauges-v1.json` gives actual polynomial frames
U and V for the three blocks, with nonzero constant determinants. Exact
matrix substitution verifies this equation at k=3,4,6 respectively.
They trivialize the twisted blocks, proving the full splitting

    E_{3,5}|P1 = O + O(-2) + O(-3)^2 + O(-4)^3 + O(-6)^3 + O(-10).

This is an explicit clutching proof, not only a rank guess. Independently,
solving global section Laurent equations at twists0,...,12 gives dimensions
1,2,4,8,15,22,32,42,52,62,73,84,95, and determinant degree-48, agreeing with
all eleven summands. The nonlinear transition terms are essential: replacing
them with the graded diagonal would miss the two O(-3) factors.

Untwisted restriction has precisely one global section, v^5. On the full
elliptic ruled surface, the fifth power of the pulled-back nonzero base
holomorphic differential gives this section on every fibre. The quotient
by its trivial line has no fibre sections. A global section of that quotient
restricts to zero on every fibre and is therefore zero. Hence

    H0(S,E_{3,5}) = C * (pi*dx)^5.

All global weight-five invariant jet differentials vanish on vertical jets.
The full local rank11 object thus does not supply a global system separating
vertical jets or the missing categorical response. This is a stronger
receiver-local obstruction than the old negative top quotient, but it is
not an all-weight theorem, a Floer computation, or a nonexistence theorem for
other support/local/changed-carrier constructions. The spin/background and
retained metric/prior maps remain separate guards.

## Independent Gram spanning hostile supplied by root

The exact arithmetic checker deliberately cannot certify the geometric
spanning premise. On the same actual E_i x E_i, let Gamma_i be the graph of
multiplication by i and put eta=Gamma_i-A-B. Then Gamma_i intersects each of
A,B once and Delta in deg(i-1)=2. Since A^2=B^2=Delta^2=Gamma_i^2=0 and
A.B=A.Delta=B.Delta=1, eta has pairings zero with A,B,3Delta, while
eta^2=-2. Thus eta is a nonzero divisor class invisible to the three supplied
Gram observations. Both target0 and targeteta yield the same input b=0.
The checker reconstructs the zero coordinates; membership is valid only
under the **additional** premise that the target is already in the supplied
rational span. This is a live geometric retained-data collision, not merely
an arbitrary singular-matrix example. It is especially relevant when Work2,
object or benchmark observers are substituted for whole marked objects.

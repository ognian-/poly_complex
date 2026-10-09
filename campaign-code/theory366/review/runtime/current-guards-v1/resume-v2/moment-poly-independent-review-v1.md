# Independent advisory review of the directed moment–poly cup bridge

Verdict: **PASS for the stated ordinary integral topological conclusions**.
This is an independent receiver-local derivation, not an atlas admission,
native execution receipt, Floer construction, parent closure, or Lean proof.
Automatic promotions remain zero. No Source instance was opened and no old
proof tests were replayed. The two prior carriers are necessary mathematical
inputs to the new argument.

The candidate's substantive claims are correct. Its wording about “lost
classes” requires an explicit variance qualification: `g*` is injective;
the loss is a kernel of `g_*`, or a cokernel/additive complement of `g*`.
There is no supplied opposite-direction cohomology morphism.

## 1. Actual carriers, periods, orientations and coefficients

`theory345-overlap.md` defines X3 as the actual cubical three-skeleton of
T4=R4/(3Z)4, with all 81 vertices, 324 edges, 486 squares and 324 cubes,
and with no four-cell. We retain this carrier, rather than substituting the
full Freudenthal three-skeleton or the ambient torus. Its integral homology
is Z, Z4, Z6, Z84 in degrees zero through three. Its actual positive marked
cycles are the coordinate circles t_i, coordinate square-tori t_ij, and
coordinate three-tori t_ijk, with increasing-axis orientations.

The closed moment proof supplies the actual embedding

    i(q,y)=(q,mu(y),y,R_q y),   L0=i(S1 x S2).

Projection to (q,y) is its inverse on L0, so this is a diffeomorphism with
the product. The inherited literal closed-carrier proof explicitly fixes
q in R/(2*pi*Z), p in R/(M*Z), M>4, and R_q the positive angular rotation.
Thus the candidate's q=2*pi*x0/3 rescaling is correct on the actual carrier,
not an unstated period convention. Choose the sphere orientation through
the y coordinate, and the product orientation on L0. The reversed ambient
symplectic orientation on the first sphere does not silently change this
chosen ordinary cohomology orientation. The second fixed component remains
separate.

Kunneth over Z gives the ordinary ring with basis 1,a,b,ab, degrees 0,1,2,3,
a^2=b^2=0 and ab the positive fundamental cohomology class. These are free
integral groups. The sphere class b here is unrelated to the zero bounding
cochain denoted b in the Floer foundation discussion.

## 2. Integral H2 generation is geometric, not a rank inference

Let j:X3->T4 be the literal inclusion. The relative cellular cochain complex
C*(T4,X3;Z) has cells only in degree four. Consequently its cohomology in
degrees zero through three vanishes. In the cohomology long exact sequence,
both relative terms neighboring H1 and H2 vanish, giving integral
isomorphisms

    j*:H1(T4;Z) -> H1(X3;Z),
    j*:H2(T4;Z) -> H2(X3;Z).

The four-torus integral cohomology ring is the exterior algebra on its four
primitive coordinate circle classes. Naturality of cup under j therefore
proves that the six xi_i xi_j, i<j, form the entire integral H2(X3) basis.
This agrees with the retained literal Serre cochains: xi_i is the seam
cochain and xi_i xi_j pairs with t_kl as the integral Kronecker delta.

The relative argument does not make H3(X3) isomorphic to H3(T4). In degree
three it only injects the four ambient triple products. The other 80 top
classes remain present. No ambient four-cell is turned into a source cell.

## 3. Universal reverse-arrow obstruction

For an arbitrary continuous f:L0->X3, H1(L0;Z)=Z a gives

    f*(xi_i)=n_i a,  n_i in Z.

Since a^2=0, naturality of cup gives

    f*(xi_i xi_j)=n_i n_j a^2=0.

The complete integral basis in section 2 proves f*:H2(X3)->H2(L0) is zero.
To pass to homology without overlooking torsion, use the universal
coefficient theorem. H1(X3)=Z4 and H1(L0)=Z make both relevant Ext terms
zero, so integral H2 cohomology identifies with Hom(H2 homology,Z). Also
H2(X3)=Z6 is torsion free. If sigma is the sphere generator of H2(L0), then
for every alpha in H2(X3),

    <alpha,f_*sigma>=<f*alpha,sigma>=0.

The perfect evaluation pairing forces f_*sigma=0. This excludes every
continuous moment-to-X3 map preserving the sphere in ordinary H2, not only
a selected guessed formula. An independent topological consistency check
is that attaching the ambient four-cells does not change pi2, so
pi2(X3)=pi2(T4)=0: a sphere map into X3 is null-homotopic.

The same argument is algebraic for any degree-preserving unital ring map
r:H*(X3;Z)->H*(L0;Z): r(xi_i) is a multiple of a, hence its whole degree-two
part is zero. We do not extend this stated scope to an ungraded map,
degree-changing correspondence, Floer product, or another coefficient ring.
The obstruction alone does not claim all f_* in degree three vanish; extra
top attachment classes need separate analysis for such maps.

## 4. The degree-one pinch is an actual global construction

Use the usual CW structure on T2 with one zero-cell, two oriented one-cells,
and an oriented two-cell attached along their commutator. Collapse its
one-skeleton A to a point. The quotient T2/A is the two-cell with its whole
boundary collapsed, hence is homeomorphic to S2. The quotient map p sends
the oriented two-cell once to the sphere cell. Choose the homeomorphism's
sphere orientation so that this degree is +1. Equivalently, the exact pair
sequence uses the isomorphism H1(A)->H1(T2) to identify
H2(T2)->H2(T2,A)=Z with sign +1. Thus

    p*(b_sphere)=u1 u2.

Here u1,u2 are the primitive coordinate circle classes for period-one T2.
This CW structure on the underlying torus is allowed for defining a
continuous map; it does not replace the native subdivided X3 CW structure
or supply a literal marked native cellular matrix.

The coordinate map from T4 sends x0 to 2*pi*x0/3 and (x1,x2) to their
period-one coordinates (x1/3 mod1,x2/3 mod1). Its composition with id x p
and i defines an ambient continuous map, whose restriction is the actual
candidate

    g(x)=i(2*pi*x0/3,p(x1/3 mod1,x2/3 mod1)):X3->L0.

Every coordinate is well-defined modulo its stated period. The map is
surjective because the marked t012, with x3=0, contains the full product
of the three selected coordinate circles and p is surjective. Compactness
of X3 and the Hausdorff target also make this a topological quotient map.
Neither this existence proof nor surjectivity establishes smooth pinch
regularity, a native cellular recipe, or a symplectic map from X3.

Functoriality and the oriented degree-one calculation give precisely

    g*a=xi0,    g*b=xi1 xi2,    g*(ab)=xi0 xi1 xi2.

## 5. Primitive selected H3 and exact variance of the lost data

The actual marked coordinate cycle t012 is inside X3. The retained Serre
calculation evaluates xi012 on it to +1. This integral evaluation is a
Z-valued retraction of the cyclic subgroup generated by xi012; therefore
xi012 is primitive in the actual rank-84 H3 cohomology. This proof does not
need a four-cell or a rank-four replacement for H3. The same evaluations
on t0 and t12 prove the corresponding primitivity in degrees one and two.
Together with the unit, these give a primitive rank-four graded subring
image of the injective g*. “Rank-four” here means free rank over Z.

The covariant homology map can be stated completely in the retained
markings. It is surjective in all four nonzero target degrees:

| Degree | g_* on the actual marked source | Kernel |
|---|---|---|
| 0 | component generator -> component generator | 0 |
| 1 | t0 -> circle; t1,t2,t3 -> 0 | Z3 |
| 2 | t12 -> sphere; the other five t_ij -> 0 | Z5 |
| 3 | t012 -> product fundamental class; t013,t023,t123 -> 0; all 80 ambient-boundary classes -> 0 | Z83 |

The degree-three formula follows from evaluation on xi012 and the actual
split H3(X3)=im(d4_ambient) direct-sum Z4. The ambient-boundary subgroup is
annihilated because the selected class is the restriction of a closed
ambient triple product; equivalently, g extends continuously over T4.
This use of ambient information retains its role and does not fill those
80 cycles in the source. There is no torsion in the displayed kernels.

Dually, g* has kernel zero in every degree and free cokernel of ranks
3,5,83 in degrees one,two,three. The 83 “lost” top classes belong to this
homology kernel or a chosen/additively split cohomology complement. The
remaining cohomology of X3 is not destroyed by an injective pullback.
These exact named losses are for this g, not an asserted canonical loss
map for every possible correspondence or opposite-variance receiver.

## 6. No continuous section or graded ring retraction

A continuous section s:L0->X3 with g o s=id would induce

    g_* o s_*=id on H2(L0;Z).

Section 3 gives s_*=0, contradicting the nonzero sphere identity. This also
excludes a homotopy section with g o s homotopic to id.

If a degree-preserving unital ring map r were a retraction of g*, then
r(xi12)=b. But section 3, or the single multiplicativity calculation

    r(xi12)=r(xi1)r(xi2)=(n1 a)(n2 a)=0,

contradicts b being the nonzero sphere generator. Thus no such ring
retraction exists. The result does not assume the ring map is induced by
an actual continuous map.

There is nevertheless an explicit marked degree-preserving Z-linear
retraction R. In degrees zero,one,two,three it sends a cohomology class
respectively to its evaluation on a point, t0, t12, t012 times 1,a,b,ab.
These evaluations give R o g*=id and a primitive graded additive
complement. But R(xi1)=R(xi2)=0 while R(xi1 xi2)=b, so R is not a ring map.
“Module” in this splitting means a graded Z-module, not an unstated module
over either full cohomology ring or a topological inverse.

## 7. Limits and required successor tests

The positive result is an actual continuous directed producer with an
injective primitive ordinary integral cup pullback; the negative result
is a universal obstruction to the opposite continuous-map adapter and
to the stated graded ring retraction. Neither settles the broad object,
poly, fold, geometric compiler or categorical-Kahler parent. The complete
original questions and all native, retained-choice and correspondence
facets must stay open in the successor.

Required new work is a marked native cellular construction of g with all
addresses, orientation signs, boundaries and selected class images; a
native record of its full lost-class subgroup/complement; and explicit
cup/cochain coherence rather than inference from a homology-only matrix.
Cellular approximation or the present continuous formula alone supplies
none of those matrices. A quotient/additive splitting must not be silently
cast to a multiplicative or geometric inverse. Changed coefficients,
source skeletons, target component, markings or variance require a new
receiver check.

A Floer/quantum response additionally requires the pending Kunneth or quilt
producer, Novikov coefficients, grading, spin and virtual-regularity
choices, and actual continuation/composition checks. Conditional on the
planned nonzero Novikov-weighted sphere square, the ordinary relation
b^2=0 cannot be transported verbatim as that quantum product relation;
an adapter needs a different product/receiver contract. The planned product
has not been constructed by this review. Common zero potential and minimal
Maslov four do not imply its multiplication or a functor.

No Hamiltonian identification, algebraic correspondence, Hodge cycle,
metric/Jacobian law, RDIC or Gamma relation, analytic error estimate,
whole-parent closure or automatic search promotion follows. The pinch
orientation and degree, the integral coefficient ring, the marked selected
coordinate cycles and the explicit arrow directions remain essential guards.

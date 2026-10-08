# Theory358 independent geometric attacker

This is an advisory packet for root adjudication. Twenty receiver questions
were frozen in `questions-before-source.json` before any new source retrieval
or producer construction. The baseline is
`16952bedd1a1fac8336b15a09edff81786710b05`. All broader commitments remain
partial. No source-global theorem or standing benchmark gate is promoted.

## A. The literal cubic has no rational plane over Q2

Let F be the exact integral cubic in `theory329-scroll-receiver.json`.
We enumerate every three-dimensional subspace of F2^6 in its unique reduced
row-echelon representation. The twenty pivot charts have a total of
1395 points, the Gaussian binomial [6 choose3]_2. Restriction of the cubic
is checked as a polynomial, including every degree-three coefficient.
Pointwise vanishing alone is insufficient in characteristic2: x²y+xy²
vanishes at all F2 points but remains a nonzero polynomial.

There are six contained planes modulo2. In the open Grassmannian chart
around each, normalize the pivot minor to the identity. All **nine** entries
in the complementary three columns vary in a lift. Entries that are zero
only because of reduced row-echelon order are not fixed at later levels.
For a lift B modulo q=2^e, substitute B+qC into F. Modulo2q,

`coeff(F|_(B+qC)) = coeff(F|_B) + q J_B C`.

The ten cubic coefficients therefore give an exact affine linear system
over F2. Enumerating its complete affine solution space gives the counts

| Modulus | 2 | 4 | 8 | 16 | 32 |
|---|---:|---:|---:|---:|---:|
| Contained plane charts | 6 | 8 | 7 | 2 | 0 |

Every inconsistency retains its augmented row reduction and original matrix.
Every surviving lift is checked again by direct polynomial restriction.
An independent Sage program uses Sage polynomial substitution over ZZ and
its finite-field linear solver/right kernel, without importing the new
parser or affine solver. It reconstructs all1395 reductions and the same
five counts. See `independent-sage-cubic.json`.

A Q2 plane would extend to a Z2 point of the proper Grassmannian by the
valuative criterion. The cubic-containment incidence is closed. Its equations
vanish on the generic point and thus on the torsion-free Z2 family. Reduction
would give a plane modulo32, which the complete computation excludes.
Consequently this exact cubic contains no Q2-defined plane, hence no
Q-defined plane. This improves the old directrix-containing exclusion.

This conclusion does not exclude extension-valued or complex planes, traces
of cycles defined over extensions, or non-plane surfaces. In particular,
rational Chow coefficients on a complex variety do not require a cycle
defined over Q. No independently certified new rational Hodge target outside
Qh²+Q[S] has been produced. Modulo3 the analogous complete census has5
planes; lift counts5,8,4,1,1 through243 retain a contrasting local route.

## B. A new six-coordinate Gale receiver and actual full middle cycle maps

Choose six distinct rational nodes a_i, initially (0,1,2,4,7,11), and put

`w_i = 1/product_(j≠i)(a_i−a_j)`.

Let P have rows1,a,a² and Q=P diag(w_i). Lagrange interpolation gives
sum_i w_i a_i^k=0 for k=0,...,4. Thus P Q^T=0. All twenty maximal
minors of P are nonzero Vandermonde determinants; those of Q are their
nonzero weight multiples. The executable certificate records every minor.
Here the Gale parameters are d=d'=2,m=6, root exponent n=2.

Define actual projective surfaces

`X_P={Q*(x_i²)=0}`, `X_Q={P*(y_i²)=0}` in P5.

A nonzero vector of either coordinate-general row plane has at most two
zero coordinates. At a point of either surface, at least four coordinates
are nonzero. The Jacobian of its three quadratic equations then has rank3,
because any three relevant columns are independent. These are smooth
complete intersections of three quadrics, degree8. Adjunction gives trivial
canonical bundle. Their Koszul resolutions give h^0(O)=1 and h^1(O)=0;
they are connected K3 surfaces.

The literal morphism

`f:X_P×X_Q -> Q4={sum z_i²=0}⊂P5, z_i=x_i*y_i`

has no base point: the two sets of zero coordinates together have size at
most4<6. Orthogonality gives the target equation identically. Its projective
graph is cut out by the two source ideals, the target equation and all
z_i x_j y_j−z_j x_i y_i, with irrelevant-ideal saturation. No root selection
is needed for f itself.

The hyperplane pullback is h1+h2, an ample class on the product. A positive
dimensional fibre would carry a trivial restriction of this ample line
bundle, which is impossible. Thus f is finite and, by equal dimensions,
surjective. Its degree is

`integral(h1+h2)^4 / integral_Q4 h^4 = 6*8*8/2 = 192`.

Choose algebraic square roots alpha_i²=w_i over C. The diagonal map
j_plus:y_i=alpha_i x_i is an actual isomorphism X_P→X_Q, since
P diag(w)=Q. Its graph maps to the maximal isotropic plane
M_plus=P diag(alpha). Restricted to the graph, f is the squared-coordinate
cover of that plane, of degree2^5=32. Negating alpha_0 gives a second actual
isomorphism j_minus. Its target plane is the image of M_plus under a
single-coordinate orthogonal reflection. The two maximal planes belong to
opposite ruling components: their vector intersection has dimension2,
whereas the same-component parity is odd for maximal dimension3.

In Q4 the two ruling plane classes form the full middle H4_Q basis. Their
intersection matrix is diag(1,1). Indeed the normal-bundle computation is
c(N)=(1+h)^3/(1+2h), whose degree-two coefficient is1. A degenerate
two-hyperplane section in split coordinates u1v1+u2v2+u3v3=0 is the union
of one plane from each ruling, so h²=M_plus+M_minus; cross intersection
is consequently0. This also gives an alternate algebraic proof of the
full target span, independent of character-level source claims.

The actual rational coefficient cycles

`(1/32)[Graph(j_plus)]`, `(1/32)[Graph(j_minus)]`

push to M_plus and M_minus. Every declared middle target class aM_plus+
bM_minus has the explicit source-cycle preimage with coefficients a/32,b/32.
The graph cycles have codimension2 on the fourfold source product; proper
push preserves their codimension. Radical equations over a number field
and Q Chow coefficients on complex varieties are kept separate.

This is a genuinely higher-dimensional Gale target and a new actual cycle
producer. It is not the retained cubic, octic, a non-Lefschetz CM tensor, or
the prescribed full-Clifford Kuga–Satake embedding. The source perfect-Gale
passage at2758–2878 was read, but the degree and graph-cycle arguments above
are independently reconstructed. Broader generalized parameters and marked
maps into the standing target remain pending.

## C. Nonconstant actual bi-Rees degeneration and failed geodesic guard

On P2 over characteristic0 let q=xy−z² and D=V(q)+V(z). The conic is
smooth and meets the line transversely at two points; D is SNC and
anticanonical. The valuations ord_q and ord_z are actual boundary lc places.
In the UFD k[x,y,z], intersections of their nonnegative filtration ideals
are (q^a z^b). Their extended bi-Rees algebra is generated by t1,t2 and
U1=q/t1,U2=z/t2, with ordinary x,y,z. Eliminating z=t2U2 gives

`R=k[t1,t2,x,y,U2,U1]/(xy−t1U1−t2²U2²)`.

The grading is deg(x,y,U2)=1,deg(U1)=2 and deg(t1,t2)=0. The displayed
polynomial is monic in xy for an appropriate monomial order. Standard
monomials never contain both x and y. They form a free k[t1,t2] basis,
and the degree-m count is binom(m+2,2). The Hilbert-series proof is
(1-u²)/((1-u)^3(1-u²))=1/(1-u)^3; cutoffs through12 are independently
counted by code. Every graded piece is free, so relative Proj is flat.

For t1≠0 eliminate U1 to obtain P2. At the origin the fibre is xy=0 in
P(1,1,1,2), two weighted-projective components. Thus the family is genuinely
nonconstant. The marked conic closes to U1=0, whose central fibre is two
reduced P1 components. Its prime source divisor has split centrally.

The selected source2609.22737:945–1021 requires a finitely generated
**geodesic** simplex and geometrically integral fibres, besides lc-klt,
Cartier, base-change and vanishing hypotheses. Our reducible central fibre
exhibits the failed geodesic guard. This is a native extended-Rees producer,
not an application of that stronger theorem or a compiler-specific cycle
comparison. The source's shifted anticanonical grading can be obtained by a
Veronese and degree-dependent shifts, which do not repair reducibility.

## D. Retained choices and thimble transport after base change

Blow up the unique node of the projective family
x0x1+x2²=t²x3² after s=t². Locally x3=1 this is the ordinary quadratic
threefold node. In the X0=1 blowup chart,

`x0=r, x1=r(T²−z²), x2=rz, t=rT`.

The total chart is A3_(r,z,T), and the central equation is rT=0. The global
exceptional surface is the smooth projectivized tangent quadric E=Q2;
the strict central surface is F2; their intersection is a smooth conic.
The X1 direction chart is symmetric. In the X2 direction chart the strict
transform is XY+1=T² with t=rT; its gradient (Y,X,−2T) never vanishes,
and T=0 is a smooth divisor. In the t direction chart it is XY+Z²=1
with t=r; its gradient (Y,X,2Z) never vanishes. These four charts cover the
exceptional surface and show smooth total space and reduced normal
crossings. This is an actual proper semistable model
over t. The canonical blowup retains the deck involution T→−T, which swaps
the rulings of E, without selecting a single small resolution.

Over the original base s the same function is s=(rT)², so multiplicity2
returns. Semistable descent over s is not supplied. A positive radial lift
of the old thimble becomes [0,R]×S2 in the blowup. Its boundary is the
outer sphere minus the exceptional real sphere. The latter is the retained
ruling difference and cannot be discarded. Thus the new model transports
the old sphere class into E rather than turning it into a fibrewise boundary.

For changed dimensions n=5 and7, the real ball in the total family
sum z_i²=s supplies actual integral singular chains bounding S4 and S6.
Coning the 2^n facets of the oriented cross-polytope gives32 and128
simplices. The code checks every internal seam and exact outer boundary.
The smooth fibre sum z_i²=1 retracts to the real sphere: writing z=x+iy
gives x·y=0 and |x|²=1+|y|², identifying it with the tangent/cotangent bundle
of S^(n−1). Its sphere generator is nonzero. These are total-family fillers,
not the unsupplied general ruling-triple or ambient marked boundaries.

## E. An actual saturated Hermitian example

Use the smooth Hermitian cubic surface sum x_i³=0 over F4, q=2. Enumerate
all357 points of Gr(2,4)(F4), retaining the actual two-row line matrices.
Total isotropy for the Hermitian form u·v² gives exactly27 contained lines.
Their equations are literal F4 equations. Two distinct lines meet exactly
when their combined matrix has rank3. Six mutually skew lines are chosen,
then a seventh meeting exactly two of them. Their actual intersection Gram
has diagonal−1 and two off-diagonal1 entries from the seventh line; its
determinant is1. Self-square−1 follows from adjunction on a cubic surface;
distinct meeting lines intersect transversely with multiplicity1.

The classical smooth-hypersurface Betti formula, also explicitly stated in
2610.01731:496–507, gives b2=7. Numerical divisor rank is at most b2, and
our nondegenerate Gram gives rank at least7. Thus N1 has rank7. If our
unimodular line lattice had index d in N1, its Gram determinant would be
d² times the integral determinant of N1. The equality1 forces d=1.
This proves integral numerical saturation on this actual Hermitian surface,
conditional only on the named standard cohomology/rank facts, not on the
source's still-open general saturation assertion at1910–1950. No higher
Hermitian target or arbitrary finite-cover descent is thereby completed.

## F. Other conserved passes and source boundaries

For B=Jac(y²=x7−1), phi:x→zeta7x has holomorphic eigenindices1,2,3.
Irreducible Phi7 makes H1 a rank-one Q(zeta7) module. We retain all six
physical action labels and their entire three-coordinate sign functions.
Of1296 ordered four-slot tensors,90 are balanced at every Galois coordinate;
every one pairs into two opposite-label factors. This is a new primitive-field
fixed-arity obstruction to producing a non-Lefschetz physical tensor by
relabeling these same factors. Other types, fields and arities remain open.
The CM source332–398 and Weil source263–287 explicitly import a general
CM theorem; their proximity supplies no native coefficient/marking producer.

The Kuga–Satake selected source75–121 requires an actual marked K3,
polarization, full Clifford module and CH2 correspondence with its prescribed
normalization. The new K3 Gale graph lands in Q4, not the abelian target.
Nothing identifies it with that tensor. The higher target obligation remains
pending rather than being closed by the generic source theorem.

For the moment correspondence change the integer weight to k=2. The full
primitive still cancels: 2z dtheta+z dphi−z(dphi+2dtheta)=0. Native Novikov
operations and the response are absent. A source-formal warning at
2609.12033:425–454 is retained: its scalar equation m1²=m0(1)Id cannot be
used without checking curved A-infinity/unit conventions. In the Z/2-graded
curved matrix DGA D=T sigma_x, curvature m0=D²=T²I and d=[D,−]_super,
one has d²=[T²I,−]=0 while the curvature is nonzero. This is a formal
guard control, not a counterexample to the source's geometric unobstructedness
theorem or its separately imported analytic hypotheses.

On the actual diagonal C2×C2 subgroup of SL3(Z),
sigma((a,b),(c,d))=(−1)^(bc) is a normalized cocycle. All64 triples are
checked. Its commutator on the two generators is−1. Scalar coboundaries
on an abelian group are symmetric, so it is not a coboundary. The group
acts on rational flags and their incidence. This supplies a changed finite
nontrivial twist, not an extension to a whole lattice or a rigidity theorem.

For compact-type E∪E, actual rigidified gluing gives a product of Picard
torsors in a declared compatible general stability chamber. Component swap
exchanges rank-two H1 blocks; on the one-dimensional top H4 its Koszul
sign is(−1)^(2*2)=1. The fibre's H2 dimension6 and H4 dimension1 do not
supply the universal stack's six degree4 cycle generators. Source2610.01829
473–510,1096–1115 retains relative rigidification, stability and generation
imports as additional guards.

A changed proper definable graph is [X0:X1]→[X0³:X1³], with saturated
bihomogeneous graph ideal(Y0X1³−Y1X0³). It has no base point and is an
actual proper algebraic comparison, not effective equations for the unspecified
period map. The contradictory full-faithfulness wording in survey2610.00335
619–654 is not adopted; the inherited corrected primary GAGA guard stays.

The changed rank-deficient affine map(x,y)→(x+y,2x+2y) has empty pullback
at(1,3), and line(s,1−s) over(1,2). Literal constraints are tested without
inventing nonlinear inverses. The source2609.28489:402–433 is about
scheme-centre base change and affines requiring re-covering; it is not a
generic compiler input cast.

Selected four- and six-simplex prisms under the affine volume-preserving
shear H_t(x)=(x1+t x2,x2,...,xn) use n+1 oriented prism simplices. Every
seam is checked in dP+Pd=top−bottom. The actual singular homotopy is
obtained by composition, and the selected mapping cylinder has a geometric
retraction(x,t)→(x,(1−s)t). Its existence preserves old nonzero homology.
Source weak-globular upper completion/coherator arities and the complete
simultaneous routed boxes/observer avoidance are still absent.

For a positive-dimensional formal torus the prospective q-deRham term
d_q(T^p)=[p]_q T^p dlogT retains the nonunit factor[p]_q. The selected
prismatic source343–380 requires an actual perfect A_inf complex, branch
and crystalline comparisons and generic acyclicity;551–567 treats only the
point. No torus prismatic complex, Frobenius/Nygaard matching maps or
completed tensor/infinite-limit exchange was supplied. The degree-zero
Laurent sector survives; a point length cannot fill this positive-dimensional
receiver. This remains a watched missing producer.

Current search was actually exercised through its default CLI and its
callable federated source service. Retrieval packets preserve all20 queries.
The cubic query retrieves a **cubic-surface** Cartier-family source, not a
plane producer for the pinned cubic fourfold. Its selected827–865 passage
uses relative Cartier and flat base-change conditions. This receiver mismatch,
the non-geodesic multi-Rees example and the curved-DGA control form the
cross-paper/historical surprise pass. Source proximity and agreement are
not authority; `automatic_promotions=0` throughout.

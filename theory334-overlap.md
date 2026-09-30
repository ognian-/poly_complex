# Theory334 — native integral cup arithmetic on a geometric torus

Baseline: Theory333 closure `adfc6bc87ff4f5f90f725eb1194c39f11eb67e85`.
This is conditioned work after `theory334-blind-sentinel.md/json` froze.
The constructor/source reader is the reused Theory333 overlap thread, not an
independent fresh-agent sample. Only this lane's six assigned files are edited;
there are no child agents, commits, atlas/grammar edits or corpus mirror writes.
All promotion decisions belong to the main receiver-local adjudicator;
`automatic_promotions=0`.

The discovery is an actual geometric integral cochain ring with native integer
comparison witnesses. This does not identify arbitrary Čech-form inputs with
these cochains, construct an all-arity A-infinity transfer, or produce an
algebraic/Hodge cycle. Those inherited debts remain open.

## 1. Carrier, lifts, orientation and occurrence data

Let m,n≥3. In R² use vertices (i/m,j/n), integer i,j. Subdivide each rectangle
by its southwest-to-northeast diagonal. Its two **positively oriented** triangles
have covering-grid vertices

    T0(i,j)=((i,j),(i+1,j),(i+1,j+1)),
    T1(i,j)=((i,j),(i+1,j+1),(i,j+1)).                 (1)

Quotient by translations (m,0),(0,n) in grid coordinates, or by Z² in geometric
coordinates. Vertices are represented by 0≤i<m,0≤j<n and ordered by the integer
label j*m+i. Each cell retains its oriented vertex list, globally sorted vertex
list, the covering-grid lifts in that sorted order, and the orientation sign s_t
of the permutation from its geometric list to its sorted list. Each globally
ordered edge e=[u,v] retains the displacement Δ_e of its covering occurrence and
the integer winding

    w_x(e)=(Δ_x(e)-(i_v-i_u))/m,
    w_y(e)=(Δ_y(e)-(j_v-j_u))/n.                    (2)

The same edge's two triangle occurrences yield the same ordered lift difference.
This fact is checked on construction; it is not assumed from a vertex label.

The geometric realization is the actual torus R²/Z². Indeed, the affine maps on
(1) agree on shared faces and are equivariant for the indicated lattice. Before
quotient they tile R² without overlapping interiors. In the quotient a simplex
is embedded: its coordinate span is at most one grid unit, whereas a nonzero
deck translation is at least three in a changed coordinate. The unordered
pair {i,i+1} in a coordinate uniquely determines its cell interval modulo m≥3,
and likewise for n. No two distinct cell halves have the same three quotient
vertices; an edge has one consistent lift up to common deck translation.
Thus the quotient is an honest finite simplicial complex with the same face
identifications as this tiling, not merely a complex with torus-like ranks.
The induced realization map is a continuous bijection from a finite compact
complex to the Hausdorff quotient, hence a homeomorphism. Equivalently its local
stars are the ordinary triangulated plane stars and its fundamental rectangle
has the opposite-side identifications of [0,1]².

There are mn vertices, 3mn edges (horizontal, vertical, diagonal), and 2mn
triangles. The chain bases are globally ordered simplices. Signed boundaries are

    ∂[u,v]=[v]-[u],
    ∂[u,v,w]=[v,w]-[u,w]+[u,v].                    (3)

Every ordered triangle stores these three actual edge incidences, not a proposed
cell filler. The fundamental chain z=Σ_t s_t[t] has ∂z=0: each physical edge
occurs twice with opposite induced orientations. Its signed affine area is
Σ_t s_t*det(ordered lifts)/(2mn)=1. Both incidence cancellation and area are
executed checks. The sorted signs cannot be erased while retaining z.

## 2. Integral winding cocycles and an explicit H¹ reduction

Define α(e)=w_x(e), β(e)=w_y(e) over Z. For each lifted triangle its three
displacements telescope, as do its three base-chart differences. Hence δα=δβ=0
with exactly (3)'s signs, including seam triangles. These are native integral
cochains, not floating point form integrals or numerically fitted rows.

The positively directed bottom horizontal loop h and left vertical loop v have
their actual signed edge chains retained. They are cycles, and (2) telescopes to

    α(h)=1, α(v)=0, β(h)=0, β(v)=1.                 (4)

For an arbitrary integral 1-cocycle a let A=a(h), B=a(v). Then

    c=a-Aα-Bβ                                                     (5)

is an integral cocycle with zero horizontal and vertical periods. Here is an
explicit integer primitive, including a proof that every retained edge is paid.
Set f(0,0)=0; sum c along the bottom row to (i,0), then sum along the i-th vertical
column to (i,j). These sums use directed edge values with their ordered signs.
Triangle closure says the diagonal value equals the horizontal-plus-vertical
path across its triangle. Adding the two triangle equations says that the four
directed edges of each square sum to zero. Induction up rows using this square
identity proves f(i+1,j)-f(i,j) equals c on each non-seam horizontal edge; the
definition proves it on non-seam vertical edges; triangle closure proves it on
every non-seam diagonal. Summing square identities across a strip shows that
horizontal periods of all rows equal A(c)=0 and vertical periods of all columns
equal B(c)=0. Thus the same differences hold across both periodic seams. The
remaining seam diagonals again follow from their triangle equations. Therefore

    a=Aα+Bβ+δf                                                    (6)

on **all** edges, with integer f and f(0)=0. The public checker reconstructs f
and verifies (6) on every retained edge. Coboundaries have zero periods by (3)
and the fact h,v are cycles. Equations (4)–(6) prove H¹(K;Z)=Zα⊕Zβ with no
torsion, not just its rational rank. Connectedness of the grid proves H⁰=Z.

## 3. An integral H² quotient and a native tree-flow filler

Write a 2-cochain c in the oriented coordinates q_t=s_t*c([t]). Evaluation on
z is Σ_t q_t. For an ordered edge dual cochain e*, the two nonzero coordinates
of δe* are +1 and -1 in these oriented coordinates. Its image is the difference
of the two incident triangle coordinate vectors, with the actual incidence sign.

The dual graph is connected: the two halves of a rectangle meet across its
diagonal, and adjacent rectangles meet across their horizontal/vertical sides.
Thus its integer edge differences generate exactly the lattice of vectors whose
coordinate sum is zero. This assertion has a direct constructive proof. Choose
a breadth-first spanning tree rooted at triangle0. For each non-root child t,
let p(t) be its parent, e_t the connecting edge, and ε_t=s_t*∂[t](e_t)∈{±1}.
Let Q_t be the sum of the original charges in t's entire tree subtree. Set

    H(e_t)=ε_t Q_t, H(e)=0 on non-tree edges.                      (7)

At child t the incidence ε_t contributes Q_t; subtracting the contributions to
its children leaves q_t. At the root, the total-sum-zero hypothesis supplies its
required q_0. Hence δH=c if and only if Σq_t=0. The implementation performs this
leaf-elimination flow over integers and verifies its differential exactly.
No matrix row fitting, division by a determinant or inferred saturation is used.

Consequently H²(K;Z)≅Z by fundamental evaluation, with no torsion. There are no
chains above degree2, so all higher cohomology vanishes. Any c with evaluation1
is an integral generator; section4 constructs one as an actual ordered cup.
This is the full integral cohomology computation. Rational boundary ranks
mn-1 and 2mn-1 are only supplemental bounded computations.

An alternate topological check is genuinely available: this realization is the
CW torus with one vertex, horizontal and vertical 1-cells, and one square 2-cell
attached by h*v*h^-1*v^-1. Its cellular differentials are zero, since the signed
abelian edge coefficients of that attaching word cancel. This gives integral
homology Z,Z²,Z, and confirms the cycles used in (4). It is an actual geometric
CW description, not permission to replace a different receiver by rank labels.

## 4. Ordered Alexander–Whitney cup and its signed native primitives

On the fixed global ordering use

    (a cup b)([v0,...,v_(p+q)])
      =a([v0,...,vp])*b([vp,...,v_(p+q)]).                         (8)

The chain diagonal is Δσ=Σ_p σ[0..p]⊗σ[p..k]. Expanding tensor boundary
∂(x⊗y)=∂x⊗y+(-1)^deg(x)x⊗∂y cancels the adjacent shared-cut terms and retains
precisely Δ∂σ; all other deleted-vertex terms lie wholly before or after the cut.
Dualizing with (3) therefore gives

    δ(a cup b)=δa cup b+(-1)^p a cup δb.                           (9)

Two cuts of an ordered simplex give the same three successive intervals in
either parenthesization, so cup is strictly associative. The constant vertex
cochain1 is its two-sided unit. These are native cochain statements; cup itself
is not graded commutative at the cochain level. Tests also evaluate (9) on
nonclosed inputs, not only where all differentials disappear.

For integral 1-cocycles a,b, let x=a01,y=a12,u=b01,v=b12 on a sorted triangle.
Closure gives a02=x+y, b02=u+v. Define edge cochains

    h_ab(e)=-a(e)*b(e),
    h_aa(e)=-binom(a(e),2)=-a(e)*(a(e)-1)/2.                       (10)

The first differential is

    -yv+(x+y)(u+v)-xu=xv+yu=(a cup b+b cup a)012.

The integer identity binom(x+y,2)-binom(x,2)-binom(y,2)=xy gives

    δh_ab=a cup b+b cup a, δh_aa=a cup a.                          (11)

This holds for negative as well as positive integers: k(k-1) is even for every
integer k. Thus squares have an **integer** primitive, not merely the conclusion
2[a]²=0 from graded commutativity. These formulas use the globally ordered edge
cochains; recomputing a nonlinear formula on a reversed orientation and calling
it the same cochain would change the receiver.

For α cup β, only T1(m-1,n-1) contributes. Its globally ordered vertices are
(0,0),(m-1,0),(m-1,n-1); its lifted coordinates are (m,n),(m-1,n),(m-1,n-1).
Both relevant winding values are -1, the cup value is1, and s_t=+1. For β cup α
only T0 of that corner contributes, cup value1 but sorted orientation -1.
All other triangles lack at least one of the needed distinct seam crossings.
Therefore, with γ=α cup β,

    γ(z)=1, (β cup α)(z)=-1, [α]²=[β]²=0.                        (12)

This identifies γ with the generator in section3 and determines the complete
integral ring Z[α,β]/(α²,β²,αβ+βα), |α|=|β|=1. It is the exterior algebra on
two degree1 generators, with the relation proved by the actual primitives.

For a=Aα+Bβ+δf and b=Cα+Dβ+δg, cohomology multiplication is the native map

    Z²×Z² -> Z, ((A,B),(C,D)) -> A*D-B*C.                         (13)

There are two independent native routes to the exact class comparison. First
the cochain a cup b-(AD-BC)γ has zero fundamental evaluation, so (7) supplies an
integer primitive. Second set a0=Aα+Bβ,b0=Cα+Dβ and use (9):

    H_formula=AC*h_αα+BD*h_ββ+BC*h_αβ
              +f cup b0-a0 cup g+f cup δg.                       (14)

Equations (9),(11) imply δH_formula=a cup b-(AD-BC)γ, with the minus sign on
a0 cup g forced by |a0|=1. Both arrays and both differentials are emitted and
checked. They need not select the same primitive; their difference is a closed
1-cochain, which is legitimate primitive ambiguity rather than a contradiction.
The receiver explicitly computes tree filler minus formula filler, its integer
periods (P,Q), and the basepoint-zero potential f_route for the zero-period
remainder. Thus it verifies

    H_tree-H_formula=Pα+Qβ+δf_route.                              (15)

For the default integral-laws fixture (P,Q)=(8,-6), so the two primitives'
difference is **not** a coboundary. Its actual potential values in vertex order
are `(0,9,10,8,-1,3,5,6,1,5,3,5,5,8,5,7)`. Equality of their differentials
does not manufacture a native 0-cochain comparison: the nonzero period vector
is the exact residual. The simpler α,β fixtures have zero route difference.
No atlas higher coherence is inferred from equality of differentials alone.
For the nonconstant integral-laws fixture, periods are (2,-3),(1,2), and the
fundamental cup is7, its reverse -7; the squares are nonzero 2-cochains before
their formula primitives are applied.

## 5. Actual circles, a transverse point and the class/intersection relation

Orient the torus by dx∧dy. Let V be the circle x=1/(3m) directed upward, and L
the circle y=2/(3n) directed leftward. They meet at the actual point
(1/(3m),2/(3n)), in one interior geometric triangle, with tangent determinant
det((0,1),(-1,0))=+1. The point is not a grid vertex or diagonal: its coordinates
within the first rectangle have fractions1/3 and2/3. These are honest smooth
transverse circles with a signed intersection, not a cup scalar renamed a point.

Translation strips give actual singular 2-chains between V and the vertical
grid loop, and between L and the negative horizontal grid loop. They determine
their homology classes v and -h in the CW/period basis. The convention
∫_T ξ∧η=∫_PD(ξ)η identifies PD(α)=V and PD(β)=L: η=dx,dy verifies both signs
on a full H¹ basis, using (4). Their ordered intersection matrix is

    V⋅V=0, L⋅L=0, V⋅L=+1, L⋅V=-1.

The self intersections use small disjoint parallel translates, not an improper
intersection of a curve with itself. Thus the signed cycle combinations
A*V+B*L and C*V+D*L intersect with degree AD-BC. Equations (12)–(14) prove that
this is exactly the fundamental evaluation of their corresponding cohomology
cup classes. The comparison is receiver-local and degree-correct: real oriented
codimension1 circles / H¹, real codimension2 point / H². If one regards this
torus as an elliptic curve, these real circles do not become algebraic divisors;
an algebraic divisor there has real codimension2. No Hodge production follows.

## 6. Object-per-dimension arithmetic and guarded execution

The chain/cochain objects are C⁰,C¹,C² of ranks mn,3mn,2mn, with actual δ and
ordered cup maps C^p×C^q→C^(p+q). The resulting cohomology objects are Z,Z²,Z,
with scalar multiplication in degree0, (13) in degrees1×1, and zero products
above degree2. `ring_product` implements these integer coefficient maps, not an
operation on anonymous rank labels. Unit, associativity, bilinearity and graded
commutativity follow from these displayed maps; (10),(14) lift the nontrivial
relations back to native cochain witnesses.

Keep five coordinates distinct: ambient real dimension2; chain/cochain degree;
cohomology carrier rank1,2,1; binary law arity2; and the primitive's degree1.
None is the atlas's unrelated relative-address or proof-forest rank. This is
constructive cohomological arithmetic for the original Work2 direction, not
the assertion that every object at a numerical rank carries these laws.

`apoly/theory334_overlap.py` exports `fixture(mode,m=4,n=4)`, `analyze(packet)`
and `receive_packet=analyze`, with modes `torus-cup`, `integral-laws` and
`geometric-intersection`. All retain and validate the same complete native
carrier; the mode selects the profile/default cochains, not different authority.
The strict receiver admits m,n∈{3,4,5}, coefficient Z, exact entered canonical
triangulation/lifts/incidences/fundamental orientation, integer edge values in
[-64,64], and actually closed entered 1-cochains. The packet can supply any such
cocycles, not only fixture period combinations. Unknown fields, bools, floats,
wrong receiver/scope/order, deleted edge/triangle occurrences, altered lifts,
erased orientation and nonclosed inputs are rejected. Outputs retain exact
integer primitives, boundary matrices, reductions and signed cycle arrays.
Input copying prevents aliases/mutations. No external state is changed.

The written proofs above hold for this geometric grid family for every m,n≥3
and arbitrary integral cocycles. The finite public backend intentionally has
the narrower bounds just stated. Nine grids and bounded coefficient tests do
not prove the general statements: the displayed arguments do. Authority is
written native geometric/integer proof plus exact finite computational
companions, not a Lean-checked topology theorem. Tests reject a nonexistent
filler for a 2-cochain with nonzero fundamental period, and retain explicit
orientation/occurrence hostiles. All broad standing hard gates remain open.

## 7. Conditioned source challenge and retained residuals

`theory334-corpus-overlap.md/json` separately pins the read-only Binda–Saito
1412.0385v3 source. Its explicit supported dlog fundamental classes and the
proper/transverse pullback–intersection argument sharpen the same operational
discipline: retain support, degree, incidence and actual intersection domain.
The source receiver is algebraic Hodge/de Rham cohomology with modulus and
support, not this integral simplicial torus. It neither proves (10) nor supplies
an algebraic adapter for these circles. Source-scoped authority and this lane's
independently derived native proofs remain separate.

Retained debts: arbitrary Čech-form input transfer, all-arity comparison,
functorial triangulation/subdivision and chain-level cup-to-intersection maps
for arbitrary curves, algebraic-cycle/filtered-period adapter, compact-support
or noncompact variants, categorical same-object/off-diagonal realization,
equivariant building/globalization, and condensed/perfectoid comparison.
Reopen only with an actual compatible native receiver/map or changed guards;
neither equal ranks nor this torus computation discharge those obligations.

## 8. Bounded orthogonal peer challenge

After the native construction, read `theory334-uniform.md` including its
root-origin countable-compact sufficient surjectivity argument. The compact
product non-image proof correctly fixes q first, bounds each hypothetical
uniform row using its compact finite image, and then chooses one whole point
t* with all independent coordinates beyond those bounds. At that same point,
the weak-support correction has finite outer support and the weak diagonal
has one finite inner-support value. Choosing r beyond both cutoffs yields the
same nonzero d at an inner coordinate unseen by either correction. The
diagonal need not have a global bound; demanding one would weaken the attack.
The shared-coordinate diagonal hostile genuinely cancels in the denominator.

For a countable compact T, enumerating all its points and projecting q_r onto
the finite union of the supports of q_r(t_0),...,q_r(t_r) gives a genuinely
discrete-continuous row: a finite product of discrete inner coordinate targets
is discrete. Every point eventually belongs to the covered prefix, so the
remainder is pointwise finite in outer support and coordinatewise continuous,
hence lies in Ww. This checks surjectivity without assuming an additive or
canonical support selection. The countable sufficient condition does not
classify uncountable parameters or imply an iff. The product parameter cannot
be inserted into that enumeration proof. This is a bounded independent
reconstruction of these arguments, not source-category/solid authority or an
agent-agreement promotion. No colleague files were changed.

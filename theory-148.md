# Theory 148 synthesis theorem

Claim 148.200. **Scoped synthesis theorem.** Theory 148 completes Works
6302--6501 without replaying a historical Work.  It constructs a stable
local-to-global cycle-certificate pipeline, uses it to compile every rational
Hodge class on the smooth degree-seven Fermat fourfold into an explicit lazy
algebraic-cycle certificate, embeds that compiler in a persistent multiscale
relation engine, and tests the engine on K2, integral Morita, polar-Hessian,
and Fox-refinement boundaries.  Every assertion below retains its stated
carrier, coefficient field, locality, scale, and authority.

## Stable geometric charts

The chart kernel begins with the standard two-affine cover of
\(\mathbf P^1\).  With Laurent mode bound four, its Čech--de Rham total
degrees have dimensions

\[
  10\longrightarrow17\longrightarrow9
\]

and exact ranks \((9,8)\).  The signed total differential
\(D=\delta+(-1)^p d\) squares to zero, and its cohomology has dimensions
\((1,0,1)\).  The hostile unsigned totalization has eight nonzero entries in
its square.  The degree-two generator is the residue mode \(t^{-1}dt\), which
agrees through explicit arrows with the localization residue of \(dt/t\), the
unit class on the origin, and its point-Gysin image.  These carriers compare;
they are not identified by notation.

Inserting the overlap as a redundant third chart produces two natural address
maps.  Both are chain maps and an explicit cochain homotopy relates them.
Thus refinement choice changes representatives while preserving the induced
class.  On the six standard charts of

\[
  X_7:\ x_0^7+\cdots+x_5^7=0\subset\mathbf P^5,
\]

the exact identity

\[
  1=f_i-\frac17\sum_j y_j\frac{\partial f_i}{\partial y_j}
\]

certifies smoothness in characteristic zero (and away from characteristic
seven).  Local equations differ by recorded degree-seven units, and their
pair inverses and triple transition cocycles close exactly.

A separate metric laboratory uses four intervals centered at
\(0,1,2,3\) with radius \(11/10\).  Its nerve has f-vector
\((4,5,2,0)\) and Betti vector \((1,0,0,0)\).  Uniform shrink below
\(1/10\) preserves the nerve, while shrink \(3/20\) destroys the two
distance-two edges and both triangles.  An affine scale-three map transports
all margins and the threshold exactly.  This proves a quantitative metric
refinement law, not metric--algebraic descent.

## A local-to-global cycle certificate

The cycle backend separates an algebraic cycle from its cohomological shadow.
A certificate records homogeneous and localized equations, regularity,
Koszul exactness, codimension, Jacobian rank, saturation, effective projective
coverage, face admissibility, conormal transitions, triple descent, coefficient
field, and the exact comparison theorem being used.

For the matching plane

\[
  L_0=x_0+x_1,
  \qquad L_1=x_2+x_3,
  \qquad L_2=x_4+x_5,
\]

the Fermat equation factors as \(F=\sum_iL_iQ_i\).  The plane has codimension
three in \(\mathbf P^5\) and codimension two in \(X_7\).  On three local
patches it is an LCI with two generators; exact transition matrices have
unit determinant, inverse correctly, and satisfy the triple cocycle.
Projective coverage is certified by

\[
  (A_0,A_1,A_2)^{16}\subseteq(A_0^6,A_1^6,A_2^6).
\]

There are 153 degree-sixteen monomials and each is divisible by a sixth power.
The bound is sharp because \(A_0^5A_1^5A_2^5\) fails in degree fifteen.
The linear ideal is saturated; the control ideal \((x^2,xy)\) is not, and
the regular sequence \((x,y)\) is separated from that nonregular control.
An independent graph-cycle fixture verifies proper zero and infinity faces,
rejects a face-contained hostile input, and computes the boundary exactly.

This gives a reusable three-stage pattern:

\[
  \boxed{\text{construct locally}\ \longrightarrow\
         \text{descend coherently}\ \longrightarrow\
         \text{intersect independent receivers}.}
\]

Guarded projective GAGA transports the coherent algebraic ideal to its
analytic realization; it does not algebraize an arbitrary analytic subset or
an arbitrary Hodge class.

## The Fermat rational-sector proof generator

The character census independently finds 6,666 primitive Fermat characters,
with Hodge distribution

\[
  (6,1161,4332,1161,6).
\]

Exactly 1,860 lie in the rational primitive \((2,2)\) sector.  The Galois
action partitions them into 310 free orbits of size six.  Fifteen perfect
matchings of the six coordinates route every orbit to root-labelled matching
planes.  Each matching packet has dimension 216.  Their direct sum therefore
has dimension 3,240, and its 1,380-dimensional relation kernel is retained
rather than mistaken for an independent basis.

For a primitive frequency \(k\in(\mathbf Z/7)^3\), define the Ramanujan
coefficient function on 343 root labels by

\[
  c_k(I)=
  \begin{cases}
  6,&\langle k,I\rangle=0,\\
  -1,&\langle k,I\rangle\ne0.
  \end{cases}
\]

It has 49 coefficients equal to six, 294 equal to minus one, and total sum
zero.  Exact cyclotomic Fourier reduction in all 7,776 direction--frequency
tests shows support precisely on the six-character Galois orbit of \(k\).
The six translated kernels have rational rank six.  For the geometric Hamming
intersection matrix they are eigenvectors of eigenvalue 49, have integral
self-pairing 100,842, and normalized pairing \(6/7\).

Consequently each of the 310 orbit constituents is represented by a rank-six
rational family of algebraic plane cycles.  Taking their direct sum gives
1,860 independent rational primitive cycle classes; the ambient Lefschetz
square adds rank one.  Within the inherited classical Fermat eigenspace
indexing and matching-plane intersection formula, the executable certificates
therefore prove that algebraic cycles span the complete rational Hodge sector
of this fixed Fermat fourfold.

The compiler accepts an ambient coordinate plus a sparse rational vector in
the 1,860-dimensional primitive basis.  It validates type and rationality,
chooses but does not erase a matching route, emits one Ramanujan root-plane
macrocell per nonzero coordinate, and computes an exact common denominator.
A single request can be materialized into its 343 plane terms; a dense request
remains 1,860 virtual macrocells instead of expanding 637,980 occurrences.
Character, intersection, Jacobian/LCI, and Čech descent are four separate
receivers.  Nonrational characters, wrong addresses, and unsupported integral
primitivity requests are rejected.

This is a practical proof generator, but it has a precise scope.  It does not
prove integral saturation of the generated lattice, deformation transport,
surjectivity for arbitrary varieties, or the unrestricted classic Hodge
conjecture.

## Persistent multiscale interaction

The proof generator is stored in a five-axis scale lattice:

\[
  s=(s_{\rm cover},s_{\rm expansion},s_{\rm degree},
     s_{\rm filtration},s_{\rm approximation}).
\]

Every node additionally retains carrier, coefficient, port, cohomological
degree, branch, orientation, and authority.  Congruence e-classes exist only
within one such fibre.  Cross-fibre movement uses explicit refinement arrows
whose residual is exact, lossy, approximate, or open.  Naturality squares and
coherence cubes store when independent refinements commute; a finer scale
never silently acquires a stronger theorem quantifier.

The content-addressed engine contains 2,228 nodes and 2,274 total records,
including twenty refinements, seven higher cells, and one naturality cell.
All 1,860 Fermat basis macrocells are virtual, and a demand experiment expands
exactly one.  Homological, spectral, algebraic-degree, and support/incidence
sieves order search without supplying proof authority.  Strict and two-axis
relaxed multi-input search retain exact, near, and rejected candidates
separately.

On twelve matched guarded queries, flat typed search, an ordinary e-graph,
and the hybrid architecture return the same answers.  The flat search visits
179 terms and the e-graph stores 95 e-nodes across the suite; the hybrid
retains e-class compression together with a materialized proof route and
higher interaction data.  This is evidence that the representations compose
usefully, not a universal complexity comparison.

## The K2 boundary experiment

The attempted absolute cap does not close in its original carrier.  Seven
vertical tame functions have the desired response, but the horizontal tame
component has corner

\[
  -R\otimes([0]-[\infty]),
\]

which is nonzero in all 42 coefficient channels.  Hence the horizontal
component is not a cycle.  Solving the exact incidence equations shows that a
same-surface fixed-support canceller is unique modulo the one-dimensional
marking kernel and necessarily erases the vertical response as well.  The
same obstruction persists for separable outer-product supports.  A complete
search of \(3^6=729\) gauge-fixed prism coefficients finds no candidate that
both cancels the corner and preserves the response.

This is a scoped no-go, not global nonexistence.  Seven admissible graph
chains, with fourteen proper face intersections, have weighted Bloch boundary
exactly \(R\).  They turn the failure into a boundary--graph relift and a
bi-relative Gersten--Bloch totalizer.  No absolute higher-Chow source, Chern
comparison, or regulator value is asserted.  Mixed irreducible support, a
second cubical parameter, and a compensating face remain open constructions.

## Orthogonal consequences

Morita corner compression reduces the spectral index multiplicity from four
to two.  No positive direct sum with both axes has index one.  The virtual
Bézout class \(2[D_x]-[D_z]\) does have index one and minimal coefficient
\(\ell^1\)-norm three, but it is not a positive commonly oriented spectral
triple.  The remaining target is an irreducible coupled-axis operator or a
genuinely twisted orientation.

For the nonnormal block

\[
  B(e)=\begin{pmatrix}1&e\\0&2\end{pmatrix},\qquad
  U(e)=\frac1{\sqrt{9+e^2}}
       \begin{pmatrix}3&e\\-e&3\end{pmatrix},
\]

the phase loss satisfies

\[
  r''(e)=\frac{27-6e^2}{(9+e^2)^{5/2}},
  \qquad
  \frac1{10}<r''(e)\le\frac19<\frac3{25}
  \quad(|e|\le1/10).
\]

Thus \(r(e)\ge e^2/20\) on the declared tube by exact rational interval
arguments.  The full three-block Kähler response still lacks interval
propagation through the superconnection exponential, polar logarithm, and
mass derivative; the surrogate result cannot certify its sign.

Subdividing each marked Fox edge into \(n\) pieces, assigning increment
\(H/n\), and scaling conductance by \(n\) preserves cellular closure, folds
back to the parent cocycle, and keeps total linear energy two.  For the path
\(s\mapsto s^2H\), the energy per occurrence is

\[
  \frac43-\frac1{3n^2},
\]

so convergence to the one-dimensional continuum energy has an exact
quadratic rate.  This does not yet construct the equivariant harmonic map on
the surface or identify surface Fox--Corlette energy.

## Reflection, assurance, and the global atlas

Reflection promotes eight reusable structures: the stable chart totalizer,
Galois-trace fold, local-descent/receiver intersection, lazy cycle compiler,
proof-relevant scale fibre, boundary--graph relift, rational metric
refinement, and normalized energy subdivision.  Six near paths remain open
and six invalid promotions remain negative.  The proof compiler itself is
represented as a typed subcomplex—validation, refinement, route search,
descent, receiver intersection, denominator transport, and extraction—but an
external native checker remains mandatory.  This is operational reflectivity,
not autonomous theorem authority.

A read-free standard-library implementation independently reconstructs 93
finite checks.  Lean compiles eighty unique theorem shadows with warnings as
errors and retains twelve decidable scope separations.  All one hundred
prospective commitments receive post-seal outcomes, and all 128 hostile casts
are rejected across carrier, law, authority, and quantifier facets.

The append-only grammar contains 5,997 productions.  The global relation
atlas contains 6,691 nodes, 7,898 edges, 4,498 higher cells, 148,529 proof,
search, and negative routes, and 2,087 residual signatures.  Its Theory 148
delta alone adds all 3,240 Fermat orbit--matching proof routes.  Recursive
JSONL reconstruction and the default disposable SQLite projection have the
same semantic digest; JSONL remains the source of truth.

## Consequence and successor frontier

The main unification is now constructive.  Stable charts supply local
coordinates and comparison maps; the cycle backend supplies provenance and
descent; ETP-style typed ports expose operations of varying arity; EML-style
uniform refinement supplies virtual computational syntax; factorization and
matching planes supply alternative decompositions; Galois/Fourier trace is a
fold that preserves a full rational constituent; and the multiscale complex
retains those representations, their proof routes, and their first losses in
one searchable object.  These components are adjacent through certified
maps, not declared identical.

The highest-value successor is to construct rather than infer six missing
cells: a mixed-support two-parameter absolute higher-Chow cap; Gauss--Manin
deformation transport for the Fermat compiler; interval propagation through
the full coupled Kähler response; an irreducible positive index-one Morita
orientation; a surface finite-element Fox--Corlette comparison; and a
metric--algebraic chart adapter.  Each should become a new native client of
the persistent engine, with near paths and failed fillers retained.

The integral Fermat lattice, arbitrary-class cycle pass, absolute K2 cap,
full coupled Kähler theorem, primitive positive Morita triple, surface
Fox--Corlette comparison, general Connes reconstruction, multiscale search
universality, and discrete-Lie classification remain open.  In particular,
the classic Hodge conjecture remains open.

> **Freeze evidence, not ontology.**

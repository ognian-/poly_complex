# Theory 101 -- coefficiented residuals, native lifts, and homotopy-preserving factorization

Status: scoped unified theorem for Works 2149--2182. Date: 2026-09-09.

## 1. The comparison object has acquired coefficients

Theory 100 ended with a contractible subdivision comma nerve whose geometric
exceptional fibre nevertheless had nonzero degree-two homology.  The new
theory does not retract that obstruction.  It identifies the missing datum.
The common finite carrier is now

\[
 \mathbb C=
 (I,a,\mathcal F,\rho,C_*(I;\mathcal F),q,
  \operatorname{Cone}(q),\mathcal O),                           \tag{101.1}
\]

where `I` is an addressed incidence or comma fibre, `a` records its native
attachment, `F` is a coefficient diagram, `rho` its transport or isotropy
action, `C_*` its declared cellular totalization, `q` a comparison to a
coarser observer, and `O` the observer packet.  The mapping cone is retained
with its connecting map; it is not replaced by a numerical defect.

This adds four coordinates to the earlier lift--totalize--observe pattern:

1. **coefficient:** what object is transported on each cell;
2. **variance:** which incidence arrows induce which coefficient maps;
3. **relative degree:** where attachment and comparison classes live; and
4. **native lift:** whether an observed boundary comes from the source
   carrier and, if so, how many choices remain.

The construction is compatible with the standard cellular sheaf/cosheaf
view that a cell complex carries a diagram whose incidence maps enter a
chain or cochain complex; see Curry's treatment of cellular sheaves and
cosheaves ([arXiv:1303.3255](https://arxiv.org/abs/1303.3255)).  Here it is
used as one typed sector of the global relation complex, not as a claim that
every coefficiented object is a sheaf on one fixed space.

## 2. Cellular coefficients make attachment algebraic

Let `K` be a finite regular cell carrier.  Put a module `F(sigma)` on each
cell and a transport map on every oriented incidence.  With incidence signs
`[sigma:tau]`, the boundary is

\[
 \partial(x_\sigma)=
 \sum_{\tau\prec\sigma}[\sigma:\tau]\,
 \rho_{\sigma\tau}(x_\sigma).                                  \tag{101.2}
\]

The equation `partial^2=0` is a local flatness/naturality law: the two routes
around every codimension-two interval must agree before their opposite
incidence signs cancel.  Work 2152 verifies this directly and retains a
nonflat triangle whose curvature makes the square nonzero.  Thus coefficient
transport is structure, not a vertex label.

For a bounded finite double complex `C_(p,q)`, the signed total differential

\[
 D=d_h+(-1)^p d_v                                                \tag{101.3}
\]

squares to zero precisely when the displayed horizontal and vertical
differentials square to zero and commute before the sign is inserted.  The
hostile `2 by 2` square with composites `1` and `2` has `D^2=1`; it cannot be
accepted as a totalized chain object merely because its four vertices exist.

The orientation also supplies the finite calculus adapter

\[
 \langle\delta\phi,c\rangle=\langle\phi,\partial c\rangle.       \tag{101.4}
\]

For the exceptional edge `partial e=L-R` and cochain `(2,5)`, both sides are
`-3`.  This is a genuine Stokes relation inside object-per-dimension.  It is
not yet analytic integration or a convergence theorem for path integrals.

## 3. The exceptional fibre near-miss is repaired at observer level

The bare subdivision fibre is the `V`-shaped complex

\[
 \mathbb Q^2\longrightarrow\mathbb Q^3,
\]

whose only homology is `H_0=Q`.  Its coefficiented orbit-attachment carrier
is

\[
 C_2=\mathbb Q[z]\xrightarrow{0}
 C_1=\mathbb Q[e]\xrightarrow{(1,-1)^t}
 C_0=\mathbb Q[L,R].                                             \tag{101.5}
\]

It has `H_0=Q` and `H_2=Q`.  The explicit maps

\[
 p_0(L)=p_0(R)=1,\qquad i_0(1)=L,\qquad
 h_0(L)=0,\quad h_0(R)=-e                                       \tag{101.6}
\]

together with the identity in degree two satisfy

\[
 pi=1,\qquad 1-ip=\partial h+h\partial.                          \tag{101.7}
\]

Hence this finite coefficient complex strongly deformation retracts onto the
rational cellular homology model of `P1`.  The comparison to the bare nerve,

\[
 q_0(L)=l,quad q_0(R)=r,quad q_1(e)=cl-cr,quad q_2(z)=0,       \tag{101.8}
\]

is a chain map, is an isomorphism on `H_0`, and kills the exceptional `H_2`
class.  Its cone has one nonzero class, in degree three.  The lost geometric
class has therefore become a suspended comparison class rather than a
mysterious mismatch of Betti numbers.

The result is deliberately exact about strength:

\[
 \boxed{\text{the coefficiented comma carrier recovers the rational
 cellular observer of }P^1,\text{ not the whole scheme.}}        \tag{101.9}
\]

Line bundles, intersection products, derived structure, and the stacky
enhancement require further observers.

## 4. Coefficiented Beck--Chevalley and Fubini are finite comparison laws

For a cartesian square of finite indexing sets or finite cellular diagrams,
whose coefficient transport is natural, reindexing gives a degreewise
bijection of addressed summands.  It intertwines (101.2), hence yields a
chain isomorphism.  Finite weighted sums likewise satisfy the dependent-sum
identity

\[
 \sum_{d}\sum_{c\in I_d}w(c)
 =\sum_{(d,c)\in\int I}w(c).                                    \tag{101.10}
\]

This is the coefficiented Beck--Chevalley/Fubini sector.  A commuting but
noncartesian square and a transport square with nonzero curvature are exact
negative controls.  Infinite, conditional, and nonflat forms are not
silently inherited from the finite statement.

For a comparison `q:C->N`, the conservative finite packet is

\[
 \mathcal R(q)=
 (\text{address},\mathcal F,\rho,H(N),H(C),\operatorname{Cone}(q)).
                                                                    \tag{101.11}
\]

Over a field, the cone is acyclic exactly when `q` is a quasi-isomorphism.
That does not manufacture a chosen homotopy equivalence or geometric
realization.  The implication ladder remains one-way:

\[
 \text{realized homotopy equivalence}
 \Rightarrow\text{chain homotopy equivalence}
 \Rightarrow\text{quasi-isomorphism}
 \Rightarrow\text{equal homology}.                              \tag{101.12}
\]

## 5. Toric index becomes inertia only through an action

An action groupoid `[X/G]` records arrows `x -> g.x`; the inertia over `x`
is its stabilizer `G_x`.  This is the groupoid/stack notion of inertia, not
the order of an unrelated lattice quotient; compare the Stacks Project's
definition of inertia ([Tag 06PA](https://stacks.math.columbia.edu/tag/06PA)).

The two matrices

\[
 B_{\rm diag}=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad
 B_{\rm axis}=\begin{pmatrix}1&0\\0&2\end{pmatrix}              \tag{101.13}
\]

both have Smith factors `(1,2)`, but their kernel actions are

\[
 (x,y)\mapsto(-x,-y),\qquad (x,y)\mapsto(x,-y).                  \tag{101.14}
\]

The first has nontrivial inertia only at the origin and coarse ring
`k[a,b,c]/(ac-b^2)`; the second has inertia along `y=0` and polynomial coarse
ring `k[x,y^2]`.  Equal index and equal generic stabilizer therefore do not
determine either the inertia stratification or the coarse singularity.

The full Cox packet

\[
 (S,\operatorname{Cl}\text{-grading},B,Z,G\curvearrowright Z,[Z/G])
                                                                    \tag{101.15}
\]

separates ordinary `P1` from the weighted stack `P(1,2)` even though both
use the ungraded ring `k[x,y]`.  In the rooted blow-up laboratory the maps

\[
 \sqrt[2]{(\widetilde{A^2},E)}\longrightarrow
 \widetilde{A^2}\longrightarrow A^2                              \tag{101.16}
\]

lose different things: the first loses the `mu_2` representation along `E`,
while the second contracts `E` and loses its degree-two class.  The rational
representation map

\[
 R_{\mathbb Q}(\mu_2)=\mathbb Q[1]\oplus\mathbb Q[\epsilon]
 \xrightarrow{\dim}\mathbb Q                                   \tag{101.17}
\]

has kernel generated by `[epsilon]-[1]`; tensoring it with the exceptional
`H_2` class gives a rank-one stack-only coefficient.  This is a finite
observer, not the full K-theory of the root stack.  The construction is
consistent with the stacky-fan/toric Deligne--Mumford framework of
Borisov--Chen--Smith ([arXiv:math/0309229](https://arxiv.org/abs/math/0309229)).

## 6. Native lifting is a kernel--cokernel calculus

For a linearized native realization map `A:U->V` and addressed target `b`,
put

\[
 L(A)=[U\xrightarrow A V]                                      \tag{101.18}
\]

in chain degrees one and zero.  Then

\[
 A^{-1}(b)\ne\varnothing
 \Longleftrightarrow[b]=0\text{ in }\operatorname{coker}A,       \tag{101.19}
\]

and every nonempty fibre is an affine torsor for `ker A`.  With group actions
present, these are representation-valued coordinates.  Over `Z`, Smith
torsion matters: `(2)u=1` has a rational lift and no integral lift.

This single theorem distinguishes the formerly separate Work2 and BGP
failures:

| carrier | map | obstruction | choices |
|---|---|---|---|
| Work2 source | `0 -> Q^14` | `Q^14` | `0` |
| Work2 free repair | `I_14` | `0` | `0` |
| BGP outside incidence | `(1,1):Q^2->Q` | `0` | `Q(1,-1)` |

The fourteen Work2 source cells are therefore obstruction-rich and
choice-free; the finite BGP support example is obstruction-free and
choice-rich.  The Work2 repair census also proves a sharp statement in the
addressed linear class: killing all fourteen independent obstructions needs
rank at least fourteen.  Its full identity boundary realizes that minimum,
while all fifteen partial-rank profiles remain stored.

The theorem does not say that the identity repair is a source-native
polygraphic filler or that an outside BGP arrow admits ambient reflection.
Those are nonlinear and representation-theoretic lift problems beyond the
linear observer.

## 7. Taylor--ETP can be minimized without losing proof geometry

For the five-generator Stanley--Reisner ideal of the pentagon, the Taylor
carrier has 31 nonempty subset cells.  A homogeneous acyclic matching of ten
pairs leaves critical ranks

\[
 (5,5,1).                                                        \tag{101.20}
\]

Hochster's formula independently yields Betti numbers `(1,5,5,1)` for
`S/I`, so the ideal resolution is minimal with ranks `(5,5,1)`.  The exact
contraction records maps `(i,p,h)` satisfying

\[
 pi=1,qquad 1-ip=dh+hd.                                        \tag{101.21}
\]

All ten unit cancellations and fifteen gradient routes survive as higher
proof cells.  A second homogeneous matching gives the same critical basis
and reduced differential but a different contraction homotopy.  Hence the
small semantic carrier is stable while proof provenance remains plural.

This is the concrete link between cellular resolutions in the sense of
Bayer--Sturmfels ([arXiv:alg-geom/9711023](https://arxiv.org/abs/alg-geom/9711023))
and algebraic discrete Morse reduction as developed by Batzies--Welker
([DOI:10.1515/crll.2002.012](https://doi.org/10.1515/crll.2002.012)).

If `Phi:T->A` is a chain-semantic ETP observer, its transfer to the Morse
carrier is `Phi_M=Phi i`, and

\[
 \Phi\simeq\Phi_Mp\quad\text{through }\Phi h.                    \tag{101.22}
\]

Thus every homotopy-invariant ETP semantic is resolution-independent under
the displayed contraction.  Raw cell count, a preferred proof path,
geometric realization, and hardware cost remain legitimate noninvariant
coordinates.  The support graph of the minimal differential recovers the
pentagon and has exactly ten permutation automorphisms, so the reduced
algebraic spine retains associahedral cyclic incidence up to dihedral
relabeling.

## 8. Rectangular exponent matrices unify factorization and response

Let `A` be an `m by n` integer exponent matrix of rank `r`.  The same matrix
has four compatible but typed readings:

\[
 \begin{array}{ccl}
 Au=b, u\ge0&:&\text{monomial factorization fibre},\\
 \ker A,\operatorname{coker}A&:&\text{native lift choices and obstruction},\\
 d\log f_A=A\,d\log&:&\text{complex or p-adic torus response},\\
 [\mathbb Z^m\xrightarrow{A^t}\mathbb Z^n]&:&
      \text{relative logarithmic cotangent carrier}.
 \end{array}                                                     \tag{101.23}
\]

For

\[
 A=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix},\qquad
 B=\begin{pmatrix}2&0&2\\0&3&3\end{pmatrix},                   \tag{101.24}
\]

both kernels are generated by `(-1,-1,1)`, while the Smith factors are
`(1,1)` and `(1,6)`.  Targets `(2,2)` and `(4,6)` each have exactly the three
displayed nonnegative factorizations

\[
 (2,2,0),\ (1,1,1),\ (0,0,2),                                  \tag{101.25}
\]

but the target `(1,0)` is inaccessible for `B`.  The cokernel decides
integral reachability, the kernel controls factorization moves, and the
nonnegative cone adds a separate feasibility condition.

The log cotangent complex

\[
 L_A^{\log}=[\mathcal O^m\xrightarrow{A^t}\mathcal O^n]          \tag{101.26}
\]

places lift choices in `H^{-1}` and obstructions/free cotangent response in
`H^0`.  Composition is governed by a mapping-cone transitivity triangle, not
by matching dimensions.  This is the finite matrix shadow of cotangent
complex transitivity; compare the Stacks Project's cotangent-complex chapter
([Tag 08QR](https://stacks.math.columbia.edu/tag/08QR)).

For a square monomial map,

\[
 J_f=\operatorname{diag}(f_i)A\operatorname{diag}(x_j^{-1}),
 \qquad
 \det J_f=\det(A)\prod_jx_j^{\sum_i a_{ij}-1}.                  \tag{101.27}
\]

The rectangular map `(x,y,z)->(x^2z^2,y^3z^3)` has maximal Jacobian minors

\[
 6xy^2z^5,\quad6xy^3z^4,\quad-6x^2y^2z^4.                      \tag{101.28}
\]

Their Fitting/rank strata distinguish the dense torus, the coordinate
boundaries, multiplicities, and the characteristic-two/three collapse; the
role of Fitting ideals as presentation-independent module invariants is
standard ([Stacks Project, Tag 0CZ3](https://stacks.math.columbia.edu/tag/0CZ3)).
Complex components and safe p-adic response recover the corresponding Smith
prime shadows only because they share this exact integral matrix.

## 9. Residual transfer is octahedral

For bounded chain maps

\[
 C\xrightarrow{f}D\xrightarrow{g}E,
\]

there are explicit comparison maps

\[
 \operatorname{Cone}(f)\xrightarrow\alpha\operatorname{Cone}(gf)
 \xrightarrow\beta\operatorname{Cone}(g)                       \tag{101.29}
\]

with `alpha(d,c)=(gd,c)`, `beta(e,c)=(e,fc)`.  Their composite is
null-homotopic through `H(d,c)=(0,d)`, giving the distinguished triangle

\[
 \operatorname{Cone}(f)\to\operatorname{Cone}(gf)
 \to\operatorname{Cone}(g)\to\operatorname{Cone}(f)[1].         \tag{101.30}
\]

For finite-dimensional vector spaces this yields

\[
 0\to\ker f\to\ker(gf)\to\ker g\to
 \operatorname{coker}f\to\operatorname{coker}(gf)\to
 \operatorname{coker}g\to0.                                   \tag{101.31}
\]

Consequently nested folds and composed native-lift comparisons transfer both
choice and obstruction coordinates with a connecting map.  Their residual
is generally not a direct sum.  Flat coefficient change preserves this
finite exact packet.  The control

\[
 [\mathbb Z\xrightarrow2\mathbb Z]\to\mathbb Z/2               \tag{101.32}
\]

shows why naive tensoring with `Z/2` creates a new degree-one class: nonflat
change requires derived tensor or an explicit Tor correction.

## 10. Eight cross-lineage relations are now theorem interfaces

The prospective search made candidates visible; Work 2179 reconstructed the
following without reading its ranks or routes.

1. **Comparison-cone suspension.**  A class killed by a comparison appears
   one degree higher in its cone under the adjacent vanishing hypotheses.
2. **Flat exceptional--inertia tensor.**  `Cone(id_C tensor phi)` is
   `C tensor Cone(phi)` for the displayed finite flat carrier; the `P1`
   exceptional and `mu_2` coefficient classes occupy degrees one and three.
3. **Cellular coefficient base change.**  Finite cartesian natural incidence
   gives a chain isomorphism and finite Fubini law.
4. **Monomial factorization--lift--response.**  Nonnegative integral lift
   fibres join factorization moves, Smith obstruction, and response through
   one exponent matrix.
5. **Log-cotangent lift and Fitting localization.**  The transpose lift
   complex has locally constant free dimensions on constant-rank Fitting
   strata.
6. **Morse comparison and base change.**  Displayed unit-pivot contractions
   survive every scalar extension; resolution exactness is a separate issue.
7. **Pentagon recovery.**  The minimal differential intrinsically retains
   the `C5` incidence up to its order-ten dihedral symmetry.
8. **Cellular Stokes coefficients.**  Orientation, boundary, differential,
   and integration pairing become one finite adapter.

These relations are mutually reinforcing.  Cone suspension supplies the
relative degree used by object-per-dimension; native lift calculus interprets
both factorization and cotangent cohomology; Morse transfer makes the ETP
carrier smaller without erasing paths; and cellular Stokes makes the same
coefficient geometry available to differential/integral decorations.

## 11. The scoped coefficiented residual--native lift theorem

> **Coefficiented residual--native lift theorem (finite, displayed, and
> guarded form).**  For the finite comma/cellular diagrams, bounded chain
> complexes, explicit quotient actions, Cox/root-stack charts, finite linear
> native-lift problems, finite Taylor--Morse carriers, rectangular integral
> monomial maps, and constant-rank strata constructed in Works 2151--2175:
>
> 1. flat incidence transport gives a cellular coefficient complex, and
>    finite cartesian natural base change gives a chain isomorphism;
> 2. the exceptional subdivision coefficient complex retracts onto the
>    rational cellular `P1` observer, while its comparison cone records the
>    degree-two class lost by the bare comma nerve in degree three;
> 3. lattice index determines inertia only after a displayed quotient action;
>    Cox grading, irrelevant open, action, and stratum are conservative
>    coordinates;
> 4. a finite linear native lift exists exactly when its addressed target
>    class vanishes in the cokernel, and every nonempty lift fibre is a torsor
>    for the kernel;
> 5. homogeneous unit-pivot Morse contraction transfers every
>    chain-homotopy-invariant ETP semantic while retaining all contraction and
>    gradient paths as higher proof cells;
> 6. one rectangular exponent matrix jointly controls integral
>    factorization fibres, kernel moves, Smith obstruction, logarithmic
>    cotangent response, complex components, safe p-adic prime shadows, and
>    ordinary Jacobian/Fitting strata, with each interpretation typed;
> 7. comparison-cone residuals compose by the triangle (101.30) and exact
>    sequence (101.31), and commute with flat or derived coefficient change;
>    and
> 8. relative cone shift and the Stokes pairing provide coherent
>    object-per-dimension adapters without assigning an absolute meaning to a
>    dimension.

The theorem is not a declaration that stacks, chain complexes, Work2 cells,
monomial factorizations, and analytic tori are identical objects.  It says
that their displayed comparisons share a precise coefficiented residual and
native-lift calculus, and it records the extra type needed to interpret each
one.

## 12. Consequences for the project lineages

- **Poly complex.**  Cells can now carry modules, action representations,
  transport, chain degree, and comparison cones.  Incidence is strong enough
  to compute Stokes, exceptional attachment, ramification strata, and proof
  contractions—not merely polynomial state sums.
- **Fold.**  A fold retains a coefficiented cone.  Nested folds have an
  octahedral transfer law, and exceptional geometry and inertia are now two
  successive, noninterchangeable fold residuals.
- **ETP.**  The arbitrary finite Stanley--Reisner Taylor carrier now has an
  explicit minimal model, resolution-independent semantics, and a proof
  fibre containing all known gradient paths.
- **Factorization.**  Factorizations are nonnegative integral points in a
  native lift fibre.  Kernel lattices generate moves, cokernels obstruct
  targets, and response/cotangent/Fitting data give geometric observers of
  the same exponent matrix.
- **EML.**  This campaign does not add a new analytic EML identity.  It adds
  the coefficient, local-system, chain-transfer, and Stokes adapters needed
  to transport EML jet or branch macrocomplexes without pretending that a
  scalar value retains their monodromy or proof history.
- **Object-per-dimension.**  Cone suspension and cellular boundary give a
  rigorous relative-dimension semantics.  The same class can be an object,
  attachment, or residual at different interfaces, with the shift witnessed
  rather than declared.
- **Work2.**  The old fourteen absences are now the basis of an obstruction
  space, with a complete linear repair lattice and a proof that rank fourteen
  is minimal in that class.  The nonlinear native question remains sharply
  posed.
- **BGP/Coxeter.**  Recollement isolates outside incidence and shows when it
  contributes choices versus obstructions.  It does not legalize reflection
  at a vertex that is not an ambient sink or source.
- **Toric/stacky geometry.**  Quotient groupoids and Cox/root charts turn the
  previous index warning into actual stabilizer and representation carriers.
- **Smooth, metric, and calculus sectors.**  Cotangent/Fitting strata and
  cellular Stokes now have native interfaces.  Metric residuals remain
  outside the mapping-cone theorem unless a comparison map representing them
  is constructed.
- **Reflection.**  Search can now traverse coefficients, cone shifts,
  kernels, cokernels, actions, matchings, contractions, cotangent directions,
  Fitting strata, prime shadows, and orientations in one relation complex.

The strongest global gain is a three-way dictionary:

\[
 \boxed{
 \begin{array}{ccl}
 \text{failure to hit a target}&\leftrightarrow&\operatorname{coker},\\
 \text{nonuniqueness after hitting it}&\leftrightarrow&\ker,\\
 \text{information lost by comparison}&\leftrightarrow&\operatorname{Cone}
 \text{ with connecting map}.
 \end{array}}                                                    \tag{101.33}
\]

It is elementary enough to compute, but rich enough to distinguish the
native meanings that previously appeared unrelated.

## 13. Reflective discovery has become more geometric

Twenty-four questions were frozen before search.  The answer-blind pass read
only the public capability packet and the 1,040-rule parent grammar.  It
retained 2,867 routes generated by ten pair operators and three triad
operators.  Independent reconstruction then excluded the search receipt and
its scores, disposed every question, promoted the eight relations in Section
10, and retained the nonlinear Work2, source-action, and ambient BGP seams.

Thirty-nine Lean 4.33 theorems formalize the stable finite spine with warnings
as errors and no axioms or proof escapes.  They cover lift fibres, exceptional
contraction, coefficient curvature and Stokes, finite actions, rectangular
factorizations, Jacobian/Fitting arithmetic, finite Fubini, homotopy transfer,
and the order-ten automorphism count.

The append-only grammar now has 1,080 productions.  The global relation
complex has 1,539 nodes, 2,652 edges, 2,718 higher cells, 1,477 residual
signatures, and 27,173 proof routes.  It retains all 2,867 blind routes, all
24 dispositions, all 39 formal routes, both Morse matchings, every gradient
and cancellation path, all fourteen Work2 obstruction generators, and every
partial repair profile.

Search therefore acts on more than theorem names: it can cross typed
incidences and higher proof cells.  It still only makes candidates visible.
The mathematical source of truth remains score-free reconstruction in the
native carrier, followed where useful by formalization.

## 14. Exact boundary

Theory 101 does not provide:

1. a geometric realization theorem for every coefficiented comma fibre;
2. an equivalence of the exceptional coefficient complex with the whole
   exceptional scheme or stack;
3. arbitrary constructible or derived sheaf six-functor formalism;
4. nonflat base change without derived tensor or a Tor hypothesis;
5. infinite or conditionally convergent coefficiented Fubini;
6. literal inertia from lattice index without a quotient action;
7. a global equivalence between lattice quotients and stack inertia;
8. the full cohomology or K-theory of the root stack;
9. nonlinear source-native fillers for the fourteen Work2 cells;
10. a Work2 source symmetry behind the path-shape shadow;
11. ambient BGP reflection when the chosen vertex is not a sink or source;
12. a canonical Morse matching or canonical contraction homotopy;
13. exactness of every resolution after arbitrary scalar extension;
14. homotopy invariance of every possible ETP decoration;
15. a global ordinary cotangent complex for every toric compactification;
16. analytic continuation across logarithmic branch or singular loci;
17. a common complex/p-adic/stack observer inferred only from equal orders;
18. a mapping-cone presentation of every metric or nonabelian residual;
19. completeness of the 1,080-production grammar; or
20. authority for any of the 2,867 heuristic search routes by itself.

Each is an open typed interface, a proved negative control, or an explicitly
out-of-scope enlargement.  None is frozen as impossible.

## 15. Recommended successor frontier

The highest-value successor is a **Nonlinear Coefficiented Descent and
Deformation Frontier**.  Its governing question should be:

> When does a coefficiented chain-level comparison lift to a geometric or
> source-native realization, and can its linear kernel--cokernel complex be
> recovered as the tangent shadow of a nonlinear deformation problem?

A coherent campaign would:

1. upgrade the exceptional carrier from homology modules to finite
   constructible sheaf/cosheaf and derived-section comparisons;
2. build simplicial or dg deformation carriers whose first obstruction
   complex is `L(A)`, then test the fourteen Work2 attachments and the guarded
   ambient BGP mutation;
3. join quotient-stack inertia to logarithmic cotangent and deformation
   theory on explicit toric root charts;
4. test multiplicative and higher-operation transfer across the two `C5`
   contractions, not only chain-semantic transfer;
5. formulate derived/nonflat Beck--Chevalley with explicit Tor residuals and
   compare it with rectangular prime/Fitting strata;
6. give EML branch and jet networks coefficiented descent cells, including a
   finite differential/integral laboratory; and
7. freeze the resulting nonlinear queries before using the enlarged grammar
   to seek realization criteria and higher obstruction operations.

This frontier attacks the precise gap between the current computable linear
theory and actual native geometry.  It also tests whether the global complex
can discover not merely analogies among obstruction groups, but common
nonlinear deformation mechanisms.

> **Freeze evidence, not ontology.**  Theory 101 identifies a common exact
> calculus for coefficients, lifts, and residuals.  Its next task is to ask
> which of those linear shadows are tangent complexes of genuine native
> realization spaces—without declaring that they must be.

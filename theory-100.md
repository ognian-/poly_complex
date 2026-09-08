# Theory 100 -- observer fibres, Relative Kan transport, and toric computational geometry

Status: scoped unified theorem for Works 2117--2148. Date: 2026-09-09.

## 1. The new common carrier

Theory 99 identified a typed correspondence and the kernel of its chosen
totalizer.  The present campaign adds the missing geometry.  Its basic packet
is

\[
 \mathbb T=
 (C\xrightarrow K D,\ F,\ d,\ I_d,\operatorname{Tot}_{I_d},
   \kappa_d,\operatorname{Fib}(\kappa_d),\mathcal R_d),            \tag{100.1}
\]

where:

- `C -> D` is a typed change of indexing geometry;
- `F` is the native diagram, including its arrows rather than only values;
- `I_d` is the left or right comma category appropriate to the variance;
- `Tot` is the declared colimit, limit, gluing, contraction, or fold;
- `kappa_d` is the unit, counit, base-change, or observer comparison;
- `Fib(kappa_d)` retains objects and automorphisms over the comparison; and
- `R_d` is a typed residual packet for information not seen by `Tot`.

The relative ranks are now:

| rank | object |
|---:|---|
| 0 | typed boundary/source/target object |
| 1 | addressed witness, fibre object, or attachment arrow |
| 2 | comparison map between totalizations |
| 3 | Beck--Chevalley, Fubini, descent, or naturality coherence |
| 4 | residual cell or coherence between coherences |

These are dimensions relative to an interface.  The operation remains a
decoration.  A cone may be rank zero in one comparison and a rank-one witness
in another; a divisor can be an output object, an attachment, or the residual
of a fold without contradiction.

The campaign's central methodological correction is equally important:

\[
 \boxed{\text{the same incidence skeleton can support inequivalent native
 carriers.}}                                                       \tag{100.2}
\]

Lattice, monoid, localization, isotropy, grading, branch, and coefficient
data therefore belong to the type of the cell.  They are not labels that may
be dropped once two diagrams look alike.

## 2. Observer fibres and the exact kernel of composition

For a functor or map `q:X->Y`, a framed fibre retains the objects over a
chosen observation and the arrows mapped to the identity.  At a framed object
`x`, its automorphism group is

\[
 \operatorname{Aut}_{\operatorname{Fib}(q)}(x)
 =\ker\bigl(\operatorname{Aut}_X(x)\to
             \operatorname{Aut}_Y(qx)\bigr).                       \tag{100.3}
\]

The exact `S_3` colour-class witness has one coarse isomorphism class but
isotropy `S_2`.  Thus a singleton coarse fibre is not a zero residual test for
groupoids.

For group homomorphisms

\[
 G\xrightarrow f H\xrightarrow g K,
\]

composition gives the always-exact sequence

\[
 1\longrightarrow\ker f\longrightarrow\ker(gf)
 \xrightarrow f \operatorname{im}f\cap\ker g
 \longrightarrow1.                                                \tag{100.4}
\]

The right term is the part of the outer isotropy that actually lifts through
the intermediate carrier.  It equals all of `ker g` exactly when

\[
 \ker g\subseteq\operatorname{im}f.                               \tag{100.5}
\]

This replaces the false slogan that observer kernels simply compose.  The
missing outer symmetries are a liftability residual, not an error term to be
ignored.

For a finite set map `q:W->V`, the invisible permutations are

\[
 \operatorname{Iso}_q(W)
 \cong\prod_{v\in V}\operatorname{Sym}(q^{-1}v),                   \tag{100.6}
\]

and `q` is bijective exactly when every target fibre contains one object.
The finite-set zero packet therefore needs both object excess and isotropy;
its groupoid analogue needs essential surjectivity and full faithfulness.

## 3. Relative Kan extension is the comparison calculus

For `K:C->D`, the pointwise formulas are

\[
 (\operatorname{Lan}_K F)(d)
   =\operatorname*{colim}_{(K\downarrow d)}F,\qquad
 (\operatorname{Ran}_K F)(d)
   =\operatorname*{lim}_{(d\downarrow K)}F.                       \tag{100.7}
\]

The comma objects are retained before totalization.  An empty left comma
category produces an initial object; an empty right comma category produces
a terminal object.  Disconnected left fibres produce tagged coproducts,
whereas disconnected right fibres produce compatibility products.  These
controls prevent a silent variance reversal.  This is the standard pointwise
Kan interface, used here as a typed computational carrier; see
[Riehl, *Category Theory in Context*](https://emilyriehl.github.io/files/context.pdf).

Three comparison mechanisms are distinct:

1. **Beck--Chevalley.**  A pullback square induces a literal bijection of
   addressed witnesses.  A merely commuting square can fail surjectivity.
2. **Cofinality/finality.**  The relevant comma categories must meet the
   appropriate connectedness or contractibility criterion.  Matching one
   aggregate is insufficient.
3. **Fubini.**  Iterated finite fibres reconstruct the composite fibre by
   dependent sum, not by forgetting the middle address.

Comma-nerve homology is useful as a rejection sieve, but not as proof of
geometric fibre equivalence.  The campaign obtains a particularly sharp
counterexample: the `V`-shaped comma fibre of a star subdivision is
contractible, while the corresponding exceptional divisor `P1` has nonzero
degree-two cohomology.  The coefficient system and geometric realization are
part of the observer.

If `P:E->D` is a split fibration, its fibres plus transport reconstruct `E`
by the Grothendieck construction.  Fibres without transport reconstruct only
a disconnected inventory.  This yields the reusable principle:

\[
 \boxed{\text{lift to addressed fibres}\ \to\
        \text{totalize with declared variance}\ \to\
        \text{observe while retaining the kernel}.}               \tag{100.8}
\]

## 4. Native toric geometry supplies the first rich realization

Let `N` be a lattice, `M=N^vee`, and `sigma` a strongly convex rational cone.
The affine toric chart is built by the contravariant chain

\[
 \sigma\subset N_{\mathbb R}
 \longmapsto
 S_\sigma=\sigma^\vee\cap M
 \longmapsto
 k[S_\sigma]
 \longmapsto
 U_\sigma=\operatorname{Spec}k[S_\sigma].                         \tag{100.9}
\]

Faces induce monomial localizations, ring maps reverse, and `Spec` reverses
again.  A fan is totalized by gluing its affine charts along these open
localizations with their cocycle maps.  Bare rings or a face poset do not
perform this gluing; compare the general gluing interface in the
[Stacks Project](https://stacks.math.columbia.edu/tag/01JA).

The exact laboratories recover `A1`, `P1`, `A2`, and `P2`, a determinant-two
normal affine surface

\[
 k[A,B,C]/(AC-B^2),                                                \tag{100.10}
\]

and a genuinely nonsaturated nonnormal semigroup control.  The normal and
nonnormal controls prevent real-cone equality from being mistaken for
monoid equality.  The lattice-sensitive construction follows the standard
cone/monoid/chart and orbit-cone organization in
[Cox--Little--Schenck, *Toric Varieties*](https://web.ma.utexas.edu/users/ikmartin/pages/blog/toric-page/documents/Toric-Varieties_Cox-Little-Schenck.pdf).

### Toric lift-fibre theorem

Fix source and target fans and assign a target cone `a(sigma)` to every source
cone.  An integral linear map `A:N_1->N_2` realizes this assignment exactly
when

\[
 \langle m,A v\rangle\geq0                                       \tag{100.11}
\]

for every source ray generator `v` of `sigma` and every chosen generator `m`
of `a(sigma)^vee`.  Consequently the lift fibre for a fixed assignment is
the lattice-point set of a rational polyhedral cone, with linear equations
when ray images are prescribed.  If cone choices vary it is a finite union.
Unimodularity or fixed determinant is a separate arithmetic filter.

This theorem turns a formerly vague realization question into an explicit
integer feasibility problem.  It also explains both hostile controls: the
`A1` degree maps form an infinite lift ray, while a monotone `P2` face map
whose ray images violate their lattice relation has an empty native fibre.

## 5. Orbit--cone duality strengthens object-per-dimension

For an `n`-dimensional toric variety and cone `sigma`,

\[
 \dim O(\sigma)=n-\dim\sigma,\qquad
 \dim T_\sigma=\dim\sigma.                                       \tag{100.12}
\]

Face inclusion reverses orbit-closure inclusion.  A cover relation has
relative attachment rank one even though its source and target can occupy
different absolute dimensions.  Thus object-per-dimension gains two
complementary coordinates—moving orbit and stabilizer—and an incidence rank
for the attachment itself.

The raw ray span is not always the stabilizer lattice.  Saturation and the
finite quotient

\[
 G_\sigma=N_\sigma/L_\sigma                                     \tag{100.13}
\]

detect singular lattice index.  The smooth quadrant and determinant-two
cone have the same abstract face poset but groups `0` and `Z/2`.  This group
is a uniformizing or quotient residual; it becomes literal inertia only
after an explicit stacky presentation.  The distinction survives in the
global grammar.

For a fan with rays `rho`, the divisor/Cox packet retains

\[
 M\longrightarrow\mathbb Z^{\Sigma(1)}
 \longrightarrow\operatorname{Cl}(X_\Sigma),                    \tag{100.14}
\]

the graded polynomial ring, irrelevant ideal, and quotient action.  `A2`
and the Cox ring of `P1` can have the same ungraded polynomial ring while
defining different geometry.  The packet is therefore the conservative
unit, consistent with Cox's homogeneous-coordinate construction
([original paper and erratum](https://arxiv.org/abs/alg-geom/9210008)).

## 6. Subdivision is a fold with exceptional and metric memory

Insert the primitive sum ray `v=e_1+e_2` in the smooth `A2` cone.  The two
new cones are unimodular, and folding the refined fan back to the old fan is
the identity on the dense torus but not equality of varieties.  In the
guarded regular setting it realizes the blowup of the fixed point.  Its
residual includes:

- the exceptional divisor `E congruent P1`;
- the class-group rank jump;
- the discrepancy coefficient; and
- the subdivision fibre over the old maximal cone.

### Exceptional-comma theorem

The strict fibre of the refined-to-coarse cone map over the old maximal cone
is

\[
 \rho_v\preceq\langle e_1,v\rangle,
 \qquad
 \rho_v\preceq\langle v,e_2\rangle.                              \tag{100.15}
\]

Quotienting the star by `rho_v` gives the zero cone and two rays of the fan of
`P1`.  Hence this comma fibre is exactly the exceptional divisor's orbit
poset in the guarded invariant-stratum construction.  This is not promoted
to an arbitrary-subdivision blowup theorem.

### Metric residual theorem

For a finite weighted feature `g` and fold variable `Q`,

\[
 \boxed{
 \operatorname{Cov}(g)=
 \operatorname{Cov}(\mathbb E[g\mid Q])+
 \mathbb E[\operatorname{Cov}(g\mid Q)].}                         \tag{100.16}
\]

The first summand is the metric visible after folding.  The second is a
canonical positive-semidefinite residual measuring geometry inside the
fibres.  It vanishes exactly when the feature is fibrewise constant.  Since a
GKZ Hessian is a feature covariance, this gives a general correction law for
metric folds that fail to be exact isometries.

The smooth projective toric pentagon supplies an exact rational witness with
five fixed points, Chow ranks `(1,3,1)`, associahedral face type, and nonzero
visible and residual covariance.  Its fan remains unchanged when the weights
change although its metric changes.  Combinatorics and metric are therefore
connected without being identified.

## 7. Factorization and ETP acquire toric and homological carriers

For an integer configuration matrix `A`, the monomial map has prime toric
kernel `I_A`.  Monomials of a fixed `A`-degree form an addressed factorization
fibre; Markov moves connect the full algebraic fibre, while Graver moves
retain primitive conformal directions.  Work 40's earlier terminology is now
grounded in this native carrier.

The important residual is geometric realization.  In the exact
four-by-twenty laboratory, the full degree fibre has 576 monomials, 16
minimal star Markov moves, and 42 pair Graver moves.  Yet the induced graph on
the requested realization subset is disconnected because paths can leave
that subset.  Algebraic fibre connectivity does not imply native geometric
connectivity.

For a smooth complete fan, its Stanley--Reisner ideal and lattice-linear
relations combine into the Chow presentation.  The `P1`, `P2`, and
`P1 x P1` cases connect toric incidence, Hochster homology, factorization,
and the original ETP line.

### General finite SR--Taylor--ETP theorem

Let `m_1,...,m_r` be ordered monomial generators of an arbitrary finite
Stanley--Reisner ideal.  For every nonempty subset `I`, introduce a cell
`e_I` labelled by `lcm(m_i:i in I)` and differential

\[
 d e_I=\sum_{j\in I}(-1)^{\operatorname{pos}(j,I)}
 \frac{\operatorname{lcm}(I)}{\operatorname{lcm}(I\setminus j)}
 e_{I\setminus j}.                                                \tag{100.17}
\]

The two orders of removing a pair have equal monomial coefficient and
opposite sign, so `d^2=0`.  This gives a finite ETP carrier for arbitrary
overlapping SR relations, not only the previously tractable disjoint blocks.
The five-generator associahedral cycle has all 31 nonempty cells checked.

The Taylor carrier is generally nonminimal.  This is a strength for the
global relation complex: it preserves every proof path.  Hochster homology,
algebraic cancellation, and discrete Morse reduction may later compress a
presentation without deleting the larger proof fibre.

## 8. One exponent matrix joins complex, p-adic, and boundary responses

For a full-rank square integer matrix `A`, let `f_A` be the corresponding
monomial torus map.  In logarithmic coordinates,

\[
 d\log(f_A)=A\,d\log.                                             \tag{100.18}
\]

Smith normal form yields

\[
 |\ker(f_A:(\mathbb C^*)^n\to(\mathbb C^*)^n)|
 =|\operatorname{coker}(A:\mathbb Z^n\to\mathbb Z^n)|
 =|\det A|.                                                       \tag{100.19}
\]

On a safe p-adic principal logarithm chart, the response is again `A`; it is
an analytic automorphism precisely when `det A` is a p-adic unit, and the
response cokernel has index `p^{v_p(det A)}`.  For the scalar extension
`x -> x^d` on `A1` in characteristic zero, the boundary ramification divisor
is `(d-1){0}`.

Thus one exponent carrier controls:

1. lattice cokernel;
2. complex deck/isogeny kernel;
3. p-adic logarithmic response;
4. prime-sensitive response index; and
5. scalar toric boundary ramification.

These are not one invariant.  They are typed observers of the same matrix.
The witness

\[
 A=\begin{pmatrix}2&1\\0&3\end{pmatrix},\qquad\det A=6,           \tag{100.20}
\]

has response indices `3`, `1`, and `2` on the frozen safe `3`-, `5`-, and
`2`-adic charts, exactly matching the corresponding valuations.

## 9. EML, R03, and R11 close on logarithmic carriers

The exponential map

\[
 \exp:\mathbb C^r\longrightarrow(\mathbb C^*)^r                 \tag{100.21}
\]

has deck lattice `(2 pi i Z)^r`.  A codiagonal on branch addresses has kernel
`(q,-q)` in two factors and rank `2(r-1)` over the real deck lattice in `r`
factors.  The groupoid of factorizations retains this kernel even when every
object has the same scalar total.

For `R03`, the orbit norm and cyclic permutation action preserve the
codiagonal.  The factorization groupoid and its local system therefore give
a genuine guarded fold and descent carrier.  Scalar descent holds exactly
when the chosen response is invariant under the deck kernel.  `dlog` rates
descend; a difference jet supplies the hostile noninvariant control.  Zeros
and global branch loci remain outside the theorem.

For odd `p`, units split into valuation, Teichmüller residue, and principal
logarithmic coordinates.  At `p=2`, sign and the smaller safe chart
`1+4Z_2` are retained.  The exact mod-81 and mod-64 laboratories verify
log/exp inversion and multiplication-to-addition.  Consequently every tested
monomial fold, including negative exponents on units, becomes an integral
linear map.  Additive folds fail the domain guard and are not promoted.

For the EML primitive

\[
 E(x,y)=e^x-\log y,
\]

the intrinsic first differential is

\[
 dE=e^x\,dx-d\log y.                                             \tag{100.22}
\]

Using logarithmic velocity removes the earlier chosen Hermitian frame.  Bell
polynomial recursion gives all finite jets.  The first three were checked
explicitly; every positive-order logarithmic jet is invariant under constant
deck shifts because only the value changes.  This turns EML's large uniform
trees into metric-free local jet networks on a toric chart while retaining
the chosen character and singular-boundary guard.

## 10. Relative Kan clarifies Work2 and BGP without pretending to solve them

The Work2 free `UX` completion is a left adjoint to restriction of the native
registry.  It adds fourteen addressed fillers and kills exactly the selected
relative boundary obstruction.  Given their images, an extension from the
free completion is unique.  But the unit of this adjunction does not certify
source provenance:

\[
 \boxed{\text{free filler is native}\iff
        \text{its attaching map lifts through the source registry}.} \tag{100.23}
\]

All fourteen source lift fibres are still empty in the frozen registry.
Vanishing abelianized holonomy therefore remains necessary information, not
a manufactured native cell.

For the inclusion of support `1->2` into `1->2->3`, pointwise Relative Kan
extension computes the outside term.  With the arrow oriented out of the
support,

\[
 (\operatorname{Lan}F)_3=F_2,\qquad
 (\operatorname{Ran}F)_3=0.                                     \tag{100.24}
\]

The ambient counit is the actual outside arrow `h:F_2->F_3`, with residual
`(ker h,coker h)`.  Reversing the outside arrow exchanges which variance is
extension by zero.  The supported shifted braid remains valid, but vertex
two is neither an ambient sink nor source when `h` is nonzero.  Unconditional
ambient BGP reflection is therefore rejected rather than repaired by a
formal zero.

## 11. The scoped Observer--Kan--Toric theorem

The campaign supports the following joint statement.

> **Observer--Kan--Toric theorem (finite, split, and guarded-native form).**
> For the finite observer groupoids, finite Relative Kan diagrams, rational
> fan diagrams, affine toric localizations, regular invariant-stratum star
> subdivision, finite SR/Taylor systems, finite weighted GKZ features,
> nonzero complex logarithmic charts, safe p-adic principal charts, supported
> finite-dimensional `A2` diagrams, and frozen Work2 registry constructed in
> Works 2119--2141:
>
> 1. split fibre data with transport reconstructs its total carrier by
>    Grothendieck totalization;
> 2. left and right changes of base are computed by their typed comma
>    categories, and commute with another totalization only through an
>    exhibited Beck--Chevalley, cofinality, or Fubini comparison;
> 3. observer isotropy composes by the exact liftable-kernel sequence
>    (100.4), not by replacing the image intersection with the whole outer
>    kernel;
> 4. native toric realization retains lattice, saturated monoid, chart,
>    overlap, stratum, divisor/Cox, and index data, while its fixed morphism
>    lift fibres are integer polyhedral;
> 5. guarded subdivision folds retain exceptional orbit data and split their
>    GKZ metric into visible and positive-semidefinite within-fibre parts;
> 6. arbitrary finite Stanley--Reisner systems admit a generally nonminimal
>    Taylor--ETP carrier;
> 7. integral exponent matrices induce compatible but typed complex-deck,
>    p-adic-response, lattice-index, and scalar-boundary observers; and
> 8. equality after any declared scalar totalizer never erases the residual
>    groupoid, comma, lattice, exceptional, metric, branch, or native-lift
>    coordinate needed to reconstruct the named carrier.

The theorem is a family of compatible native statements, not an assertion
that schemes, groupoids, chain complexes, p-adic manifolds, and EML germs
live in one undifferentiated category.  Its unifying content is the typed
lift--totalize--observe pattern and its residual discipline.

## 12. Consequences for the project lineages

- **Poly complex.**  It now carries actual affine-chart incidence, orbit
  closure, relative comparison maps, exceptional strata, proof-resolution
  cells, and coherences.  Geometry no longer means only the shape of an
  expression tree.
- **Fold.**  A fold is a change of base followed by a typed totalizer.  Its
  failure to preserve information is structured: isotropy, exceptional
  orbit fibre, native lift obstruction, or within-fibre covariance.  Nested
  folds inherit Fubini and exact residual composition.
- **ETP.**  ETP has moved from disjoint products to arbitrary finite
  monomial relation systems through Taylor lcm cells.  Minimal resolutions
  become a compression layer rather than a prerequisite for representation.
- **Factorization.**  It has both addressed monomial fibres and a toric
  scheme realization.  Markov/Graver connectivity and geometric
  realizability are now distinct observers with an explicit comparison.
- **EML.**  Its uniform operation network lives on complex or p-adic
  logarithmic charts, admits intrinsic positive Bell jets, and can fold large
  branch trees while retaining deck isotropy and domain.
- **Object-per-dimension.**  Orbit/stabilizer complementarity and
  exceptional attachments supply its strongest native example.  Dimension
  is relative to an interface, and lattice index can occupy a higher residual
  rank without changing the face incidence.
- **Work2 topology.**  Relative Kan explains exactly what free completion
  does and reduces native realization to a source lifting problem.  It gives
  a tractable question without falsely declaring the old topology solved.
- **Coxeter/BGP.**  The support boundary is now a comma-category calculation.
  The outside arrow is a typed obstruction with kernel and cokernel, not an
  informal caveat.
- **Metrics/Kähler.**  Projective toric models supply Hessian metrics, and
  total covariance supplies their exact fold residual.  This is the first
  general answer to what survives when a metric fold is not an isometry.
- **Reflection.**  Toric feasibility, subdivision comma fibres, Taylor
  proof cells, and covariance residuals add four orthogonal search geometries
  to the global relation complex.

The largest conceptual gain is that residuals are no longer merely warning
labels.  Several have become mathematical objects with composition laws:

\[
 \boxed{
 \begin{array}{c}
 \text{observer loss}\to\text{kernel/intersection},\\
 \text{base-change loss}\to\text{comma comparison fibre},\\
 \text{toric coarse loss}\to\text{index/divisor/exceptional stratum},\\
 \text{metric fold loss}\to\mathbb E\operatorname{Cov}(-\mid Q),\\
 \text{native realization loss}\to\text{lift fibre}.
 \end{array}}                                                     \tag{100.25}
\]

## 13. Reflective discovery result

Twenty questions were frozen before search.  The answer-blind pass read only
the public 24-capability packet and the 995-rule parent grammar.  It retained
1,255 routes and exercised eight meta-operators.  Visibility scores were then
discarded.

Independent reconstruction produced:

- eleven confirmations or sharpenings;
- five new cross-lineage theorems;
- four sharp nonpromotions; and
- no global parent schema promoted by analogy.

Thirty-one Lean 4.33 theorems certify the stable finite algebraic spine with
warnings as errors and no proof escapes.  The persistent grammar now has
1,040 productions.  The global relation complex has 1,302 nodes, 2,385
edges, 2,539 higher cells, 1,401 residual signatures, and 24,124 proof
routes.  Every one of the 1,255 blind routes, all four negative routes, and
all 31 nonminimal Taylor cells remain searchable.

The search succeeded most strongly where it exposed a common carrier rather
than a common phrase.  `TOK12` found lcm-labelled subset cells;
`TOK13` found conditional covariance on fold fibres; and `TOK20` found the
same integer exponent matrix acting in complex, p-adic, lattice, and boundary
receivers.  Independent mathematics—not the ranking—established each result.

## 14. Exact boundary

Theory 100 does not provide:

1. an equivalence between scheme gluing and bare pointwise Kan extension;
2. a universal residual for arbitrary observers or totalizers;
3. a reconstruction theorem for nonsplit fibrations without descent data;
4. literal stack inertia from a coarse lattice quotient alone;
5. a blowup interpretation for every fan subdivision;
6. a minimal resolution for every SR/Taylor carrier;
7. a general ramification-divisor formula for singular or stacky toric maps;
8. a global complex logarithm across zeros and branch loci;
9. a full p-adic torus coordinate supplied only by the principal logarithm;
10. source-native Work2 fillers for the fourteen free cells;
11. ambient BGP reflection across a nonzero outside incidence;
12. an intrinsic EML extension through the toric boundary;
13. an infinite, completed, or derived Relative Kan theorem;
14. a proof that comma-nerve homology recovers geometric fibre cohomology;
15. a universal amplituhedron interpretation of the associahedral toric
    model; or
16. completeness of the 1,040-production grammar.

These are typed open interfaces.  The evidence rules out several naïve
formulations but does not freeze the subjects as dead ends.

## 15. Recommended successor frontier

The highest-value successor is a **Coefficiented Relative Fibre and Native Lift Frontier**.
Its governing question should be:

> When can an addressed combinatorial/comma fibre, equipped with a native
> coefficient system and isotropy action, reconstruct the geometric fibre
> strongly enough to decide native lifting and to transport residuals through
> derived totalization?

A coherent campaign would have six interacting lanes:

1. put cellular, sheaf, and local-system coefficients on subdivision comma
   fibres so the exceptional `P1` cohomology is visible;
2. build explicit toric quotient-stack presentations and compare their true
   inertia with lattice-index residuals;
3. turn Work2 source lifting and repaired ambient BGP reflection into finite
   obstruction complexes rather than yes/no registry tests;
4. Morse-minimize Taylor--ETP carriers while retaining contraction data as
   higher proof cells;
5. extend the exponent response packet to rectangular maps, strata, and
   logarithmic cotangent complexes; and
6. freeze queries only after these native coefficiented carriers exist, then
   search the now-enriched relation complex for a general coefficiented
   residual-transfer law.

This successor targets the precise point where the current theorem stops:
the difference between a contractible incidence fibre and a geometrically
nontrivial coefficiented fibre.  It also attacks the two most valuable open
native seams—Work2 and ambient BGP—without sacrificing the toric, metric,
factorization, or EML gains.

> **Freeze evidence, not ontology.**  Theory 100 promotes a common method of
> lifting, totalizing, observing, and retaining loss.  Its diversity of
> native carriers is evidence for the method, not permission to identify the
> carriers prematurely.

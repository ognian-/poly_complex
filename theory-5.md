# Arithmetic Polyhedral Complexes — Choice-Free Relation-Bearing Localization

## Post–Work-118 successor theory

## Abstract

This document is a versioned successor to `theory-4.md`.  It preserves the
completed Audit-7 free-groupoid functors and their proof-relevant
change-of-choice cocycle.  Audit 7 showed that, after selecting a tree--cotree
certificate `q` for every semantic sphere, the literal path groupoid maps to
the generated Morse path groupoid by the roof

```text
F_q(g) = contract(q(source)); transport; expand(q(target)).
```

Work 118 proved that different selections produce naturally isomorphic
functors.  That result still presented the family through selected
representatives.  Work 119 removes this last presentational dependency.

There is a canonical normal-coordinate functor

```text
N : LiteralPathGroupoid -> MorsePathGroupoid
```

which maps a literal object directly to the normal object indexed by its
exact realized Work-86 coefficient and maps a generator by equality
transport.  It does not choose a tree, a cotree, or an SDR term.  More
structurally, it factors as

```text
LiteralPathGroupoid
  -- K --> Discrete(ImageCoefficient)
  -- J --> MorsePathGroupoid.
```

For every selected section `q`, its chosen contraction is the component of a
canonical natural isomorphism

```text
theta_q : F_q ~= N.
```

The Work-118 comparison is exactly

```text
eta(q,r) = theta_q ; theta_r^(-1)
```

as an equality of bundled natural isomorphisms.  Therefore the entire
codiscrete diagram of selected functors is naturally isomorphic, without a
base-section choice, to the constant diagram at `N`.

The discrete coefficient spine has a further consequence: `N` maps every
two parallel literal paths to the same Morse arrow.  Conjugation by
`theta_q` proves the same statement for every `F_q`.  This does not equate
the source paths and does not make the whole Morse target thin.  It says that
the localization image is endpoint-only on each literal hom-set.  Hence any
honestly declared relation between parallel literal paths satisfies the
required map-equality premise for every selected localization, independently
of choice.  Work 120 now supplies the generic typed relation, its honest
quotient groupoid, and the factorization and natural-isomorphism descent APIs.
It still does not manufacture a relation from parallel endpoints; Work 121
must instantiate the API with universal registered-reverse bigons.

The actual categorical connected-component map induced by `N`, transported
through the proved Work-117 component equivalences, is again the frozen
comparison

```text
c : pi0(literal v3.1) -> pi0(generated certified SDR).
```

It remains surjective and, given a realized polynomial, is not injective
under the uniform residual stabilization.  Choice removal therefore does not
repair the residual literal moduli forgotten by the Morse coordinate.

## 1. Immutable predecessor boundary

The predecessor is commit `a1b223d` (`Work 118`).  The following remain
immutable inputs:

- `theory-4.md`, `theorem-ledger-4.json`, `audit-7.md`, and
  `audit-7-coverage.md`;
- Works 109--118 and experiments 124--133; and
- the exact selected presentation
  `M_total/post-audit5/defect-wallet-pilot/v3.1` with digest
  `9fa906d3cb8373e0b519b27b94f9660028e32b84340a18c8a7c3ffaa81c818de`.

Audit-8 results belong to this file, `theorem-ledger-5.json`, `audit-8.md`,
and `audit-8-coverage.md`.

## 2. The canonical coefficient spine

Fix one `LiteralArrowPresentation`, one family

```text
Choice : SemanticSphere -> Type,
choiceExists : forall sphere, Nonempty(Choice sphere),
```

and thus the one generated Morse target containing every contraction term in
that family.  No section of `Choice` is fixed.

For a literal object `B`, define

```text
K(B) = realizedCoefficient(U(B)).
```

For a typed literal generator `g : B -> B'`, Work 112's semantic preservation
and Work 113's exact coefficient-table characterization give equality of
these subtype-valued realized coefficients.  The prefunctor maps `g` to the
corresponding arrow in `Discrete(ImageCoefficient)`.  The free-groupoid
universal property extends this assignment to `K`.

The functor `J` sends a realized coefficient to the corresponding generated
Morse normal object and maps its equality arrows by `eqToHom`.  Work 119
constructs `N` directly as the free-groupoid lift of the normal-object
assignment and separately proves

```text
N = K ; J.
```

Thus canonicality is not obtained by hiding a default selection.  Neither
`K`, `J`, nor `N` mentions a selected choice term.

## 3. Selected contractions trivialize the family

For a section `q`, the object component

```text
theta_q(B) : original(U(B)) -> normal(realizedCoefficient(U(B)))
```

is the exact contraction generator carrying `q(U(B))`.  Its inverse is the
formal groupoid inverse of that same contraction.  On a literal generator,
the selected roof followed by the target contraction reduces to the source
contraction followed by the normal equality transport.  Free-groupoid lift
uniqueness extends this square to every path and yields

```text
theta_q : F_q ~= N.
```

The component of

```text
theta_q ; theta_r^(-1)
```

is `contract(q);expand(r)`, exactly the Work-118 word.  Extensionality proves
the bundled equality with `eta(q,r)`; this is stronger than equality only
after applying `pi0`.

Let

```text
Sec = forall sphere, Choice sphere.
```

Work 119 uses `Codiscrete Sec` only as the indexing category of selections.
Its unique arrow `q -> r` maps to `eta(q,r).hom`; Work 118's identity and
cocycle equalities prove the functor laws.  The objectwise `theta_q` then
forms

```text
D : Codiscrete Sec -> (LiteralPathGroupoid -> MorsePathGroupoid),
D ~= const(N).
```

The coefficient spine is deliberately `Discrete`, while the selection index
is deliberately `Codiscrete`.  Interchanging them would either invent
coefficient arrows or erase the nontrivial change-of-choice comparisons.

## 4. Endpoint-only image on hom-sets

For parallel source paths `p,p' : B -> B'`, the two arrows `K(p)` and
`K(p')` lie in one hom-set of a discrete category, hence are equal.  Applying
`J` gives

```text
N(p) = N(p').
```

Naturality of `theta_q` and cancellation of its target isomorphism then give

```text
F_q(p) = F_q(p')
```

for every selected section.  The theorem quantifies over arbitrary parallel
paths in the literal free groupoid; its proof does not enumerate a finite
panel.

This theorem has a sharp interpretation.  The Morse comparison cannot
detect literal loop or parallel-path information.  Future square, pentagon,
and higher relations therefore meet the map-equality premise once their
boundaries have been honestly constructed and typed; Work 120 proves that
every such cell-respecting functor factors uniquely through the honest
categorical quotient.  Conversely, the
theorem supplies no source two-cell, no equality of literal paths, and no
coherence among possible derivations.  A formal nonfaithfulness result would
additionally require a formally bridged pair of distinct source arrows;
finite reduced-word witnesses alone are not promoted to that claim.

## 5. Exact connected-component shadow

Work 119 defines `normalCoordinateFunctorPi0` from the actual
`N.mapConnectedComponents` map and transports it through Work 117's source
and target categorical-component equivalences.  On a representative it is
the component class of the corresponding normal object.  The certified
contraction connects that normal object to the original object used by the
Work-117 object assignment.  Quotient induction therefore proves

```text
pi0(N) = object-assignment pi0 = c.
```

The existing surjectivity and, for a supplied realized polynomial, the
uniform-stabilization obstruction transfer exactly:

```text
Surjective(pi0(N)),
not Injective(pi0(N)).
```

No injectivity, bijectivity, or recovery of the residual literal fibre is
created by passing to canonical normal coordinates.

## 6. Executable and formal seam

Lean proves the universal statements for arbitrary sections and arbitrary
parallel paths.  The executable Work-119 layer replays exact selected
certificates on finite panels only.  It records the zero-length normal
transport, selected-contraction factorization, recovery of the Work-118
change word, and genuinely distinct reduced registered-reverse/formal-inverse
source words whose Morse images coincide.  Those rows establish nonvacuity
and mutation resistance; they are not the universal proof and are not a
formal source-path inequality theorem.

The formal source contains no `sorry`, `admit`, custom axiom, or `unsafe`
declaration.  Its major theorem dependencies are the same standard
`propext`, `Classical.choice`, and `Quot.sound` dependencies already present
in the predecessor categorical quotient development.

## 7. Typed relations and the actual quotient groupoid

For a groupoid `C`, Work 120 defines a presentation with a Type-valued family
of cells over each ordered object pair and two separately stored parallel
boundaries:

```text
Cell(X,Y) : Type,
leftBoundary(cell), rightBoundary(cell) : X -> Y.
```

Its primitive hom relation is inhabited exactly when a supplied cell has the
two requested boundaries.  Equal endpoints are only the typing condition;
they provide no inhabitant.  This remains true in the empty presentation even
for an arrow paired with itself.

The relation-bearing source is the actual mathlib category

```text
Q(P) = CategoryTheory.Quotient(P.homRel).
```

It inherits a groupoid structure from `C`.  Its canonical functor identifies
the two boundaries of every declared cell, and its equality theorem has the
exact form

```text
Q(P)(f) = Q(P)(g)
  iff EqvGen(CompClosure(P.homRel))(f,g).
```

Thus whiskering, symmetry, and transitivity arise from the generated
categorical closure.  The raw relation is not broadened to a congruence or to
all parallel arrows.

If `F : C -> D` maps every supplied cell boundary pair equally, Work 120
constructs a unique functor `descend(P,F) : Q(P) -> D` whose precomposition
with the quotient functor is exactly `F`.  Equality of quotient functors and
natural transformations is detected after that precomposition.  Natural
isomorphisms lift as well, so a natural isomorphism between two
cell-respecting source functors descends between their factorizations.  In
particular, any endpoint-only functor respects any honestly supplied
presentation, but this observation still supplies no cell.

## 8. Compiling the Work-115 proof-relevant syntax

Work 120 wraps one Work-115 `FiniteReversibleGraph` as a local quiver and
takes the free groupoid on all of its directed edges.  The compiler sends
`nil` to an identity, `single(edge)` to the positive free-groupoid generator,
and binary `append` to composition.  A registered reverse edge is compiled
as its own positive-generator term; it is not silently compiled as a formal
inverse, and no arrow inequality is claimed.

The derived two-presentation has only three primitive constructor families:
the two orientations of inverse bigons and the supplied face cells.  The
left and right boundaries of each are compiled separately.  Induction over
all ten `PathDerivation` constructors proves equality of the compiled quotient
arrows.  Consequently Work 115's old hom-wise `FilledPathClass` quotient maps
canonically into the appropriate hom-set of the honest quotient category.

Only soundness is proved.  The map from `FilledPathClass` is not claimed
injective, surjective, or an equivalence, and Work 115's bounded thinness does
not transfer without such additional input.  The Python atlas remains finite
predecessor evidence rather than a constructed Lean face-presentation term.

## 9. Retained boundary and next stages

Works 119--120 still do not identify every exact v3.1 registered reverse with
the corresponding formal inverse; Work 121 supplies that occurrence-universal
operation and its bigon cells and then descends the complete choice-free
diagram.  No new Peiffer square or overlap pentagon is attached in Work 120,
and the Work-115 bounded faces are not promoted to occurrence-complete
schemas; that classifier belongs to Work 122.  The primitive nine-face shell
remains unfilled until Work 123.

Quotient equality does not retain a unique derivation witness and proves no
uniqueness or contractibility of two-cells.  Different choice types,
nonemptiness witnesses, presentations, and target groupoids remain
uncompared.  Vertical, wallet, structural, Z13, and Z31 occurrence
completeness, global double or globular coherence, convergence, and finite
derivation type remain beyond Audit 8.

## 10. Registered reverses by symmetric completion

The exact v3.1 objects are history-sensitive.  A raw vertical move followed
by its raw inverse restores the current fibre state and the legacy object
digest, but changes the certified history length from zero through one to
two.  Consequently the raw return object is not the original exact object.
There is no honest endpoint-exact involution on raw `V31TotalStep` payloads
without erasing proof-relevant object data.

Work 121 instead replaces the directed generator quiver of exact v3.1 by a
typed symmetric completion on the same history-sensitive objects.  Every
verified seed `g : X -> Y` gives two positive tokens

```text
F(g) : X -> Y,
R(g) : Y -> X.
```

The registered-reverse operation toggles those constructors and is exactly
involutive.  `R(g)` is not a raw v3.1 step, not an already registered inverse
payload `F(h)`, and not definitionally the formal free-groupoid inverse of
`F(g)`.  Full typed certificate tokens bind the seed and both exact endpoints;
the 21-row executable inventory is only nonvacuity evidence.  A verified seed
outside that panel with a colliding legacy admission digest demonstrates that
the constructor and validator are genuinely occurrence-indexed rather than
representative-indexed.

The symmetric semantic relation adds only converse edges.  Lean proves that
its `EqvGen` components are exactly the original directed components, so the
object-level moduli problem is unchanged.  The symmetric free groupoid then
receives precisely two primitive inverse-bigon constructor schemas:

```text
F(g);R(g) => id_X,
R(g);F(g) => id_Y.
```

They are indexed by any symmetric generator.  Indexing once by `F(g)` and
once by `R(g)` therefore gives redundant proof-relevant inhabitants with the
same two boundary pairs; “two” refers to the constructor/boundary schemas,
not to the cardinality of all formal inhabitants over one raw seed.

Applying the Work-120 typed quotient proves

```text
Q(R(g)) = Q(F(g))^(-1)
```

for every generator.  This equality is earned after quotienting by declared
cells; it is neither a source definitional equality nor an equation inferred
from endpoints.  No square, pentagon, or other geometric interaction enters
this quotient.

The complete Work-119 comparison descends.  The coefficient and
normal-coordinate functors and every selected functor factor uniquely; both
natural-isomorphism families descend with their components; the Codiscrete
selection diagram, constant normal diagram, and their natural trivialization
are reconstructed.  The coefficient/normal factorization and the
change-of-choice factorization through normal coordinates remain valid.

Because the quotient is same-object and its canonical functor is full, Work
121 constructs an actual connected-component equivalence.  Transport through
the raw-to-symmetric component equivalence gives

```text
pi0(descended normal-coordinate functor)
  = Work119 pi0(N)
  = c.
```

Surjectivity is unchanged.  Noninjectivity and nonbijectivity still require
`UniformResidualStabilization` and one supplied realized polynomial.  The
descent supplies no faithfulness, quotient equivalence, source thinness, or
new comparison across different choice families.

Thus Work 121 closes the global inverse-plumbing layer while preserving the
interaction frontier.  The next stage must determine which Z22 interaction
cells are actually admitted.  In particular, overlap cardinality cannot be
used by itself to manufacture an identity, square, or pentagon; failed
residual guards and proof-relevant occurrence multiplicities have to be kept
in the classifier.

## 11. Counterexample-corrected Z22 interactions

Work 122 shows that the expected all-zero collared Z22 trichotomy is false.
The intersection size of two selected face sets does not determine their
interaction.  Disjoint occurrences can compete to create the same diagonal,
so both residual legs fail.  A one-triangle overlap can have no five-cycle
because an existing complement edge blocks every prospective arm.  Even one
geometric diagonal can carry four exact ordering/schema occurrences with only
two target states.

The executable replacement keeps all of that proof relevance.  On a supplied
carrier it enumerates both diagonal orders and both Z22 schemas, stores
admitted occurrences separately from rejected candidates, and classifies an
exact coinitial pair only after replaying residual guards.  A shared-triangle
pair launches a complete bounded search for simple length-three positive Z22
paths supported on the exact five local vertices.  The number of proof arms
and the number of distinct state cycles are different invariants.

For the fixed Work-115 pentagons, the proof-arm counts are

```text
(8,16,8,8,8,16),
```

whereas the state-cycle counts are

```text
(1,2,1,1,1,2).
```

The expected atlas arm occurs exactly once in each complete arm set, but it
is never the only proof arm.  This is precisely why a representative
pentagon cannot be promoted by forgetting occurrence order and schema.

The strongest complete concrete presentation is therefore the fixed
reverse-collared labelled hexagon: 14 objects, 21 undirected edge slots, 42
directed arrows, three squares, and six pentagons.  Its nine literal face
words are complete for that table only.  They are not an arbitrary-carrier
occurrence census, and the Work-115 budget `649` remains a tagged Cartesian
budget rather than a realized count.

The formal promotion has the same two-layer boundary.  Lean first constructs
the literal finite reversible graph and nine-face presentation without a
semantic Z22 interpretation.  Independently, for any Work-121 symmetric
literal presentation and any actually supplied typed parallel face family,
it forms the sum of inverse bigons and supplied faces and takes the actual
categorical quotient.  A face must be inhabited explicitly; common endpoints
cannot manufacture one.

All Work-119 comparison data then descend through that supplied-face
quotient.  The coefficient, normal, and selected functors factor uniquely;
the natural isomorphisms, choice diagram, and trivialization descend; the
categorical component equivalence survives; and both normal and selected
maps on components remain

```text
pi0 = c.
```

The selected map is independent of the selected section.  Its conditional
noninjectivity still requires `UniformResidualStabilization` and a supplied
realized polynomial.  This is invariance under adding declared cells, not a
claim that the literal finite table supplies every semantic cell.

Thus Work 122 earns a nontrivial relation-bearing finite atlas and a generic
choice-free face-augmentation theorem, while refuting the hoped-for global
geometric classifier.  Vertical, wallet, structural, Z13, and Z31
interactions remain open.  Equality between two-cell derivations, arbitrary
interchange, global double/globular coherence, convergence, and finite
derivation type also remain open.  Work 123 may attach only the one bounded
three-cell whose complete nine-face boundary is explicitly reconstructed.

## 12. The first bounded globular three-cell

Work 123 fills that exact shell.  The common equator is the literal closed
path

```text
(0,1,4,13,12,11,9,7,5,0),
```

and two separately typed composites take it to the identity path.  The upper
composite uses faces `(0,7,6,4,2)`; the lower uses `(8,5,3,1)`.  Their orders
are duplicate-free and disjoint, so every one of the three square and six
pentagon cells occurs exactly once.  One indexed three-cell constructor has
precisely these two derivations as boundary.  It does not manufacture a cell
for any other parallel pair.

The cellular shadow explains why this is the coherent capstone of the bounded
atlas.  With Work 115's 21 edges and nine faces, the signed boundary of the
new cell is

```text
(1,-1,1,-1,1,-1,1,1,-1).
```

It lies in the kernel of `D2`.  Eight pinned rows contain a unimodular
`8 x 8` minor, so `rank(D2)=8` and the integral kernel is exactly the
primitive rank-one subgroup generated by that vector.  Its first coordinate
splits `D3`; hence the bounded two-cycles are precisely the image of `D3`, the
bounded `H2` quotient is killed, and bounded `H3` is zero.

There is also one honest local interchange test: the face-`0` and face-`1`
loops can be collapsed in either order, and both routes are separately sound
in the quotient.  Their proof-relevant derivation terms are not equated.  The
test therefore gives local three-dimensional evidence without silently
promoting a global interchange or coherence law.

The consequence for the global programme is substantial but sharply
delimited.  Audit 8 now supplies a choice-free categorical localization,
declared two-cell quotients, universal inverse bigons, a nontrivial bounded
square/pentagon atlas, and one primitive three-cell whose cellular effect is
exact.  This proves that the architecture extends coherently through one
genuine three-dimensional relation.  It does not supply the missing global
occurrence classifier: vertical, wallet, structural, Z13, and Z31
interactions, arbitrary derivation interchange, global double/globular
coherence, convergence, and finite derivation type remain the next frontier.

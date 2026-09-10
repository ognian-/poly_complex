# Reflective geometric meta-grammar

Status: discovery charter opened at Work 777.

Date: 2026-09-02.

> **Freeze evidence, not ontology.**

## 1. Purpose

Theory 52 replaced a hoped-for linear hierarchy by a residual-complete
observer lattice.  Its common interface is a typed representation of a path
groupoid, but its 25 observers and 25 adapters are still a hand-curated
atlas.  This campaign asks whether the atlas can become an active discovery
instrument without becoming its own source of truth.

The central search object is a typed parallel-route problem

\[
 A\mathrel{\substack{p\\[-1mm]\longrightarrow\\[-1mm]q}}B,
 \qquad p\ne q,
 \tag{RGM.1}
\]

together with a family of observers.  The engine must determine the first
observer at which the routes differ, retain that difference with its native
coefficient type, and propose—never certify—a completion of the diagram.

The intended transition is

\[
\boxed{
\text{static relation ranking}
\longrightarrow
\text{typed generation of near-commuting diagrams}
\longrightarrow
\text{candidate correction objects}.}
\tag{RGM.2}
\]

## 2. Chart item

A reflective chart item is

\[
\Xi=(U,\partial U,\tau,\Gamma,\mathcal O,\rho,
      \operatorname{Res},\operatorname{Prov}),
\tag{RGM.3}
\]

where:

- `U` is a finite support or a virtual indexed support schema;
- `∂U` is an arbitrary typed separator, not necessarily a consecutive rank;
- `τ` records object and coefficient categories;
- `Γ` records domain, branch, orientation, positivity, regularity, and
  approximation guards;
- `O` is a finite observer packet;
- `ρ : Π₁(B) → C` is an optional typed path-groupoid representation;
- `Res` is a typed residual packet; and
- `Prov` records derivation, witness, realization level, and status.

Two items share a chart class only when their exposed interfaces, coefficient
types, and guards agree.  A common scalar score never identifies them.

## 3. Meta-grammar

The grammar acts on observer packets rather than merely on expression trees.
Its initial production families are:

1. typed construction and composition;
2. restriction, gluing, and guarded descent;
3. refinement and coarsening of virtual supports;
4. rank-skipping semantic readout with a separately checked incidence repair;
5. path composition, inversion, whiskering, and filling;
6. differentiation, jet prolongation, metric raising, and connection
   correction;
7. factorization, elimination, normalization, and ramification readout;
8. path weighting, transfer, folding, and symbolic reduction; and
9. observer forgetting, residual retention, and candidate completion.

A production has typed inputs and output, a guard transformer, a semantic
contract, an observer action, and a provenance status.  The grammar is
versioned and extensible.  Failure to recognize a relation is not evidence
that the relation does not exist.

## 4. Arbitrary separators and rank skips

The chart parser works over finite incidence hypergraphs.  A separator is a
typed port set `S` whose removal divides a support into an inside and an
outside; it need not be a string interval, manifold boundary, or adjacent
cell rank.  Natural join and hiding give the finite relational semantics.

A rank skip

\[
J_{r,s}:R_r\to R_s,\qquad r-s>1,
\tag{RGM.4}
\]

remains a semantic map.  A phantom paired-cylinder repair may normalize its
incidence profile only after an explicit contraction is supplied.  The
semantic square and chain contraction are independent gates.

## 5. Parallel-route comparison

For two well-typed paths `p,q : A → B`, comparison proceeds through a
declared observer order or partial order:

\[
\mathcal O_0(p)=\mathcal O_0(q),\ldots,
\mathcal O_{k-1}(p)=\mathcal O_{k-1}(q),\qquad
\mathcal O_k(p)\ne\mathcal O_k(q).
\tag{RGM.5}
\]

The first separating observer is a localization hint, not an assertion that
the observers form a total hierarchy.  Incomparable separations are kept as
a Pareto fingerprint.

The initial residual languages remain distinct:

| coefficient setting | comparison residual |
|---|---|
| additive/linear | `q-p`, with image/coimage factorization |
| group transport | `q p^{-1}`, up to conjugacy when based |
| permutation local system | conjugacy class/cycle action |
| relation or fold | kernel-pair/fibre witness |
| sheaf or guarded germ | descent or domain obstruction |
| factorization | ideal, syzygy, normalization, or conductor data |
| metric/connection | isometry, vertical-energy, or curvature defect |
| chain/topology | boundary, homology, or attaching-map obstruction |

These share a comparison interface, not one algebraic operation.

## 6. Residual completion

The creative centerpiece is **residual completion**.  Given a near-commuting
diagram, the engine searches a bounded dictionary for an object `R` and maps
making the discrepancy explicit.  In finite-dimensional linear algebra,

\[
\delta=q-p:V\to W
\tag{RGM.6}
\]

has the canonical image/coimage factorization

\[
V\twoheadrightarrow V/\ker\delta
\xrightarrow{\ \bar\delta\ }
\operatorname{im}\delta\hookrightarrow W.
\tag{RGM.7}
\]

The least possible intermediate dimension is `rank δ`.  Recording
`(p,δ)` makes `q=p+δ` recoverable.  Other coefficient categories require
their own completion patterns; no additive subtraction is smuggled into
monodromy, ideals, or descent.

Promotable statements must be reconstructed outside the search
implementation.  A high score, a short residual, or a visually compelling
diagram is never a proof.

## 7. Lazy chart packing

Search is bounded by support size, route length, guard complexity, coefficient
size, and observer depth.  Equivalent partial derivations are packed by a
key containing

\[
(\partial U,\tau,\Gamma,\mathcal O,\rho,
 \operatorname{Res},\text{realization level}).
\tag{RGM.8}
\]

The key deliberately includes more than denotation.  Virtual indexed
families remain symbolic.  Refinement occurs only in a finite region needed
by a production or checker.  Higher squares and cubes record commuting
independent rewrites so that their orders are not repeatedly enumerated.

## 8. Weighted reflection

For a finite derivation forest, inside propagation sums production weights
and outside propagation measures contextual sensitivity.  First and second
logarithmic derivatives can attribute visibility to productions and their
interactions.  Signed weights retain their algebraic meaning and are never
called probabilities.

Ranking is multi-observer and Pareto-aware.  Homology identifies independent
cycle probes; typed holonomy tests their representations.  Neither `H₁`, a
metric score, nor any other single observer is allowed to decide promotion.

## 9. Preregistered discovery targets

| id | target | success witness | decisive near-miss |
|---|---|---|---|
| M1 | typed observer meta-grammar | type-safe closure over all Theory 52 observer nodes | an admitted production composes across incompatible coefficients |
| M2 | arbitrary-separator chart | order-independent finite relational gluing and hiding | same interface but different semantics is packed |
| M3 | path-groupoid route generator | complete bounded enumeration of well-typed parallel routes | an ill-typed or guard-invalid route survives |
| M4 | linear residual completion | exact rank factorization and minimal dimension | a lower-dimensional completion of a higher-rank defect |
| M5 | nonadditive residual families | correct group, permutation, descent, and ideal comparison | one scalar erases a certified distinction |
| M6 | reflective inside/outside attribution | exact agreement with brute-force route derivatives | signed weights interpreted probabilistically |
| M7 | homology/holonomy sieve | cycles screened topologically and tested representation-wise | equal `H₁` called equal transport |
| M8 | cross-lineage discovery | at least two independently reconstructed new relations or correction laws | heuristic output promoted directly |
| M9 | differential/integral object-per-dimension | a finite Stokes/integrability/solution-space model | raw dimension alone determines semantics |
| M10 | path-integral/dynamics fold | exact path sum and a necessary-and-sufficient finite lumpability gate | arbitrary state quotient called a transfer fold |

## 10. Frozen adversarial controls

The campaign must catch at least the following mutations:

1. erase a domain or branch guard;
2. compose mismatched coefficient categories;
3. pack equal interfaces with unequal observer packets;
4. treat a rank skip as an iterated differential;
5. accept a one-sided phantom repair;
6. infer global descent from a tangent kernel;
7. replace a second-jet chain rule by its tensor term;
8. identify flat transport with metric compatibility;
9. infer monodromy from a discriminant order;
10. replace a permutation conjugacy class by cycle defect;
11. infer holonomy from `H₁` rank;
12. call a signed chart distribution probabilistic;
13. let oracle labels enter ranking;
14. score a failed gate as novelty;
15. certify a candidate from search output; and
16. claim the finite grammar or benchmark is globally complete.

## 11. Work map

| Work | scope |
|---:|---|
| 777 | charter and preregistration |
| 778 | Theory 52 observer meta-grammar |
| 779 | arbitrary separators and rank-skipping incidence |
| 780 | typed path-groupoid production grammar |
| 781 | lazy geometric chart packing |
| 782 | parallel-route enumerator |
| 783 | typed residual signature algebra |
| 784 | minimal residual-completion synthesizer |
| 785 | cross-category completion patterns |
| 786 | weighted inside/outside attribution |
| 787 | Pareto observer fingerprints |
| 788 | homological/holonomy visibility sieve |
| 789 | branch–ramification–factorization probe |
| 790 | differential/integral object-per-dimension systems |
| 791 | path-integral, EML, transfer, and dynamics fold probe |
| 792 | blinded reflective search |
| 793 | independent reconstruction and adversarial gate |
| 794 | Lean formal spine |
| 795 | Theory 53, theorem ledger, and atlas publication |
| 796 | read-only capstone |

## 12. Evidence boundary

The campaign reads current sealed artifacts and performs fresh probes.  It
does not replay historical Works.  Source pins establish provenance; they do
not make an old result true by ceremony.  Every executable claim is bounded
as stated, and every general theorem must have a separate mathematical proof
or remain explicitly open.

## 13. Theory 53 closure

Works 777–794 execute this charter. The campaign closes every preregistered
target in its declared formal, conditional, or finite scope and catches all
sixteen adversarial mutations. The resulting theory and operational selector
are [theory-53.md](theory-53.md) and
[reflective-meta-grammar-observer-atlas.md](reflective-meta-grammar-observer-atlas.md).

The main promoted mechanism is a typed parallel-route chart with arbitrary
separators, path-groupoid representations, native residuals, and provenance.
Lazy packing compresses independent choices and virtual indexed families.
Residual completion is minimal for finite-dimensional linear maps and remains
typed in groups, permutations, relations, sheaves, ideals, metrics, and chain
objects. Homology screens cycles; it never replaces representation holonomy.

Three independently reconstructed bridge families validate reflective
discovery: monomial discriminant/ramification/delta completion, cellular
exactness through local curl plus global periods, and the general associative
residual telescope for transfer folds. The blinded engine proposed them; the
clean-room mathematics and Lean spine established their scoped status.

The charter is executed, not closed as ontology. General residual
universality, a global stack/2-category, scalable arbitrary-incidence search,
higher local-coefficient sieves, broader singularities, continuous path
integrals/dynamics, guarded EML superoptimization, enriched ETP, metric and
amplituhedron transport, derived systems, and genuinely external discovery
corpora remain explicit reopenings.

## 14. Theory 54 exact-ranked extension

Theory 54 adds fifteen optional witness coordinates and thirteen typed
productions to this grammar. The base chart remains unchanged. Exact rank,
gap curvature, attachment provenance, deformation obstruction, local-system
class, Fourier/Hodge frame, factor presentation, and the two fold residuals
pack only when their exposed witnesses agree; forgetting emits a receipt.

The blinded extension produced eight held-out-stable review requests. A
standard-library clean room reduced them to six semantic classes and four
general bridge families, while retaining one transfer symmetry as bounded
evidence. Monoid-character gap weighting and the cyclic annihilator law are
new grammar productions justified outside the search. The updated operational
router is [exact-ranked-reflection-atlas.md](exact-ranked-reflection-atlas.md).

## Residual-relift and second-jet extension

Work 2596 appends 79 productions to the exact 1,518-production Theory 108
grammar. Sixty-one rules are provenance-preserving campaign receipts. The
remaining eighteen are reusable, typed operations for graded occurrence loss,
splitting torsors, guarded symmetric and attachment relifts, nonlinear
second-jet response, cycle matching and absolute homotopy, native Work2
obstruction, completed solid/perfectoid measures, balanced Kähler redundancy,
and the occurrence-relift second-jet decomposition.

The extension deliberately assigns three different kinds of authority:

1. native proofs license scoped mathematical productions;
2. sourced transfers remain scoped to their declared receivers; and
3. visibility and exhaustive search only generate review requests.

In particular, the Work2 MateUX boundary and full Kähler Conjecture 5.8 enter
as open obstruction coordinates, not theorems. This makes the grammar more
capable of proposing cross-lineage routes while preserving the principle that
only independent mathematical checking promotes a route.

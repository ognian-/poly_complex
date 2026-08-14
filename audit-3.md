# Remaining-work campaign plan after work-1 through work-46

Date compiled: 2026-08-14

Status: implementation plan only.  This document does not promote any open
claim, close any ledger record, or alter the theorem boundary of work 1--46.

## 1. Executive verdict

Work 39--46 completes the stated audit-2 program at each stage's declared
finite or theorem-level scope.  It does not exhaust the research frontier.
The live ledger has three open stable identifiers,

- `rewrite.fdt`;
- `boundary.phi-tv-pairing`;
- `carrier.global-recognition`;

and one conditional record, `rewrite.pi0-confluence`.  In addition, twelve
substantial deferred programs are described only in prose, while unrestricted
evaluation connectivity is open only in the human ledger.  They include the
unital scalar category, stable higher rewrite cells, geometric lifts of toric
moves, ribbon/modular data, filtered categorification, Hochschild deformation,
realization monodromy, and the Newton/circuit/minimal-geometry questions.

The clean next campaign is Work 47--67.  It begins with a correction and trust
gate, not a new classification claim.  The remaining stages are split into
five lanes that can proceed mostly independently:

1. scalar and categorical semantics;
2. rewrite coherence and finite derivation type;
3. incidence, toric geometry, and realization spaces;
4. boundary state sums and carrier recognition;
5. categorification, deformation, and complexity.

Every stage below has a finite input object or an exact presentation, a
deterministic experiment, an adversarial review target, an exit condition, and
an explicit nonclaim.  A negative theorem or a smallest counterexample is a
valid stage result; bounded evidence is never allowed to close a universal
ledger record.

## 2. Review campaign and evidence protocol

Three independent read-only audits were run against the post-Work-46 tree.

- The ledger audit compared `theorem-ledger.json`, `audit-2-coverage.md`, and
  the theorem boundaries in work 39--46.
- The theory audit classified the unresolved programs in theory Section 25
  by dependency, likely invariant, and smallest honest theorem cut.
- The implementation audit inspected the Python, Sage, and Lean surfaces for
  unfinished contracts, float/trust seams, available finite enlargements, and
  reproducible backends.

The implementation campaign must retain the evidence vocabulary of Work 39:

| label | required evidence |
|---|---|
| proved | a derivation or checked formal proof with the stated quantifiers |
| computed | exhaustive exact computation of one named finite object |
| finite evidence | a bounded search or sample, never a universal conclusion |
| conditional | a proved implication whose hypotheses remain separate obligations |
| counterexample | a deterministic witness against the prior statement |
| screen | necessary tests that do not constitute recognition |

For each Work, the work log must name the mathematical object before reporting
counts, record every dependency by stable identifier, keep a negative control,
and receive an independent read-only review.  The reviewer must recompute at
least one headline result through a different presentation, ordering, or
backend whenever that is practical.

## 3. The exact remaining frontier

### 3.1 Explicit ledger obligations

| stable identifier | current status | actual missing obligation | first stage that can affect it |
|---|---|---|---:|
| `rewrite.pi0-confluence` | conditional | well-founded orientation, occurrence-complete local confluence modulo AC, and the modulo-AC bridge for the broader recorded rewrite object | no scheduled closing stage; Works 51--52 first prove a smaller presentation |
| `rewrite.fdt` | open | a finite homotopy basis for the broader recorded unrestricted presentation, not one bounded fiber or four-rule fragment | no scheduled closing stage; Works 50 and 52 are strict precursors |
| `boundary.phi-tv-pairing` | open | a natural boundary condition, label dictionary, observable family, state vectors, cylinder projectors, and gluing pairing over the record's full quantified class | 58 only if that full family is constructed |
| `carrier.global-recognition` | open | a complete `S3`/`B3` decision algorithm on all finite valid triangulations in the advertised class and a correctness argument | 61 |

The unrestricted evaluation-fiber classification is also open in the human
ledger: equality of evaluations is not known to imply rewrite connectivity.
Works 49--52 supply a controlled escalation, but Work 47 must first give this
question and the scoped four-rule theorems their own stable identifiers.  The
original broad rewrite records retain their quantifiers and cannot be closed by
renaming or narrowing their objects.

### 3.2 Deferred scopes that need stable identifiers

Work 47 should add machine-readable records for the following programs before
later implementation starts.

| program | smallest honest first cut | deliberate boundary |
|---|---|---|
| persistent higher rewrite cells | stable inclusions from `U_(4,3)` through `U_(5,4)`, induced homology maps, occurrence-level 3-cells, selected local systems | a bounded tower is not global coherence |
| defect syzygies | compare the 21 occurrence presentation, six-polynomial presentation, minimal resolution, and base-extended flip-cycle module | algebraic syzygies are not automatically polygraphic cells |
| Orlik--Terao closure | coordinate-product saturation for the represented `U_(2,4)` circuit ideal | one represented matroid only |
| geometric toric lifts | exhaustive auxiliary-vertex/move budget for the four-swap `T0`--`T9` difference | bounded obstruction is not global finite generation |
| exact polytope/persistence invariants | exact GKZ/signature/fiber polytopes and a declared flip-potential chamber problem | no arbitrary extension-complexity theorem |
| unital Lawvere semantics | add nullary `0,1 : 0 -> 1`, reify polynomial tuples, and prove the cartesian normal form | not the full braided/ribbon PROP word problem |
| rank-two ribbon/modular data | fixed Fibonacci, Yang--Lee, and pointed `Z/2` rules with gauge fixed | not all based rings `X^2=1+nX` |
| filtered geometric categorification | one filtration and maps for one named finite move family | not invariance under every arithmetic or Pachner move |
| quantum-plane Hochschild theory | fixed algebra, bimodule, grading, and verified resolution | generic `q` and named specializations only |
| realization quotient and monodromy | represented `U_(2,4)`/`PGL_2`, cross ratio, and one braid local system | not general realization-space classification |
| minimal geometry and circuit complexity | one parametric polynomial family plus a bounded Pareto panel | no global optimization algorithm |
| universal categorical package | initiality for the exact implemented presentation | not completeness of its relations for all geometry |

### 3.3 Corrections that precede new theory

The implementation audit found two load-bearing contract problems.

1. `apoly/macro.py` claims that `connectivity_sequence(A,B)` reaches `B`, but
   it reaches only a value-equivalent normal representative.  The public
   predicate checks equality of `Phi`, not equality of the requested endpoint.
   It returns `True` for an empty zero target while retaining a zero face, and
   for targets that differ only in face geometry.
2. `apoly/newton.py` calls its hull exact but uses floating Qhull, floating
   linear programming, and rounding.  Its reported dimension is the ambient
   exponent dimension rather than the affine dimension of the polytope.

There is also trust and hygiene debt: inert legacy experiment branches, a Lean
`True -> True` carrier axiom, and a `True` contractibility compatibility
sentinel.  The Lean comments delimit these declarations honestly, but they
must not appear in a trusted theorem inventory.  Work 47 resolves or isolates
all of these before later stages consume their APIs.

## 4. Dependency graph

The smallest useful dependency structure is:

```text
W47 contracts/ledger
  +--> W48 Lawvere -------------------------------> W64 Hochschild
  +--> W49 rewrite tower --> W50 natural 3-cells
  +--> W51 AC termination --> W52 scoped completion/FDT
  +--> W53 defect/OT --> W54 geometric lifts --> W63 ball kernel
  |                 +--> W55 polytope/persistence
  |                 +--> W59 filtered categorification
  |                 +--> W65 realization monodromy
  +--> W56 ribbon gauge --> W57 modular/tube
  +--> W58 boundary pairing       (uses Work 43; W57 is optional comparison)
  +--> W60 recognition gate --> W61 total recognition
                                  +--> W62 ball census --> W63 ball kernel
                                                           +--> W66 complexity

W48--W66 completed lanes ---------------------------------> W67 UAPoly capstone
```

The recommended execution order is 47, then the independent roots 48, 49, 51,
53, 56, 58, and 60.  Works 50, 52, 54--55, 57, and 61 follow their displayed
roots.  Work 59 uses the objectwise rewrite and defect maps from Works 49--50
and 53.  Work 62 follows total recognition; Work 63 follows the frozen census
and can import Work-54 gadgets.  Works 64--66 follow 48, 53, and 62
respectively.  Work 67 explicitly depends on every completed lane, including
Works 64--66; it is a capstone, not a reason to serialize the earlier work.

## 5. Recommended Work sequence

### Work 47 — exact contracts, trust boundary, and remaining ledger

Objective: make the post-audit interfaces say exactly what they establish and
give every deferred program a stable machine-readable status.

Implementation cut:

- define the endpoint equivalence first: literal dataclass equality currently
  includes the complex name, face order, labels, weights, and triangulations;
  then replace macroface value-connectivity by typed, reversible moves whose
  replay reaches that endpoint, or a documented structural equivalence class;
- retain discarded merge/split and zero-face data in inverse certificates and
  add explicit permutation, rename, or redecoration moves when those are part
  of the endpoint contract; the current target-dependent construction is not
  a canonical normal form and cannot be repaired by renaming alone;
- handle the empty zero presentation, repeated weights, zero scaffolding, and
  geometry/redecoration explicitly;
- replace floating Newton hull and dimension calculations by exact rational or
  Sage polyhedra, fail closed when the exact backend is unavailable, and define
  both affine and ambient dimensions for the empty polytope and a point;
- remove inert experiment branches and directly regress occurrence labels;
- delete, deprecate, or quarantine vacuous Lean declarations so the trusted
  theorem inventory cannot count them;
- add stable ledger records for every row in Section 3.2, unrestricted
  evaluation connectivity, the scoped four-rule convergence/FDT results, the
  bounded independent ball census, and the corrected macro/Newton contracts;
  validate parity between JSON and Markdown.  Candidate identifiers include
  `rewrite.unrestricted-evaluation-connectivity`,
  `rewrite.four-rule-ac-convergence`, `rewrite.four-rule-fdt`,
  `ball-search.bounded-universe-classification`,
  `macro.literal-endpoint-replay`, and `newton.exact-affine-hull`.

Likely artifacts:

- `apoly/macro.py`, `apoly/newton.py`, and `apoly/polygraph.py`;
- `env-lean/EnvLean/Certs.lean` and `env-lean/EnvLean/Squier3.lean`;
- legacy corrections in `experiments/exp16_macrofiber.py`,
  `experiments/exp54_definition_ledger.py`, and `work-2.md`;
- `theorem-ledger.json` and a new live `audit-3-coverage.md`;
- `experiments/exp62_contracts.py` and `work-47.md`.

Adversarial controls: empty versus one-zero-face presentations, equal values
with different face labels, inverse move replay, repeated weights, affine
lower-dimensional supports, degenerate hulls, coordinate permutations, and
integer coordinates larger than `2^53`.

Exit condition: every advertised endpoint and hull result is exact; the exact
hull API never falls back to floats; every
remaining program has a stable status, scope, evidence type, and permitted
wording; no `True` sentinel is reported as a theorem.

Nonclaim: this gate repairs contracts and bookkeeping.  It proves no new
global connectivity, geometry, or coherence theorem.

### Work 48 — the unital polynomial Lawvere theory

Objective: identify the scalar categorical target completely before adding
braiding, deformation, or universal geometric relations.

Implementation cut:

- extend the Work-45 typed syntax by nullary `zero, one : 0 -> 1`;
- keep cartesian polynomial semantics separate from fixed-arity braid
  semantics;
- reify every finite tuple of integer polynomials as a typed diagram using
  copying, addition, multiplication, antipode, deletion, zero, and one;
- define the semantic-kernel quotient explicitly: two diagrams are equivalent
  exactly when `cartesian_evaluate` gives the same polynomial tuple;
- normalize that quotient to polynomial tuples and prove evaluator/reifier
  identities by structural induction;
- separately test whether the displayed finite diagram equations present the
  whole semantic kernel; do not infer syntactic completeness merely from the
  semantic quotient definition;
- formalize the finite-variable first cut in Lean if the Python construction
  exposes a stable inductive syntax.

Likely artifacts: `apoly/lawvere.py`, a small compatibility extension of
`apoly/braid_groupoid.py`, `experiments/exp63_unital_lawvere.py`, and
`work-48.md`.

Adversarial controls: arity zero, constant maps, negative coefficients,
unused inputs, duplicated inputs, zero outputs, variable permutations, and
two distinct diagrams for the same polynomial tuple.

Exit condition: every declared polynomial map is constructively represented,
evaluation after reification is the identity, and equality in the explicitly
defined semantic-kernel quotient is decided by polynomial normal form.  A
finite-equational-presentation theorem is reported only if its completeness is
proved independently.

Nonclaim: this is not a word-problem theorem for the braided, Frobenius,
ribbon, or geometric PROP, and crossings are not collapsed into cartesian
swaps without an explicit quotient.

### Work 49 — persistent rewrite fibers

Objective: replace a single finite 2-complex by a nested tower and determine
which identities among relations persist as the syntax bound grows.

Read-only reconnaissance found the following candidate counts.  They are
preliminary inputs to Work 49, not promoted results; `exp64` must reproduce
them independently before they enter the ledger.

| bound | AC universe | `x` fiber | internal edges | 2-cells | `rank H_2` |
|---|---:|---:|---:|---:|---:|
| `U_(4,3)` | 383 | 50 | 111 | 83 | 21 |
| `U_(5,3)` | 1,613 | 179 | 522 | 580 | 236 |
| `U_(5,4)` | 2,279 | 265 | 770 | 845 | 339 |

The existing 83 cells can be retained as a chosen subcomplex of the larger
bound, while 18 of the old exits appear to become internal.  This must not be
treated as a literal cellular inclusion until cell identity is stable across
bounds: the current deterministic join path can change when the ambient graph
grows.

Implementation cut:

- key edges and 2-cells by occurrence witnesses independent of enumeration
  order and ambient reachability choices;
- either preserve each old cell literally or map it to an explicit 2-chain in
  the larger complex;
- construct and verify inclusion/comparison chain maps and induced maps on
  integral homology across all three bounds;
- retain representatives of the 21 old `H_2` classes and classify their
  images, including every exit that becomes internal;
- compare at least two enumeration orders and two valid choices of join paths.

Likely artifacts: stable-cell extensions to `apoly/polygraph.py`,
`experiments/exp64_rewrite_tower.py`, and `work-49.md`.

Exit condition: all three counts are reproduced, every comparison map has
occurrence-level provenance and is a chain map, and the persistence barcode or
module of `H_1/H_2` across the declared bounds is exact.

Nonclaim: a bounded persistence module is not unrestricted connectivity,
pseudonaturality, contractibility, FDT, or a classification of all local
systems.

### Work 50 — natural 3-cells and finite rewrite 3-coherence

Objective: determine which persistent `H_2` classes are filled by genuine
identities among occurrence-level relations rather than arbitrary cellular
kernel vectors.

Implementation cut:

- choose deterministic normalizing paths on the stable Work-49 cell model;
- build every edge-naturality filler from actual occurrence-branching 2-cells;
- compare the two induced fillers around each genuine 2-cell and retain the
  resulting occurrence-level spherical diagram as a candidate 3-cell boundary;
- attach only those natural spheres and verify `d_2 d_3=0`, integral and
  selected twisted `H_2/H_3`, and explicit van Kampen diagrams;
- for any class declared outside this coherence family, provide a quotient
  class, dual cocycle, or other exact obstruction; failure to find a filler is
  not a certificate;
- review alternate normal sections and remove-one-3-cell controls.

Likely artifacts: `apoly/polygraph3.py`,
`experiments/exp65_rewrite_3coherence.py`, and `work-50.md`.

Exit condition: every 3-cell boundary is a replayable occurrence-level
spherical diagram, and at least one persistent class is naturally killed or
is separated from the generated boundary module by an exact obstruction.

Nonclaim: arbitrary kernel-basis fillers are forbidden.  Finite 3-coherence is
not global coherent normalization or FDT.

### Work 51 — termination order for the four-rule AC semiring fragment

Objective: settle termination for the smallest unrestricted presentation for
which the project has complete bounded evidence before attempting a coherent
completion.

Implementation cut:

- define a finite binary term syntax and an explicit AC congruence; the current
  variadic canonical Python representation is an implementation quotient, not
  itself a finite polygraph presentation;
- fix exactly `add-zero`, `mul-one`, `mul-zero`, and distributive expansion;
- mechanically test each proposed recursive-path, polynomial, or nested
  multiset measure against every rule and every context constructor;
- prove a successful well-founded order in Lean, or return a smallest certified
  reduction cycle/counterexample and revise the orientation;
- independently recount reductions in finite universes larger than the proof
  examples as negative controls, never as the termination proof.

Likely artifacts: `apoly/ac_termination.py`, disciplined extensions of
`env-lean/EnvLean/Termination.lean`,
`experiments/exp66_ac_termination.py`, and `work-51.md`.

Exit condition: a checked well-founded order for the fixed four-rule relation,
or a deterministic obstruction identifying the failing rule/context and the
required reorientation.

Nonclaim: this says nothing about the larger `RewriteO` rules with copying,
negation, folding, or inverse collection.

### Work 52 — AC critical completion and scoped FDT

Objective: combine Work-51 termination with occurrence-complete critical
branching modulo AC and state the exact coherent-completion theorem used.

Implementation cut:

- implement finitary critical unification for the fixed binary presentation
  modulo its explicit AC equations, not a bounded term scan;
- prove occurrence completeness and every modulo-AC overlap hypothesis needed
  by the selected coherent-completion theorem;
- name and cite the exact coherent-completion-modulo-equations theorem in the
  Work log and translate each of its finitarity, convergence, and coherence
  hypotheses to a checked project lemma; termination plus joinability alone is
  not accepted as an FDT argument;
- join every critical scheme or retain the smallest unjoinable scheme;
- formalize local confluence, the modulo-equations bridge, and the resulting
  four-rule convergence in Lean;
- only after verifying the theorem's finitarity and modulo-equation hypotheses,
  construct the corresponding finite Squier/coherent homotopy basis.

Likely artifacts: `apoly/ac_completion.py`,
`env-lean/EnvLean/ACCompletion.lean`, disciplined extensions of
`Confluence.lean` and `Capstone.lean`,
`experiments/exp67_ac_completion.py`, and `work-52.md`.

Adversarial controls: nested AC occurrences, identical operands, overlap
deduplication, alternative binary representatives of one AC class, the known
inverse cycles from the historical unoriented relation, and an independently
generated larger finite universe.

Exit condition: either checked scoped records
`rewrite.four-rule-ac-convergence` and `rewrite.four-rule-fdt`, or an exact
critical/unification obstruction that leaves them open.

Nonclaim: the original `rewrite.pi0-confluence`, `rewrite.fdt`, and unrestricted
evaluation-connectivity records retain their broader quantifiers and remain
conditional/open unless those objects are separately proved.

### Work 53 — defect resolutions and the exact Orlik--Terao closure

Objective: turn first-order defect labels into identities among defects and
compare those algebraic relations with geometric flip cycles.

Implementation cut:

- distinguish the 21 oriented edge-occurrence presentation from the six
  distinct defect polynomials by constructing the factorization
  `R^21 -> R^6 -> I`;
- extend the integral cycle module of the 14-vertex flip graph to the chosen
  polynomial base ring and map it first to `ker(R^21 -> I)`;
- compare those raw occurrence syzygies with the six-generator presentation
  syzygies and with a minimal free resolution of `R/I`;
- fix a homogenization or an explicit filtration before reporting graded Betti
  data or a Hilbert series, and verify every differential and `d^2=0`
  independently through Sage/Singular;
- compute the kernels and cokernels of both presentation-comparison maps;
- distinguish graph boundaries, scalar defect identities, and genuine
  polygraphic coherence classes;
- for the represented `U_(2,4)` example, saturate the circuit ideal by the
  coordinate product and compare it scheme-theoretically with the reciprocal
  plane closure.

Likely artifacts: `apoly/defect_resolution.py`, extensions to
`apoly/defect_algebra.py`, `experiments/exp68_defect_resolution.py`, and
`work-53.md`.

Exit condition: checked raw and minimal resolutions, an exact classification
of which occurrence-level flip cycles account for which syzygies under the
two comparison maps, and equality or a named discrepancy between the saturated
circuit and OT closures.

Nonclaim: an algebraic syzygy is not called a rewrite 2-cell or 3-cell without
an occurrence-compatible lift.

### Work 54 — certified geometric lifts of toric moves

Objective: locate the geometric obstruction inside the algebraically connected
hexagon fiber by lifting, or obstructing, its known algebraic macro-moves.

Implementation cut:

- reuse rather than recompute Work 40's Markov/Graver basis, 576-point toric
  fiber, and minimax debt barrier;
- fix a finite label alphabet, an explicit gadget grammar, and auxiliary-
  vertex, face, and move budgets before search;
- exhaustively seek reversible geometric gadgets for the four Graver swaps in
  the `T0`--`T9` difference, validating every intermediate carrier and exact
  endpoint;
- return either a minimal lift or a complete obstruction within the declared
  grammar and budget;
- compare the boundary of every successful gadget with the occurrence-level
  defect syzygies from Work 53.

Likely artifacts: `apoly/geometric_lifts.py`,
`experiments/exp69_geometric_lifts.py`, and `work-54.md`.

Adversarial controls: inverse move replay, geometry-only endpoint changes,
label permutations, zero scaffolding, removal of one allowed gadget, and an
independent enumeration of the fixed grammar.

Exit condition: a minimal certified lift or bounded no-lift certificate for
each required Graver swap, followed by an exact positive path or bounded
obstruction for `T0`--`T9`.

Nonclaim: this does not prove finite geometric generation outside the declared
gadget grammar and budget.

### Work 55 — exact secondary/fiber polytopes and flip persistence

Objective: turn the selected flip potential into exact polyhedral, Reeb, and
persistence invariants and relate their changes to defect syzygies.

Implementation cut:

- fix one rational coordinate realization of the 14-triangulation convex
  hexagon before forming GKZ vectors;
- distinguish and compute three objects: the secondary polytope, convex hulls
  or slices in signature coordinates, and one precisely named
  Billera--Sturmfels fiber polytope for an explicit projection;
- compute affine dimensions, facets, relevant normal cones, and a finite
  extension-complexity target or explicitly retain extension complexity as
  open;
- classify lower-star `H_0` persistence and the graph Reeb/merge quotient for
  a declared rational specialization;
- for parameters, use all relevant potential-equality loci; call them
  hyperplanes only in coordinates where their linearity is proved;
- compare persistence events with the Work-53 syzygy classes and the Work-40
  minimax barrier.

Likely artifacts: `apoly/polytope_invariants.py`, extensions to
`apoly/secondary.py`, `experiments/exp70_secondary_persistence.py`, and
`work-55.md`.

Adversarial controls: ties, negative labels, coordinate permutations, a
second rational realization, exact-versus-float disagreement, and a brute-force
recount of all 14 vertices and 21 edges.

Exit condition: exact data for all three named polytope constructions and the
full declared `H_0` barcode/Reeb quotient, with every chamber boundary stated
in its correct coordinate ring.

Nonclaim: no arbitrary extension-complexity or persistence classification is
made; any uncomputed extension-complexity program remains explicitly open.

### Work 56 — fixed rank-two braided and ribbon gauge classes

Objective: extend the convention-fixed spherical data to the first complete
braided/ribbon gauge classification on fixed fusion rules.

Implementation cut:

- construct the Yang--Lee Galois conjugate in the same explicit spherical
  convention as the Fibonacci datum;
- solve both hexagons for fixed pointed `Z/2`, Fibonacci, and Yang--Lee
  associators;
- fix the exact number fields, pivotal choices, gauge groups, and equivalence
  relations before counting structures;
- quotient gauge and record stabilizers rather than counting coordinate slices;
- classify the declared pivotal, spherical, braided, and ribbon structures;
- verify both hexagons, balancing, Galois conjugation, and the full
  reverse-category/mirror transformation of convention-dependent data, not
  only `R -> R^-1`;
- quantify an explicit compatibility map or obstruction over all 20 Work-42
  support points.

Likely artifacts: `apoly/rank2_braiding.py`,
`experiments/exp71_rank2_ribbon.py`, and `work-56.md`.

Exit condition: every retained fixed-rule orbit is classified up to the fixed
gauge/equivalence relation as braided, premodular, modular-candidate, or
degenerate, with exact ribbon data and all 20 compatibility tests recorded.

Nonclaim: this is not a classification of every rank-two based ring
`X^2=1+nX`; excluding all `n>=2` needs a separate obstruction theorem.

### Work 57 — modular, tube/center, FS, and surgery invariants

Objective: classify the invariants induced by the Work-56 gauge classes without
assuming that every braided pointed or rank-two branch is modular.

Implementation cut:

- compute twists and Frobenius--Schur indicators for every retained branch;
- compute exact `S` and `T`, apply modular determinant and Verlinde only to
  branches proved nondegenerate, and record premodular quotients separately;
- construct the declared tube/center data and compare it with the direct
  braided calculation;
- evaluate a normalization-fixed right-handed trefoil and the Poincare
  homology sphere in a fixed orientation and `+/-1` trefoil-surgery convention;
- verify gauge, mirror, Galois, orientation, and normalization behavior.

Likely artifacts: `apoly/modular.py`, `experiments/exp72_modular_tube.py`, and
`work-57.md`.

Exit condition: every Work-56 class has exact FS/twist data and a classified
modular or premodular invariant profile, with the named link/manifold values
reproduced independently.

Nonclaim: tube/center data does not classify all Morita equivalence classes of
boundary conditions, and no arbitrary fusion-category modular classification
is claimed.

### Work 58 — an explicit boundary state-space pairing

Objective: make the proposed `Phi`/TV bridge a genuine boundary construction
or prove that the first natural ansatz cannot provide it.

Implementation cut:

- choose and record one boundary algebra/module-category object and a
  non-tautological dictionary from scalar vertex labels/monomials to boundary
  data, explicitly distinguishing scalar label `0` from a tensor-unit simple
  object that may also be indexed by `0`;
- first compute the dimension obstruction for an unmarked `S2`; if that state
  space is too small, fix marked or punctured boundary data before attempting
  to encode a monomial family;
- enumerate admissible states on two triangulations of the chosen boundary;
- construct the cylinder transfer matrix and verify its exact idempotence,
  image, rank, and triangulation-change intertwiner;
- construct the boundary vectors for one pointed and one nonpointed theory;
- pair a declared local observable family with monomial-pyramid boundary states;
- prove naturality and the gluing identity over the full declared family, or
  prove an exact obstruction for that ansatz;
- treat Work-57 center data only as an optional comparison: TV boundary data
  requires the Work-43 spherical category and chosen module/algebra object,
  not prior braiding.

Likely artifacts: `apoly/boundary_state.py`,
`experiments/exp73_boundary_pairing.py`, and `work-58.md`.

Adversarial controls: basis and gauge changes, orientation reversal, two
triangulations of `S2`, zero labels, a nontrivial monomial, projector rank, and
an observable chosen before seeing the desired scalar value.

Exit condition: explicit state vectors, projectors, a natural pairing family,
and gluing certificates over the ledger record's quantified class, or a theorem
that the declared boundary ansatz cannot realize `Phi`.  A one-fixture success
receives a narrower computed ID; only the full family can close
`boundary.phi-tv-pairing`.

Nonclaim: a scalar face sum is never relabeled as a TQFT state by definition,
one successful example is not a universal specialization theorem, and the
selected boundary object is not a classification of module-category boundary
conditions up to Morita equivalence.

### Work 59 — filtered geometric categorification

Objective: add presentation-sensitive data to the coefficientwise complex
without losing checkable move invariance.

Implementation cut:

- define an objectwise assignment `K -> C(K)` before constructing maps;
- choose one filtration from Work-49/50 redex-coherence data and Work-53 defect
  syzygies, together with occurrence-compatible maps from both sources into
  the objectwise complex;
- choose either a smaller enriched move family with more than one component,
  or a loop/monodromy invariant of the full connected Work-44 fiber; an
  object invariant preserved along every edge of that connected fiber cannot
  separate two of its objects;
- construct the resulting bicomplex and prove both differential squares and
  anticommutation;
- compute the first spectral-sequence pages over the integers;
- construct explicit filtered chain maps and homotopies for every move in the
  smaller named family, or an explicit chain action for every selected loop;
- seek an equal-`Phi` separator only across distinct declared move components,
  or seek nontrivial loop monodromy; if neither occurs exhaustively, prove the
  exact collapse/trivial-action theorem.

Likely artifacts: `apoly/filtered_cat.py`,
`experiments/exp74_filtered_categorification.py`, and `work-59.md`.

Adversarial controls: filtration reversal, basis permutation, insertion of a
contractible coefficient pair, deletion of one coherence cell, two
Tietze-equivalent presentations, and integral versus field coefficients.

Exit condition: a well-defined objectwise filtered functor on the named move
category plus either a strict equal-`Phi` separator across its components, a
nontrivial certified loop action, or an exhaustive collapse/triviality result.

Nonclaim: no arithmetic, braid, geometric, or Pachner move outside the stated
generator list is included without its own chain maps and homotopies, and no
classification of all local systems is claimed.

### Work 60 — recognition backend and trust/certificate gate

Objective: make the recognition dependency reproducible and state exactly
which correctness facts are checked locally and which are trusted externally.

The current `apoly` environment has no Regina installation.  This stage must
pin and validate an external complete recognizer, or select a local
normal-surface/crushing implementation plan.  A fixture-only Boolean wrapper
is not a certificate and cannot close global recognition.

Implementation cut:

- add a repository-pinned environment artifact and exact version capture;
- document the backend's complete-recognition correctness theorem as trusted
  input unless the project can replay a complete certificate;
- define a stable triangulation serialization and round-trip tests;
- specify which normal-surface/crushing traces can be replayed locally and
  keep opaque backend decisions visibly distinct;
- freeze the fixture panel and the complete advertised input class for Work 61.

Likely artifacts: environment/lock documentation, the serialization/trust
layer of `apoly/recognition.py`, `experiments/exp75_recognition_backend.py`, and
`work-60.md`.

Exit condition: a reproducibly installed backend, exact trust statement,
stable input round trips, and locally replayed certificates wherever the
backend supports them.

Nonclaim: this infrastructure gate does not close
`carrier.global-recognition`; opaque backend output is trusted computation,
not a project-verified certificate.

### Work 61 — complete `S3`/`B3` recognition integration

Objective: expose a total recognizer on all finite valid triangulations in the
advertised class while preserving checkable construction certificates and a
separate honest bounded-search API.

Implementation cut:

- retain Work-46 local-link validation as the input combinatorial-manifold gate;
- expose a total `recognize_s3` decision through the Work-60 trusted or
  certificate-replayable backend;
- for `B3`, require a connected combinatorial 3-manifold with boundary exactly
  one certified `S2`, cap that boundary by a triangulated ball, and prove the
  PL Schoenflies reduction used to call the closed recognizer;
- keep bounded Pachner search as a separate three-valued API with explicit
  `unknown` and never use it as the total decision;
- test standard and nonstandard spheres, the Poincare sphere, a tetrahedral
  ball, a non-ball homology carrier, a solid torus, singular complexes,
  relabelings, and subdivisions.

Likely artifacts: `apoly/recognition.py`,
`experiments/exp76_global_recognition.py`, and `work-61.md`.

Exit condition: a total Boolean decision on every finite valid triangulation
in the advertised class, its correctness reduced explicitly to locally proved
lemmas plus the Work-60 trusted theorem/certificate checker, and independent
fixture/relabeling review.  Only then may `carrier.global-recognition` close.

Nonclaim: finite-target counts, bounded Pachner paths, homology, and local links
remain detectors or construction certificates, not recognition by themselves.

### Work 62 — independent bounded ball census

Objective: revisit theory Sections 25.1--25.2 with an independently enumerated
carrier universe rather than a component generated from one seed, while first
measuring whether the proposed census is computationally viable.

Implementation cut:

- define a finite label alphabet, vertex/tetrahedron/coefficient bounds, memory
  ceiling, and stop threshold in advance;
- enumerate canonical pure complexes independently, record every pruning rule,
  then use Work 61 to retain exactly the `B3` carriers;
- partition them by exact signed signature and `Phi`;
- report exact census sizes and decide the first bounds that Work 63 may
  exhaust without changing them after seeing connectivity results.

Likely artifacts: `apoly/ball_census.py`,
`experiments/exp77_ball_census.py`, and `work-62.md`.

Adversarial controls: independent enumeration order, isomorphism
canonicalization, relabelings, recognizer disagreement, boundary cases at each
bound, and a brute-force sub-bound recount.

Exit condition: a reproducible complete census for preregistered first bounds,
with a documented stop decision and frozen Work-63 universe.

Nonclaim: a census is not a connectivity theorem or a global enumeration.

### Work 63 — bounded ball-preserving geometric-kernel classification

Objective: classify semantic fibers and move components in the frozen Work-62
universe and distinguish induced-graph obstructions from unrestricted ones.

Implementation cut:

- build the graph of the declared ball-preserving moves on the frozen census;
- partition every exact-`Phi` fiber into induced components;
- record every move that exits the bound, as Work 44 records fiber exits;
- separately search paths allowed to leave the original bound but remain under
  one preregistered expanded bound;
- incorporate Work-54 certified lift gadgets and measure which components merge;
- report shortest paths, maximal intermediate sizes, and explicit induced-
  graph witnesses under each move family;
- synthesize a missing move candidate only from certified components, without
  calling induced disconnection a global obstruction.

Likely artifacts: `apoly/ball_kernel.py`,
`experiments/exp78_ball_kernel.py`, and `work-63.md`.

Adversarial controls: multiple seeds used only after enumeration, removal of
one generator, induced versus expanded-bound paths, relabelings, and exact
replay of every shortest path.

Exit condition: an exhaustive component classification for the frozen bounds
and a minimal positive path or induced-graph obstruction for every equal-`Phi`
pair, with all bound exits explicit.

Nonclaim: this is finite evidence only; it does not prove global finite
generation, ball-preserving completeness, unrestricted disconnection, or
polynomial intermediate-size bounds.

### Work 64 — quantum-plane Hochschild deformation

Objective: make the deferred deformation proposal into a specified algebraic
problem whose classes and obstructions can be checked exactly.

Implementation cut:

- construct first over `Q[q,q^-1]` the algebra
  `A = Q[q,q^-1]<x,y>/(yx-qxy)`, its regular bimodule, and internal grading;
- construct and verify a Koszul `A^e` resolution, or state exact internal
  degree bounds if only a truncation is proved exact;
- compute declared graded pieces of `HH^2` and `HH^3`, including representatives
  and coboundary reduction, then form the generic fiber over `Q(q)`;
- form the `q=1` and `q=-1` special fibers separately so denominators or
  nonflat specialization cannot hide rank jumps;
- treat `q=exp(h)` as a distinct formal deformation of
  `A_1=Q[x,y]` over `Q[[h]]` (or the explicit first-order base change
  `q -> 1+h mod h^2`) and compute its Gerstenhaber obstruction there;
- connect only the resulting algebra object, not an analogy, to the unital
  syntax of Work 48.

Likely artifacts: `apoly/deformation.py`,
`experiments/exp79_hochschild.py`, and `work-64.md`.

Adversarial controls: PBW normal-form confluence, `d^2=0`, independent rank
calculations, grading shifts, specialization before versus after reduction,
and a deliberately noncocyclic 2-cochain.

Exit condition: a verified resolution in the claimed range, exact cohomology
representatives, and an explicit obstruction/vanishing calculation.

Nonclaim: no statement covers arbitrary bimodules, all roots of unity, or a
geometric realization of the deformation without additional constructions.

### Work 65 — saturated realization quotient and braid monodromy

Objective: construct the first genuine realization-space invariant that keeps
`Phi` fixed while detecting geometric motion.

Implementation cut:

- use the represented `U_(2,4)` point configuration as the fixed input family;
- build homogeneous Plucker/incidence equations and saturate all forbidden
  minors and irrelevant components;
- choose ordered `M_(0,4)` as the primary quotient, recover the cross-ratio
  parameter after fixing a projective frame, and treat the six `S4` transforms
  and the unlabeled/orbifold quotient as separate objects;
- identify punctures/degenerations and give exact presentations for the chosen
  ordinary fundamental group and, if used, orbifold fundamental group;
- compute the natural spherical braid/mapping-class monodromy;
- compare it with Work 45's ordinary disk braid groupoid only through an
  explicitly constructed framed affine-chart lift, recording its kernel and
  treatment of the spherical full-twist relation;
- compute the induced action on one explicitly chosen refined state or
  invariant while checking that fixed color labels, and hence scalar `Phi`,
  remain constant as projective coordinates move.

Likely artifacts: `apoly/realization_scheme.py`,
`apoly/realization_monodromy.py`, `experiments/exp80_realization_monodromy.py`,
and `work-65.md`.

Adversarial controls: forbidden-minor saturation, alternate projective frames,
the six cross-ratio transforms, inverse loops, pure versus full braid action,
and a scalar-forgetting check on every generator.

Exit condition: a nontrivial monodromy representation with an explicit
equal-`Phi` separator, or a proof that the chosen refinement has trivial action
on this quotient.

Nonclaim: this is one represented realization family, not a general algorithm
for components or fundamental groups of arbitrary realization spaces.

### Work 66 — minimal geometry, Newton/tropical bounds, and circuit complexity

Objective: turn the broad optimization list in theory Sections 25.4--25.5 and
25.11 into one parametric theorem and one exhaustive finite Pareto problem.

Implementation cut:

- use `p_n = product_i (1+x_i)` as the first parametric family;
- replace the quarantined Lean placeholder by a real signed-monomial theorem
  proving that its coefficient `l1` lower bound gives `2^n` active faces in
  the flat literal face-sum model, while a shared factored arithmetic DAG has
  linear size;
- compute its exact Newton cube, Minkowski decomposition, lattice widths, and
  tropical polynomial and normal fan, and state precisely which quantities see
  the compact circuit and which see the expanded support;
- define total faces, vertices, zero scaffolding, maximum valence, and cell
  counts on the frozen Work-62 carrier census and compute its exact Pareto
  frontier for declared `n`;
- compare circuit sharing with the minimum number of decorated Morse-critical
  cells over all enumerated acyclic matchings on that complete finite panel,
  not an unspecified deterministic matching;
- preserve a counterexample whenever a proposed Morse/circuit bound fails.

Likely artifacts: `apoly/complexity.py`, exact extensions to
`apoly/newton.py` and `apoly/morse.py`,
`env-lean/EnvLean/CarrierSignature.lean`,
`experiments/exp81_geometry_complexity.py`, and `work-66.md`.

Adversarial controls: expanded versus factored syntax, variable permutations,
zero coefficients, indecomposable versus decomposable Newton polytopes,
alternative carrier presentations, and exhaustive Pareto dominance checks.

Exit condition: one proved flat-face-sum versus shared-DAG asymptotic
separation, exact Newton/tropical data,
and a complete Pareto classification for the declared finite carrier family.

Nonclaim: no efficient algorithm or canonical form is asserted for every
minimal-geometry metric, and finite Morse correlations are not universal
circuit lower bounds.

### Work 67 — `UAPoly` presentation, formalization, and campaign capstone

Objective: assemble the completed lanes into a universal statement whose
relations and hypotheses are exactly the ones actually implemented.

Implementation cut:

- import and formalize Work 48's scalar evaluator/reifier theorem rather than
  reproving it;
- keep the cartesian scalar presentation separate from braided/ribbon and
  state-sum extensions: on one cartesian monoidal object braiding is forced to
  canonical symmetry and can collapse the intended nontrivial ribbon data;
- state initiality only for each exact presentation already implemented in its
  own lane, and add separately typed functors using Work 56--58 data;
- state the geometric arithmetic presentation parametrically by its declared
  move family and keep completeness an explicit hypothesis; neither scoped
  Work 52 nor bounded Work 63 can discharge global geometric completeness;
- formalize named results only: Work-48 semantic-kernel reification,
  Work-51 four-rule termination if proved, Work-52 scoped completion if proved,
  and Work-66 signed-monomial lower bound;
- update `theory-1.md`, `audit-3-coverage.md`, and `theorem-ledger.json` from
  the final evidence, retaining every negative result and unresolved global
  quantifier;
- run the complete Work-39--67 regression and ledger-parity suite.

Likely artifacts: `apoly/uapoly.py`, a small Catlab presentation if useful,
new `env-lean/EnvLean/UAPoly.lean`, `experiments/exp82_uapoly_capstone.py`, and
`work-67.md`.

Adversarial controls: remove one relation and exhibit the changed model,
separate symmetric from braided crossings, arity-zero constants, gauge and
orientation changes, an incomplete move family, and a static scan of the
trusted Lean declaration surface.

Exit condition: imported/formalized initiality theorems for the exact separate
presentations, all implemented semantic functors typed and tested, and parity between
the theorem ledger, coverage document, work logs, code, and formal artifacts.

Nonclaim: `UAPoly` is not advertised as having exactly all universally valid
geometric relations unless geometric-kernel completeness has actually been
proved.  A conditional universal property remains conditional.

## 6. Stage discipline and reproduction

Every Work should retain the straightforward Work-39--46 shape:

1. write `work-N.md` with status, object, hypotheses, and theorem boundary;
2. place reusable logic in `apoly/` or `env-lean/`, not only in an experiment;
3. add one deterministic fail-fast `experiments/expMM_*.py` driver;
4. print exact counts and named negative controls;
5. compile changed Python modules and build Lean when touched;
6. run the current and predecessor experiment before declaring completion;
7. update both coverage and machine ledger in the same patch;
8. obtain an independent adversarial review and record its disposition;
9. finish with `git diff --check` and an artifact-parity scan.

The common environment is:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
export PYTHONDONTWRITEBYTECODE=1
python -m py_compile apoly/*.py experiments/exp*.py
python experiments/expMM_name.py
./lean-env.sh build                 # whenever env-lean changes
git diff --check
```

Sage-heavy stages may use `sage -python experiments/expMM_name.py`, but the
chosen command and versions must be recorded in the Work log.  Optional
recognition software must be pinned before Work 60 can pass its gate.  Each
stage must capture the exact Sage, Singular, SymPy, SciPy, GAP, and optional
backend versions it actually trusts; Work 47 should add a repository `apoly`
environment lock or reproducible export instead of relying only on prose in
`SETUP.md`.

## 7. Review gates and stop rules

| lane | mandatory independent review focus |
|---|---|
| Work 47--48 | API compatibility, exact arithmetic, arity and universal-property scope |
| Work 49--50 | stable occurrence identities, inclusion maps, natural versus arbitrary higher cells, dual obstructions |
| Work 51--52 | binary AC presentation, well-founded order, critical-unifier completeness, coherent-completion hypotheses |
| Work 53--55 | independent CAS resolution, presentation maps, saturation, exact polyhedra, geometric realizability |
| Work 56--58 | `F/Tet/R` conventions, gauge quotient, modular degeneracy, boundary gluing and Morita nonclaims |
| Work 59 | objectwise functor, integral matrices, filtration, chain maps, homotopies, component or loop scope |
| Work 60--61 | external trust theorem, certificate replay, total recognition, PL capping reduction |
| Work 62--63 | independent enumeration, frozen bounds, explicit exits, no seed-BFS or induced-graph overclaim |
| Work 64--66 | resolution exactness, flat specialization, projective gauge, braid comparison, Pareto exhaustiveness |
| Work 67 | all-lane dependency parity, formal trust surface, every conditional hypothesis and nonclaim |

Stop and split a Work when:

- its input moduli problem, move family, algebra, bimodule, or boundary
  observable is not fixed;
- a backend returns only numerical evidence for a claim labeled exact;
- a bounded enumeration is being used to infer an unrestricted theorem;
- a coordinate slice is being counted without its gauge quotient;
- a chain filler has no occurrence-compatible geometric or rewrite witness;
- recognition reduces to a detector panel or a search that can return
  `unknown`;
- the intended universal property needs a completeness theorem that remains
  merely conditional.

## 8. Terminal frontier after the finite campaign

The campaign gives every research direction an executable first cut, but it
does not promise that finite cuts settle the global questions.

| theory direction | finite/scoped Work cut | residual global question retained after the cut |
|---|---|---|
| Section 25.1 finite algebraic/geometric generation | 53--55 and 63 | finite generation of the full geometric kernel by bounded local moves |
| Section 25.2 ball-preserving completeness | 60--63 | all equal-`Phi` balls, paths allowed arbitrary intermediate size, and polynomial size bounds |
| Section 25.3 subdivision-invariant enrichments | 56--58 | all local weight systems, all Pachner-compatible enrichments, all rank-two based rings, and Morita classification |
| Section 25.4 minimal geometry | 66 | unrestricted optimization of total faces, vertices, scaffolding, valence, cells, genus, and crossing number |
| Section 25.5 arithmetic-circuit complexity | 59 and 66 | universal relations between minimum circuit size, geometric size, and minimum Morse-critical cells |
| Section 25.6 incidence-generated moves | 53--55 and 63 | generation of all natural incidence moves and all secondary-polytope coherence relations |
| Section 25.7 realization monodromy | 65 | saturated quotients, fundamental groups, and monodromy for arbitrary realization families |
| Section 25.8 noncommutative/braided arithmetic | 48, 56--57, and 65 | a coherent general noncommutative/ribbon face functor with complete coherence relations |
| Section 25.9 categorification | 59 | a presentation-sensitive categorification invariant under a complete arithmetic/geometric move family |
| Section 25.10 rewrite coherence | 49--52 | unrestricted evaluation-fiber connectivity, confluence and FDT for the full rewrite object |
| Section 25.11 Newton/tropical bounds | 55 and 66 | general lower bounds, extension complexity, and minimal-realization classification |
| Section 25.12 universal category | 48 and 67 | a proof that the relations are exactly all universally valid geometric arithmetic moves |
| Section 25.13 formalization/software | every stage, integrated in 67 | a fully trusted carrier model, complete global rewrite/geometry proofs, and proof-producing software for all supported claims |

In particular, bounded Work 63 can never discharge the global completeness
hypothesis in Work 67, and scoped Work 52 cannot close the broader rewrite
records.  These residual questions remain explicit planned/open records rather
than disappearing from the roadmap.

## 9. Recommended immediate cut

Implement Work 47 first and independently review it.  Then run Work 48 and
Work 49 in parallel: the former completes the declared scalar semantic target,
while the latter produces the first genuinely new persistent rewrite
invariants.  Works 51, 53, 56, 58, and the backend preparation in Work 60 are
the next independent roots.

The most promising elegant relations to test early are:

- persistent rewrite `H_2` classes versus natural 3-dimensional coherence
  cells;
- flip-graph cycle modules versus syzygies of the defect ideal;
- potential-equality chambers versus Reeb/persistence changes;
- realization-space loops versus spherical braid monodromy and its explicitly
  framed comparison with colored disk braids at fixed `Phi`;
- the exponential gap between expanded active-face complexity and compact
  arithmetic-circuit complexity.

These comparisons lead directly to classifications and invariants.  They also
have exact finite first cuts, so failure will produce useful obstructions
rather than another unqualified research promise.

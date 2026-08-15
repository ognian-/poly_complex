# Detour 1 — associahedral comparison and transversal viability campaign

Date compiled: 2026-08-14

Status: complete and independently reviewed.  The Work-68--78 scopes below
remain the frozen prospective specification; earned outcomes are recorded in
the Work logs, `detour-1-coverage.md`, and the two-phase Work-78 capstone.  No
analogy is promoted to a theorem and no completed Audit-3 stage gate is
reopened.

The planned implementation occupies Work 68--78 and experiments `exp83`
through `exp93`.  A negative theorem, a failed comparison map, or a precise
type/index obstruction is a successful exit when a stage says so.  The detour
is complete only after every stage has a reproducible artifact, explicit
nonclaims, proportional regression coverage, and independent adversarial
review.

## 1. Executive decision

The proposed slogan that the associahedron is the hidden spine of the whole
campaign is too strong in its present form.  There is, however, one exact and
unusually promising spine inside the existing work:

```text
hexagon triangulations
  -> secondary-polytope face boundaries
  -> integral flip-cycle lattice
  -> occurrence defect syzygies
  -> compressed defect syzygies
  -> minimal Koszul direction.
```

Works 53 and 55 already compute this comparison.  The nine associahedral
facet boundaries have rank eight, graph cycles inject with rank eight into
raw occurrence syzygies, their compressed image has rank three, and their
map to the rank-one minimal polynomial syzygy is zero.  This deserves a
standalone invariant, an exact object dictionary, and a small adjacent-size
test before a family conjecture is stated.

The other proposed connections are not discarded without testing.  Each gets
one bounded rescue stage.  The rescue rule is:

1. repair the object, index, coefficient ring, or categorical level;
2. construct one explicit map or comparison, rather than compare names or
   counts;
3. test the smallest nontrivial exact instances;
4. retain the direction only if the map preserves the claimed structure;
5. otherwise record the obstruction and stop that lane.

This gives the speculative points a fair research attempt without allowing a
detour to become an open-ended replacement for the main program.

## 2. Frozen baseline and mandatory corrections

The implementation starts from the following Work-1--67 facts.  They may be
recomputed, but they may not be silently strengthened.

| subject | frozen exact statement | forbidden promotion |
|---|---|---|
| hexagon secondary polytope | affine dimension three; augmented f-vector `(1,14,21,9,1)`; six pentagonal and three square facets | standard f-vector `(9,21,14)` or six total facets |
| hexagon flip graph | 14 vertices, 21 edges, cycle lattice `ZZ^8` | a different or unrestricted triangulation graph |
| defect presentations | raw `R^21`, compressed `R^6`, minimal ideal `<a-1,b-1>` over `R=QQ[a,b]` | the Pluecker ideal or a general `Gr(2,n)` resolution |
| face/cycle comparison | nine facet boundaries generate the cycle lattice with one primitive relation | a polygraphic 3-cell or rewrite filler |
| compressed comparison | graph cycles have rank-three image, rank-five kernel and rank-two cokernel in the six-generator syzygy module | completeness of combinatorial cycles for algebraic syzygies |
| minimal comparison | every graph cycle maps to zero in the essential rank-one polynomial Koszul direction | a statement about all Pluecker linear strands |
| bounded rewrite 3-cells | Work 50's attached columns are integral bases of `ker(d2)` at three named bounds; attached `H2=H3=0`; deleting one gives `H2=ZZ`, `H3=0` | a regular CW 3-ball, punctured manifold, associahedral filler, or unrestricted FDT theorem |
| Work-52 obstruction | the current strict inventory lacks the required rewrite/equation squares and the selected `E`, `Gamma`, and `S(E)` theorem inputs | a proved nontrivial `pi1` class or impossibility of another coherent presentation |
| filtered category `M0` | 14 objects, 18 morphisms, 12 components, no nonidentity loop, and three cross-component separators | monodromy inside a connected full equal-`Phi` fiber |
| boundary ansatz | the fixed regular-simple ansatz forces the scalar specialization `a=b=d_X` | rigidity or finiteness of every categorification with the same fusion rule |
| quantum plane | the algebra family is flat in the declared sense; Hochschild ranks jump; the displayed first-order class lies in `HH^2`; its `HH^3` obstruction class is zero | a nonzero `HH^3` obstruction or a general PBW-flatness theorem |
| realization lane | `M_(0,4)=P1-{0,1,infinity}` for the represented quotient; the Legendre double cover has rank-two integral `H1` and the selected local system uses primitive slopes modulo sign | a rank-one local system or identification with the Fock--Goncharov moduli of local systems on a four-punctured surface |
| sharing lane | literal active-face minimum `2^n`; concrete shared-DAG operation size `2n-1`; no circuit-minimality theorem | equality with extension complexity or PIT hardness without a reduction |
| represented matroid | exact circuit/saturation/elimination equality for the one displayed representation of `U_(2,4)` | a theorem for every rank-two matroid or a Hodge/rigidity classification |

Associahedron naming conventions vary.  Every implementation artifact must
therefore use the unambiguous phrase **three-dimensional hexagon
associahedron** and carry `(vertices,edges,facets)=(14,21,9)`.  A source's
symbol such as `K_4` or `K_5` may appear only with that source's convention
declared.

The full tropical Grassmannian, its positive part, the secondary fan of a
convex polygon, the full Groebner fan of the Pluecker ideal, a cluster fan,
and a real moduli-space chamber are different objects.  No two may be
identified by matching Catalan counts alone.

## 3. Evidence and research protocol

The Work-39 evidence vocabulary remains binding.

| label | required evidence in this detour |
|---|---|
| proved | a derivation or checked formal proof at the displayed quantifiers |
| computed | exhaustive exact computation of one named finite object |
| finite evidence | a bounded panel whose bounds remain in every headline |
| conditional | a proved implication with its unproved hypothesis stored separately |
| counterexample | a deterministic exact witness against a proposed bridge |
| screen | a necessary compatibility test that does not establish an equivalence |
| rejected | a proposed identification is ill-typed or fails its declared screen |

Every Work must:

- name its source and target objects before constructing a map;
- distinguish equality, isomorphism, combinatorial equivalence, homotopy
  equivalence, and numerical coincidence;
- use primary sources for external theorem inputs and mark those inputs as
  imported rather than newly proved;
- expose coefficient rings, gradings, orientations, label orders, gauges,
  and positive/full fan choices;
- provide a reusable implementation module where a computation is involved;
- add a deterministic fail-fast experiment and malformed-input controls;
- preserve all Work-1--67 gates;
- receive an independent read-only review, preferably using a different
  presentation, ordering, or exact backend;
- update `theorem-ledger.json` and the new `detour-1-coverage.md` with exact
  machine/human parity.

Literature resemblance is never evidence for a map.  A source theorem can
justify one side of a dictionary, but the bridge to a project object must be
implemented or proved here.

## 4. Central invariant: the associahedral comparison gap

Let `P6` be the selected three-dimensional hexagon associahedron, `G6` its
oriented one-skeleton, and `R=QQ[a,b]`.  With the existing orientation
conventions, the cellular boundary map is

```text
partial2 : ZZ^9 -> ZZ^21,
im(partial2) = Z1(G6;ZZ) = ZZ^8,
ker(partial2) = ZZ.
```

After extension of scalars to `R`, Work 53 supplies comparison maps from the
cycle module to the raw, compressed, and minimal defect-syzygy modules.  The
baseline Smith/rank profile is:

| map | rank | kernel | cokernel |
|---|---:|---:|---:|
| nine face generators to graph cycles | 8 | `ZZ` | `0` |
| graph cycles to raw syzygies | 8 | `0` | `R^12` |
| graph cycles to six-generator syzygies | 3 | `R^5` | `R^2` |
| graph cycles to minimal syzygy | 0 | `R^8` | `R` |

The detour will define the **associahedral comparison gap** of a declared
finite presentation to be the complete typed package consisting of:

```text
source cellular chain complex,
target free presentation/resolution,
explicit comparison maps,
Smith data over ZZ where defined,
graded ranks over the declared polynomial ring,
kernels and cokernels of every comparison,
homology of the corresponding mapping cones when a genuine chain map exists,
and functoriality data under declared relabellings or inclusions.
```

A scalar rank difference alone is not the invariant.  If no genuine chain
map exists at a proposed level, the stage must retain only the separate
module maps and record the obstruction to a mapping cone.

The first classification target is whether the missing minimal direction is:

- forced by a general polygon/defect construction;
- dependent on the label specialization `[1,a,b,1,1,1]`;
- a feature only of the selected nonminimal presentation; or
- an isolated hexagon coincidence.

Ordinary Betti numbers of the associahedron cannot measure this gap: the
polytope is contractible and its boundary is a sphere.  Any family conjecture
must instead use the comparison-gap package, a declared cellular resolution,
graded `Tor`, or a Stanley--Reisner/face-ring construction.

## 5. Dependency graph and resource boundary

The planned stages are:

```text
Work 68  correction/source/contract gate
   |-------------------------|------------------|------------------|
   v                         v                  v                  v
Work 69                 Work 72            Work 74            Work 75
exact gap               rewrite/Squier     sharing/EF/PIT      Phi fibers
   |                         |                                      |
   v                         v                                      v
Work 70                 Work 73                                Work 76
adjacent polygons       topology/FI                           rank-two bridge
   |
   v
Work 71
cluster/tropical/moduli

Work 68 -----------------------------------------------> Work 77
                                                        matroid/Hodge

Works 69--77 ------------------------------------------> Work 78
                                                        capstone
```

Each rescue lane receives one Work.  It may earn a narrowly specified
follow-up inside its own Work only when the first exact screen succeeds and
the added computation remains within the frozen bounds below.  It may not
spawn an unbounded subcampaign before Work 78.

## 6. Work 68--78 implementation scopes

### Work 68 — terminology, source, and comparison-contract gate

Purpose: prevent the proposed synthesis from entering the theory with
reversed f-vectors, shifted moduli indices, or full/positive fan confusion.

Required implementation:

- add a typed object dictionary covering:
  - convex-hexagon triangulations and flips;
  - the GKZ secondary polytope and its normal/secondary fan;
  - the type-`A3` cluster complex and exchange graph;
  - positive tropical `Gr(2,6)`;
  - full tropical `Gr(2,6)` and its labeled-tree cones;
  - the full Groebner fan as a distinct ambient fan;
  - one associahedral chamber of `Mbar_(0,6)(R)`;
  - `M_(0,4)` and the represented Work-65 quotient;
- encode object dimension, face counts, index convention, and allowed kind
  of equivalence;
- import and pin primary-source statements, including exact theorem/page or
  proposition references where practical;
- add fail-closed checks rejecting:
  - `(9,21,14)` as a standard `(f0,f1,f2)` vector;
  - six total facets;
  - `Mbar_(0,5)` as the hexagon associahedron;
  - full tropical `Gr(2,6)` as a 14-cone fan;
  - Work-65 `M_(0,4)` as a four-punctured-surface local-system moduli space;
- freeze the eleven Work-68--78 ledger records without changing their
  planned status.

Artifacts:

- `apoly/detour_dictionary.py`;
- `experiments/exp83_detour_contracts.py`;
- `work-68.md`;
- `detour-1-coverage.md` and ledger additions.

Exit: a machine-readable corrected dictionary and source manifest.  This Work
proves no new isomorphism beyond replayed finite combinatorial maps.

### Work 69 — exact associahedral comparison-gap package

Purpose: turn the strongest surviving observation into a reusable invariant.

Required implementation:

- rebuild the 14 triangulations, 21 flips, nine facets, cellular boundary
  matrices, and orientations independently of stored Work-53/55 matrices;
- construct explicit basis-change certificates between:
  - facet boundaries and a fundamental cycle basis;
  - graph cycles and raw occurrence syzygies;
  - graph cycles and six-generator syzygies;
  - graph cycles and the minimal syzygy;
- compute Smith normal forms, saturation, kernels, cokernels, and torsion;
- keep the raw/compressed/minimal gradings distinct;
- determine precisely which maps extend to chain maps and compute mapping-cone
  homology only for those maps;
- verify relabelling covariance under the dihedral action when the label
  specialization permits it, and record the stabilizer otherwise;
- formalize the integer boundary-rank and zero-minimal-image statements in
  Lean if the matrices remain small enough for the existing certificate
  pattern; otherwise produce replayable exact certificates and document the
  trust boundary.

Artifacts:

- `apoly/associahedral_gap.py`;
- `experiments/exp84_associahedral_gap.py`;
- optional `env-lean/EnvLean/AssociahedralGap.lean`;
- `work-69.md`.

Positive exit: the comparison-gap package is an exact invariant of the named
oriented, labelled presentation up to the declared relabellings.

Negative exit: any prior rank depends on an undocumented basis, grading, or
orientation; the smallest exact discrepancy is retained and the affected old
wording is corrected.

Nonclaim: this does not yet classify `Gr(2,n)`, all polygon evaluations, or
polygraphic coherence.

### Work 70 — adjacent-polygon generalization and falsification

Purpose: decide whether the hexagon gap licenses a family question.

Required research sequence:

1. Extract the actual ingredients of the Work-40/53 defect construction and
   identify which are canonical for an `n`-gon and which depend on
   `[1,a,b,1,1,1]`.
2. Propose at most three uniform variants:
   - the direct inherited face-label evaluation;
   - a universal triangle-variable evaluation;
   - a cyclic two-parameter specialization compatible with forgetting or
     adding a boundary label.
3. For each well-typed variant, exhaust exactly the pentagon, hexagon, and
   heptagon cases (`n=5,6,7`).
4. Construct cellular-to-defect comparison maps, not merely face counts, and
   compute the comparison-gap package.
5. Reject variants whose result changes under an undeclared choice of fan,
   root triangulation, representative, or variable identification.

Resource cap: no polygon beyond `n=7`, no modular Gröbner computation whose
exact reconstruction is not replayed, and no family theorem inferred from
three values.

Artifacts:

- `apoly/polygon_gap.py`;
- `experiments/exp85_polygon_gap.py`;
- `work-70.md`.

Positive exit: one canonical uniform construction with exact `n=5,6,7`
profiles and a sharply stated conjecture whose terms are all defined.

Negative exit: a proof or exact counterexample showing that the Work-53 map is
specialization-dependent or has no natural adjacent-`n` extension.  This is a
complete and useful outcome.

### Work 71 — cluster, tropical, Groebner, and moduli-space repair

Purpose: give the attractive external identifications their strongest correct
form and look for an honest bridge to Work 65.

Required implementation and research:

- construct explicit combinatorial bijections among:
  - hexagon triangulations;
  - type-`A3` clusters;
  - maximal cones of the positive tropical `Gr(2,6)` fan;
- enumerate the 105 labeled trivalent-tree types underlying the maximal cones
  of full tropical `Gr(2,6)` and isolate the 14 cyclic planar types;
- for representative weights, compute or replay exact Pluecker initial forms
  and distinguish positive tropical cones from all initial ideals of the full
  Groebner fan;
- encode the face-poset equivalence between a closed positive chamber of
  `Mbar_(0,6)(R)` and the hexagon associahedron, without calling the whole
  real moduli space one polytope;
- attempt the modified viable bridge to Work 65: construct the forgetful maps
  `Mbar_(0,6) -> Mbar_(0,4)` obtained by retaining four markings, express their
  cross ratios on a fixed chart, and compute how the chosen associahedral
  chamber and its boundary strata map;
- state Kapranov's Chow-quotient theorem as an imported theorem and never as
  an implementation result;
- test whether any forgetful map intertwines a Work-55 filtration or defect
  potential with a Work-65 monodromy datum.  A dimension/index obstruction is
  an acceptable final result.

Artifacts:

- `apoly/cluster_moduli_bridge.py`;
- `experiments/exp86_cluster_moduli.py`;
- `work-71.md`.

Positive exit: explicit finite bijections plus at least one nonconstant,
well-typed forgetful comparison to the cross-ratio line.

Negative exit: the only commonality is the imported associahedral chamber
combinatorics; no project invariant is intertwined.  The failed square and
its exact obstruction remain the result.

Nonclaim: no equality of the full Groebner fan with the associahedron and no
identification of `M_(0,4)` with a Fock--Goncharov surface moduli space.

### Work 72 — rewriting modulo equations and the missing-square class

Purpose: test the strongest corrected form of the endpoint-versus-coherence
advice.

Required implementation and research:

- reconstruct the Work-52 narrow four-rule object with strict rewrite edges,
  equation edges, critical branchings, and every currently available square;
- build the finite bounded double-complex/Squier data at the smallest bound
  containing the selected `x+0`/commutativity cycle;
- compute integral `H1`, a fundamental group presentation where feasible,
  and the effect of adjoining the missing rewrite/equation square;
- determine whether the selected cycle is:
  - already null-homotopic by other squares;
  - nonzero only in abelianized `H1`;
  - a genuine nontrivial `pi1` element in the bounded complex; or
  - merely absent from the current theorem input without defining a class;
- attempt one honest repair of `E`, `Gamma`, and `S(E)`, using a separately
  declared terminating presentation or a coherent-rewriting-modulo theorem.
  A sorting function is not accepted as an oriented equation presentation
  unless its proof paths and coherence cells are supplied;
- retain the distinction between a bounded coherent completion and finite
  derivation type of the unrestricted presentation.

Artifacts:

- `apoly/coherence_modulo.py`;
- `experiments/exp87_coherence_modulo.py`;
- optional Lean certificates extending, not weakening,
  `EnvLean.ACCompletion`;
- `work-72.md`.

Positive exit: an explicit bounded coherence class or a verified coherent
repair for the narrow presentation.

Negative exit: an exact proof that the candidate is not a surviving class, or
that the attempted finite orientation necessarily reproduces the checked
two-cycle.  Work 52 remains a hypothesis obstruction rather than a `pi1`
theorem.

### Work 73 — cellular topology, one-cell deletion, and FI viability

Purpose: give the punctured-ball, higher-coherence, and representation-
stability suggestions a fair but topology-aware test.

Required implementation and research:

- for all three Work-50 bounded complexes, compute:
  - complete cellular chain data and Euler characteristics;
  - local links or combinatorial substitutes at every cell;
  - regularity, purity, pseudomanifold, and boundary-incidence screens;
  - integral local homology where the incidence data supports it;
  - discrete-Morse or simple-homotopy reductions when certifiable;
- repeat these checks after every single attached 3-cell deletion, not only
  the stable-key-first deletion;
- permit the wording "has the homology of a punctured 3-ball" only with all
  homology groups displayed; reserve "punctured 3-ball" and "fundamental
  boundary class" for a proved regular manifold/pair statement;
- inspect the Work-49/50 tower for actual actions of symmetric groups and
  maps induced by injections of occurrence-label sets;
- attempt to define an FI-module or a clearly named weaker functor.  Check
  identities and composition on all currently available inclusions;
- if a functor exists, compute exact small character/rank data and state only
  finite evidence.  Three ranks `21,236,339` alone are not stability;
- if no functor exists, return the smallest failed naturality square.

Resource cap: the three existing bounds plus at most one smaller symmetry
control; no extrapolated stable range and no fourth-dimensional cell search
unless a nonzero `ker(d3)` is first found.

Artifacts:

- `apoly/cellular_topology.py`;
- `apoly/rewrite_functoriality.py`;
- `experiments/exp88_cellular_fi.py`;
- `work-73.md`.

### Work 74 — sharing, extended formulations, and the PIT shadow

Purpose: replace the numerical `2n-1` versus `2n` resemblance with explicit
reductions or reject it.

Required implementation and research:

- formalize the recursive Newton operations for subtraction-free circuits:
  product gives Minkowski sum and addition gives convex hull of supports;
- construct explicit extended formulations for these two operations, with
  every auxiliary variable and inequality counted under one fixed convention;
- apply the construction to `p_n=product_i(1+x_i)` and compare:
  - literal support/vertex count `2^n`;
  - shared-DAG operation and reachable-node counts;
  - the direct `2n`-facet cube formulation;
  - the recursively constructed formulation;
- import the exact lower bound `xc([0,1]^n)=2n` through its slack/nonnegative-
  rank proof, not through the false assertion that projected facets must map
  to facets;
- determine whether the project circuit produces an EF with a general size
  bound.  Record additive constants and leaf/copy conventions explicitly;
- define a succinct arithmetic-circuit input syntax and separate three
  decision problems:
  - circuit polynomial identity;
  - equality in the scalar semantic-kernel quotient;
  - connectivity under a declared geometric move family;
- prove the trivial syntactic reduction to PIT where the syntax really is an
  arithmetic circuit.  State geometric connectivity hardness only
  conditionally on a proved completeness-preserving encoding;
- search for that encoding in the smallest nontrivial circuit examples and
  return a typed obstruction if copying, subtraction, constants, or geometry
  prevents it.

Artifacts:

- `apoly/circuit_polyhedra.py`;
- `experiments/exp89_sharing_ef_pit.py`;
- optional Lean arithmetic-count certificates;
- `work-74.md`.

Positive exit: a theorem relating a declared monotone circuit measure to an
explicit EF construction, plus a precise PIT reduction at the scalar syntax.

Negative exit: the cube equality remains an external theorem and the
`2n-1/2n` proximity is only a convention-dependent coincidence; the failed
general construction is retained.

### Work 75 — fibers of `Phi`, boundary moduli, and spatial-refinement screen

Purpose: test whether the three proposed "fiber" phenomena live in one
category or only share a slogan.

Required implementation and research:

- define separately:
  - the finite Work-59 groupoid `M0`;
  - the relevant Work-65 realization/action groupoid at fixed scalar `Phi`;
  - the solution groupoid or scheme supplied by the fixed Work-58 boundary
    ansatz;
- construct any forgetful functors to a common scalar fiber and verify every
  object/morphism law;
- compute nerves, connected components, low integral homology, stabilizers,
  and local-system data for the finite or finitely presented portions;
- determine exactly where the three Work-59 separators live: they remain
  cross-component unless a larger explicit move category connects them;
- enlarge the Work-58 regular-simple boundary ansatz by one controlled degree
  of freedom: either independent simple-object boundary weights, one
  additional module object, or one nonregular boundary vector, chosen before
  solving.  Test whether formal independent `a,b` survive gluing;
- distinguish an isolated solution, a nonreduced scheme point, a finite
  arithmetic/Galois orbit, and categorical rigidity;
- perform a spatial-refinement viability screen.  Inventory the extra data
  required by a framed-flow-category or Burnside-category construction and
  compare it with what Work 59 actually stores;
- build a spectrum only if all attaching/framing/functorial data are
  explicitly supplied for a smallest fixture.  An Eilenberg--Mac Lane
  realization of a chain complex is a control, not the claimed new invariant;
- if no such data exist, record the minimal missing structure rather than
  announcing a `Phi`-spectrum.

Artifacts:

- `apoly/phi_fiber_types.py`;
- `apoly/boundary_moduli.py`;
- `experiments/exp90_phi_fibers.py`;
- `work-75.md`.

Positive exit: one well-typed common fiber construction with a new computed
homotopy or moduli invariant, or a richer boundary certificate retaining
formal variables.

Negative exit: a theorem that the three current constructions have no common
comparison category at their declared scopes, plus an exact inventory of the
data required for a future spatial refinement.

### Work 76 — rank-two hypergeometric, KZ, quantum, and cluster rescue

Purpose: test modified, dimensionally correct bridges behind the proposed
rank-two constellation.

This Work has three capped subtracks.

#### A. Legendre/hypergeometric bridge

- derive the Picard--Fuchs equation for the Work-65 Legendre family or import
  it with an exact symbolic verification;
- compute local monodromy matrices around `0`, `1`, and `infinity` in a
  declared integral basis;
- compare their conjugacy classes and projectivizations with the Work-65
  braid matrices;
- call this a Gauss--Manin/hypergeometric realization only if an explicit
  intertwiner is produced.

#### B. associator/KZ screen

- compare gauge-invariant eigenvalues, twists, quantum dimensions, and
  pentagon/hexagon data of the four fixed Work-56/57 packages with the
  corresponding smallest quantum-group/minimal-model data from primary
  sources;
- attempt one explicit gauge equivalence for Fibonacci and its Yang--Lee
  Galois conjugate;
- do not claim an Etingof--Kazhdan or Schechtman--Varchenko correspondence
  without a constructed connection, conformal-block space, and monodromy
  functor.

#### C. quantum-plane/cluster repair

- compute a bounded relative Hochschild complex over the parameter base and
  Fitting/base-change data that precisely locates the observed rank jumps;
- retain the nonzero first-order `HH^2` class and the zero `HH^3` obstruction;
- verify that `{x,y}=xy` is log-canonical Poisson data;
- compare it with one declared rank-two cluster torus chart only through an
  explicit coordinate and Poisson map.  Work-65 `M_(0,4)` is not silently
  replaced by a surface-local-system cluster variety.

Resource cap: the existing four rank-two packages, the Legendre family, the
existing Hochschild degree box plus one justified enlargement, and one
cluster chart.  No general quantization or associator theorem.

Artifacts:

- `apoly/rank2_bridge.py`;
- `experiments/exp91_rank2_bridge.py`;
- `work-76.md`.

Each subtrack exits independently as `computed`, `finite evidence`,
`counterexample`, or `rejected`; success in one does not validate the others.

### Work 77 — matroid, reciprocal-plane, and Hodge/rigidity rescue

Purpose: determine how much of the proposed matroid-Hodge constellation is
visible beyond the one represented `U_(2,4)` fixture.

Required implementation and research:

- separate general imported theorems about Orlik--Terao ideals and reciprocal
  planes from what the project recomputes;
- enumerate a small exact panel of represented rank-two configurations,
  including:
  - the existing non-unimodular `U_(2,4)` representation;
  - at least one other rational `U_(2,4)` representation;
  - a represented rank-two matroid with a parallel pair;
  - generic rational `U_(2,5)` examples;
- compute circuit coefficients, saturated circuit ideals, eliminated
  reciprocal closures, NBC complexes, Hilbert series, minimal free
  resolutions, and coefficient-sensitive syzygies;
- test which outputs depend only on the matroid and which depend on the
  representation;
- construct the smallest meaningful Artinian reduction or Chow-ring model
  for which log-concavity, Poincare duality, or a Lefschetz matrix can be
  checked exactly;
- label these checks as finite instances of imported Hodge-type theorems, not
  a new proof of the general theorem;
- define one incidence-rigidity matrix suggested by the defect syzygies and
  test whether its kernel/cokernel predicts the missing Koszul direction.
  Reject the proposal if no natural map to the Work-69 comparison exists.

Resource cap: rank two on at most five elements, exact rational
representations, and homological degrees required by those ideals only.

Artifacts:

- `apoly/matroid_hodge_bridge.py`;
- `experiments/exp92_matroid_hodge.py`;
- `work-77.md`.

Positive exit: a representation-independent small classification or an
explicit rigidity-to-syzygy comparison map.

Negative exit: exact examples showing that the suggested invariant changes
with representation or has no map to the associahedral gap.  The one-fixture
Work-53 theorem remains intact.

### Work 78 — detour integration, classification, and independent capstone

Purpose: prevent a collection of screens from being reported as one grand
unification.

Required integration:

- rerun Works 40, 49, 50, 52, 53, 55, 56--59, and 64--67 regression gates;
- rerun all `exp83`--`exp92` gates from a clean external cache;
- classify every proposed bridge as exactly one of:
  - proved isomorphism/equivalence;
  - computed explicit map with invariant;
  - finite evidence supporting a named conjecture;
  - conditional bridge with a named missing hypothesis;
  - exact obstruction/counterexample;
  - rejected type or index mismatch;
- construct a dependency graph containing only actual maps.  Dashed analogy
  edges may be displayed separately but cannot participate in theorem
  composition;
- integrate the associahedral comparison gap into `theory-1.md` only at the
  strength earned by Works 69--71;
- add a clearly labelled research-outlook paragraph for every rescued but
  unproved direction;
- update `theorem-ledger.json`, `detour-1-coverage.md`, and any affected
  Audit-3 nonclaim without rewriting historical evidence;
- require exact parity among planned records, coverage rows, work logs,
  experiment gates, and artifact manifests;
- obtain an independent final audit that attempts to falsify each surviving
  cross-lane map and checks that negative stages are reported as results.

Artifacts:

- `apoly/detour_capstone.py`;
- `experiments/exp93_detour_capstone.py`;
- `work-78.md`;
- final updates to `theory-1.md`, `theorem-ledger.json`, and
  `detour-1-coverage.md`.

Exit: all eleven stages are complete and independently reviewed, every
surviving statement has an explicit map or imported theorem boundary, and no
failed rescue lane remains disguised as an expected identification.

## 7. Review matrix

| Work | principal independent check | mandatory adversarial control |
|---:|---|---|
| 68 | source/index audit against primary papers | inject reversed f-vector and full/positive fan confusion |
| 69 | independent matrix reconstruction and CAS module kernels | reverse orientations and change cycle bases |
| 70 | second implementation of polygon enumeration | alter label specialization and root triangulation |
| 71 | independent tree/triangulation enumeration and exact initial forms | include a nonplanar tree cone and a wrong moduli index |
| 72 | independent cell-boundary and group-presentation computation | omit/add the selected square and compare `H1/pi1` claims |
| 73 | local-link/homology replay and functor-law audit | malformed cell incidence and failed injection square |
| 74 | independent EF inequality count and symbolic circuit identity | change leaf/copy/constant cost conventions |
| 75 | independent nerve/moduli solve | forge a chain complex without framing data |
| 76 | independent monodromy conjugacy and Hochschild/base-change replay | substitute a nonzero `HH3` class or rank-one local system |
| 77 | independent CAS saturation/resolution and matroid-rank replay | change representation while preserving the abstract matroid |
| 78 | full manifest/ledger parity and theorem-language audit | delete one negative result or promote one screen |

Reviewers must remain read-only until they return findings.  Repairs are made
by the implementing agent and rerun through the reviewer.  A stage is not
complete merely because its primary experiment passes.

## 8. Sources to pin during Work 68

The source manifest should prefer primary papers and exact published theorem
statements.  The initial set is:

- Billera--Filliman--Sturmfels, *Constructions and complexity of secondary
  polytopes*;
- Fomin--Zelevinsky, *Y-systems and generalized associahedra* and *Cluster
  algebras II: Finite type classification*;
- Speyer--Sturmfels, *The Tropical Grassmannian*;
- Speyer--Williams, *The tropical totally positive Grassmannian*;
- Kapranov, *Chow quotients of Grassmannians I*;
- Devadoss, *Tessellations of moduli spaces and the mosaic operad*;
- Squier--Otto--Kobayashi, *A finiteness condition for rewriting systems*;
- Dupont--Malbos, *Coherent confluence modulo relations and double
  groupoids*;
- Fiorini--Kaibel--Pashkovich--Theis, *Combinatorial bounds on nonnegative
  rank and extended formulations*;
- Lipshitz--Sarkar, *A Khovanov stable homotopy type*;
- the primary Orlik--Terao/reciprocal-plane and matroid-Hodge sources selected
  in Work 77.

Pinning a source records what the source proves; it does not import a bridge
to a project object unless the hypotheses and comparison map are checked.

## 9. Detour-wide nonclaims

Even a completely successful Detour 1 does not by itself prove:

- that one associahedron organizes every lane of `theory-1.md`;
- that the full Groebner fan of `Gr(2,6)` is the hexagon associahedron;
- that ordinary associahedral Betti numbers measure Pluecker syzygies;
- that Work-50 cells form a ball or an FI-stable tower;
- that Work 52 already contains a nontrivial Squier `pi1` class;
- that shared arithmetic DAG size equals extension complexity;
- that unrestricted geometric fiber connectivity is PIT-complete;
- that the finite Work-59 complex admits a Lipshitz--Sarkar refinement;
- that the four fixed rank-two packages arise from one constructed KZ
  monodromy functor;
- that the quantum-plane deformation has a nonzero `HH3` obstruction;
- that one represented reciprocal plane establishes a general matroid-Hodge
  or rigidity theorem;
- or that the global geometric-kernel completeness hypothesis of Work 67 has
  been discharged.

## 10. Campaign completion criteria

Detour 1 is complete only when:

1. Work 68--78 and `exp83`--`exp93` exist and pass;
2. every stage has an independent review disposition;
3. the original Work-1--67 regression surface still passes;
4. every source/target object and comparison map is machine-readable;
5. every negative or rejected lane remains visible in the coverage map;
6. mapping-cone language is used only for genuine chain maps;
7. full/positive tropical and whole-space/chamber distinctions are enforced;
8. the first-order `HH2` and zero-obstruction `HH3` statements remain
   separate;
9. the final theory synthesis distinguishes theorem edges from analogy edges;
10. Work 78 returns control to the post-detour campaign below.

## 11. Recommended scope to resume after Detour 1

Return to the **global geometric-kernel and coherent-completeness campaign**.
Its primary object is a declared typed geometric arithmetic syntax with move
family `M`, evaluator `Phi`, and the unresolved implication

```text
Phi(S) = Phi(T)  ==>  S ~_M T
```

for every typed pair in the quantified class, allowing arbitrary necessary
intermediate size.  The resumed campaign should pursue, in dependency order:

1. a precise unrestricted move presentation and proof-producing carrier
   recognizer;
2. either finite generation of the geometric kernel or an explicit family
   disproving it;
3. endpoint connectivity with certified path-size/intermediate-size bounds,
   or lower-bound obstructions;
4. coherent completion modulo the declared equations and a genuine FDT
   theorem or counterexample for the resulting presentation;
5. integration with the conditional geometric `UAPoly` statement, closing
   geometric semantic injectivity only if the full kernel hypothesis is
   actually discharged.

The detour's surviving comparison gaps, coherence classes, monodromy data,
and circuit/EF bounds should be used as diagnostics and lower-bound tools in
that campaign.  They should not replace its central completeness quantifier.
After Work 78, no further transversal detour is recommended before returning
to this scope.

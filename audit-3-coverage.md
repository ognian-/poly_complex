# Audit 3 implementation and theorem ledger

Date opened: 2026-08-14

This is the live coverage ledger for Work 47 through Work 67.  It continues
the theorem boundary established by `audit-2-coverage.md`: historical records
remain present, while Audit 3 adds stable identifiers before implementation so
that a bounded or scoped result cannot silently close a broader question.

Status values are `corrected`, `proved`, `computed`, `counterexample`,
`planned`, or `deferred`.  A Work is complete only when its mathematical
object, hypotheses, evidence kind, reproducible artifact, negative controls,
and independent review are all recorded.

## Evidence vocabulary

| label | meaning |
|---|---|
| proved | a mathematical derivation or checked formal proof covers the stated scope |
| computed | an exhaustive exact computation covers a named finite object |
| finite evidence | a bounded search or sample; never a universal conclusion |
| conditional | a proved implication whose hypotheses remain separate obligations |
| counterexample | a deterministic witness refutes a statement |
| definition | an exact API or semantic contract, not a theorem of completeness |
| screen | necessary tests that do not constitute recognition |

## Machine-record parity

Every stable identifier in `theorem-ledger.json` appears exactly once below.
`exp54` validates identifier equality, machine status, Markdown disposition,
artifact existence, and evidence/artifact parity.  `exp62` additionally freezes
the Audit 3 records and Work-47 contract boundaries.

| stable identifier | machine status | Markdown disposition | human coverage row |
|---|---|---|---|
| `scalar.signature-completeness` | `proved` | `proved` | signed coefficient signature |
| `rewrite.rule-soundness` | `proved` | `proved` | rewrite soundness |
| `rewrite.pi0-confluence` | `conditional` | `corrected` | conditional full-system confluence |
| `rewrite.fdt` | `open` | `planned` | full-system finite derivation type |
| `rewrite.unrestricted-cycle-fillers` | `presentation_only` | `corrected` | oversized equal-boundary fillers |
| `rewrite.ambient-simplex-tower` | `retracted` | `corrected` | retracted ambient tower |
| `rewrite.equal-boundary-dedup` | `refuted` | `counterexample` | equal-boundary disk counterexample |
| `carrier.ball-predicate` | `screen` | `corrected` | homology-ball screen |
| `carrier.sphere-predicate` | `screen` | `corrected` | homology-sphere screen |
| `incidence.orlik-solomon-betti` | `computed` | `computed` | corrected NBC/OS data |
| `ball-search.seed-component` | `finite_evidence` | `corrected` | one-seed bounded search |
| `semantics.edgewise` | `definition` | `corrected` | edgewise arithmetic validity |
| `semantics.quotient` | `definition` | `corrected` | quotient validity |
| `semantics.balanced-debt` | `definition` | `corrected` | balanced-debt path validity |
| `braid.fixed-arity` | `computed` | `computed` | fixed-arity braid normal form |
| `braid.arity-reindex` | `refuted` | `counterexample` | invalid arity reindexing |
| `stellar.degree-three-ansatz` | `computed` | `computed` | historical bounded stellar solve |
| `pentagon.restricted-scheme` | `computed` | `computed` | restricted nonreduced scheme |
| `associator.two-fixed-rules` | `computed` | `computed` | two fixed associator systems |
| `sixj.historical-projection` | `retracted` | `corrected` | retracted raw-F projection |
| `categorification.catphi` | `presentation_only` | `corrected` | zero-differential presentation table |
| `valuation.face-local-universality` | `proved` | `proved` | universal signed-face valuation |
| `defect.graph-cochain-exactness` | `proved` | `proved` | exact defect cochain |
| `defect.hexagon-quotient` | `computed` | `computed` | selected scalar defect quotient |
| `incidence.orlik-terao-reciprocal` | `computed` | `computed` | represented reciprocal algebra |
| `toric.signed-unit-markov-graver` | `proved` | `proved` | signed-unit Markov/Graver theorem |
| `debt.hexagon-minimax` | `computed` | `computed` | exact debt barrier |
| `stellar.all-degree-coboundary` | `proved` | `proved` | all-degree stellar classification |
| `stellar.closed-boundary-no-go` | `proved` | `proved` | closed-boundary Stokes no-go |
| `boundary.rank-two-special-frobenius` | `proved` | `proved` | normalized rank-two trace system |
| `pentagon.local-artin-scheme` | `computed` | `computed` | restricted local Artin decomposition |
| `pentagon.normalized-one-four-cut` | `computed` | `computed` | normalized Pachner cut |
| `statesum.ideal-nilpotent-separator` | `computed` | `computed` | ideal square-zero separator |
| `statesum.restricted-induced-classification` | `proved` | `proved` | four induced functions |
| `sixj.fibonacci-spherical-projection` | `proved` | `proved` | weighted spherical tensor |
| `dw.z2-branched-cocycles` | `proved` | `proved` | pointed branched theories |
| `statesum.rank-two-induced-panel` | `computed` | `computed` | rank-two manifold panel |
| `boundary.phi-tv-pairing` | `open` | `planned` | natural boundary pairing family |
| `rewrite.finite-occurrence-fiber` | `computed` | `computed` | finite occurrence fiber |
| `rewrite.finite-polygraphic-invariants` | `computed` | `computed` | finite exact rewrite invariants |
| `rewrite.finite-normal-section` | `computed` | `computed` | finite normal section |
| `braid.colored-action-groupoid` | `proved` | `proved` | colored action groupoid |
| `braid.groupoid-phi-refinement` | `proved` | `proved` | groupoid refinement of Phi |
| `category.typed-braided-prop-fragment` | `proved` | `proved` | typed nonunital fragment |
| `link.reduced-burau-alexander` | `computed` | `computed` | Alexander/Markov panel |
| `categorification.coefficientwise-cancellation` | `proved` | `proved` | coefficient cancellation complex |
| `categorification.elementary-chain-equivalences` | `proved` | `proved` | elementary homotopy equivalences |
| `carrier.local-link-certificates` | `proved` | `proved` | exact local links |
| `carrier.certified-pachner-history` | `computed` | `computed` | replayed construction histories |
| `carrier.poincare-a5-separator` | `computed` | `computed` | finite-gauge separator |
| `carrier.global-recognition` | `proved` | `proved` | total advertised-class recognition relative to Regina and PL capping |
| `macro.literal-endpoint-replay` | `proved` | `proved` | reversible endpoint-exact macro paths |
| `newton.exact-affine-hull` | `proved` | `proved` | fail-closed exact hull contract |
| `rewrite.unrestricted-evaluation-connectivity` | `open` | `planned` | unrestricted evaluation fibers |
| `rewrite.persistent-higher-cells` | `computed` | `computed` | stable bounded tower and natural 3-cells |
| `rewrite.four-rule-ac-convergence` | `open` | `planned` | scoped AC convergence |
| `rewrite.four-rule-fdt` | `open` | `planned` | scoped coherent completion |
| `defect.hexagon-syzygies` | `computed` | `computed` | selected occurrence/compressed/minimal resolutions |
| `incidence.orlik-terao-closure` | `computed` | `computed` | saturated represented OT closure |
| `toric.geometric-lifts` | `computed` | `computed` | bounded geometric Graver-lift classification |
| `polytope.hexagon-persistence` | `computed` | `computed` | selected exact polytope and persistence invariants |
| `category.unital-lawvere` | `proved` | `proved` | unital semantic-kernel quotient |
| `category.rank-two-ribbon-fixed` | `computed` | `computed` | fixed-associator ribbon gauge orbits |
| `category.rank-two-ribbon-modular` | `computed` | `computed` | fixed-rule ribbon/modular package |
| `categorification.filtered-geometric` | `computed` | `computed` | objectwise filtered functor on the finite category M0 |
| `deformation.quantum-plane-hochschild` | `computed` | `computed` | fixed regular-bimodule quantum-plane deformation |
| `realization.u24-pgl-monodromy` | `computed` | `computed` | represented realization monodromy |
| `complexity.minimal-geometry-circuit` | `computed` | `computed` | flat-face/DAG separation and frozen finite panel |
| `category.uapoly-universality` | `conditional` | `corrected` | scoped categorical capstone with conditional geometric kernel |
| `ball-search.bounded-universe-classification` | `computed` | `computed` | independent bounded ball census and move classification |

## Live headline theorem ledger

The completed campaign proves or computes only the scoped records above.
Unrestricted evaluation-fibre connectivity, the proof-level four-rule
rewrite/equation bridge and coherent completion, and a formal boundary
pairing outside the regular-simple ansatz remain open.  The categorical
capstone is unconditional on its scalar semantic-kernel quotient and fixed
extension data, but geometric semantic injectivity remains conditional on a
separate global completeness hypothesis.

## Work 47 theorem boundary

Work 47 repairs two public contracts and the trusted declaration inventory.

The macroface theorem concerns finite valid weighted semantic-face
presentations and the explicitly declared endpoint equality/equivalence.
Supported scalar/text labels and finite tuple/list composites are
canonicalized recursively to immutable decorations; unsupported custom
mutable label objects are rejected.  Its path consists of typed certificates
that replay forward and backward, retain all discarded face data, preserve the
exact polynomial at every state, and reach the requested endpoint.  It does
not imply connectivity of geometric 3-ball carriers or of any stricter move
category.

The Newton theorem is relative to the explicitly named exact Sage backend.  It
defines a finite lattice hull through an exact rational
polyhedron backend.  It reports ambient and affine dimensions separately,
uses the documented empty/point conventions, and fails closed if the exact
backend is unavailable.  The proof reduces the public result to exact rational
polyhedral construction and verified integral output; it is not a theorem
about numerical Qhull or arbitrary polyhedral software.

The former Lean declarations with propositions `True` have no theorem status.
Compatibility markers, if retained, inhabit data types rather than
`Prop`; the live theorem inventory and `exp54` reject the vacuous axiom/theorem
spellings.

## Audit 3 stage gates

| Work | required artifact | review gate | status |
|---:|---|---|---|
| 47 | exact contracts, trust cleanup, stable ledger, `exp62` | macro/Newton/Lean/ledger adversarial review | complete and independently reviewed |
| 48 | unital Lawvere semantics, `exp63` | arity and semantic-kernel review | complete and independently reviewed |
| 49 | persistent rewrite tower, `exp64` | occurrence-stability review | complete and independently reviewed |
| 50 | natural rewrite 3-cells, `exp65` | higher-cell witness review | complete and independently reviewed |
| 51 | four-rule AC termination, `exp66` | order/countercycle review | complete and independently reviewed |
| 52 | scoped AC completion/FDT, `exp67` | critical-unifier/formal review | complete and independently reviewed |
| 53 | defect and OT resolutions, `exp68` | independent CAS review | complete and independently reviewed |
| 54 | geometric lifts, `exp69` | exact carrier replay review | complete and independently reviewed |
| 55 | exact polytopes/persistence, `exp70` | independent polyhedral review | complete and independently reviewed |
| 56 | fixed rank-two ribbon gauge, `exp71` | convention/gauge review | complete and independently reviewed |
| 57 | modular/tube/surgery data, `exp72` | modular-normalization review | complete and independently reviewed |
| 58 | boundary pairing, `exp73` | module/boundary gluing review | complete and independently reviewed |
| 59 | filtered categorification, `exp74` | objectwise chain-map review | complete and independently reviewed |
| 60 | recognition trust gate, `exp75` | backend/certificate review | complete and independently reviewed |
| 61 | total recognition integration, `exp76` | completeness/capping review | complete and independently reviewed |
| 62 | independent ball census, `exp77` | enumeration review | complete and independently reviewed |
| 63 | bounded ball kernel, `exp78` | induced-versus-exit review | complete and independently reviewed |
| 64 | Hochschild deformation, `exp79` | resolution/specialization review | complete and independently reviewed |
| 65 | realization monodromy, `exp80` | quotient/braid review | complete and independently reviewed |
| 66 | minimal geometry/circuit bounds, `exp81` | lower-bound/Pareto review | complete and independently reviewed |
| 67 | UAPoly integration, `exp82` | all-ledger completion audit | complete and independently reviewed |

## Global records deliberately retained

The scoped four-rule stages do not close the broader rewrite convergence or
finite-derivation-type questions.  The finite tower does not establish
unrestricted evaluation connectivity.  The bounded ball census cannot close
ball-preserving completeness, finite generation, or polynomial path bounds.
One fixed rank-two package is not a classification of all rank-two based
rings.  One realization quotient is not a general realization-space
algorithm.  The capstone is universal only for the exact presentations that
the campaign actually proves.

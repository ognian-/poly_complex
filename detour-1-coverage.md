# Detour 1 implementation and cumulative theorem ledger

Date opened: 2026-08-14

This is the cumulative live human parity surface after Audit 3.  The exact
70-record historical snapshot remains in `audit-3-coverage.md`; the eleven
Detour-1 records below are disjoint additions.  A planned Detour record does
not change the status of any Work-1--67 theorem.

## Evidence vocabulary

| label | meaning |
|---|---|
| proved | a derivation or checked formal proof covers the stated scope |
| computed | an exhaustive exact computation covers one named finite object |
| finite evidence | a bounded panel, never a universal conclusion |
| conditional | a proved implication retains named open hypotheses |
| counterexample | a deterministic exact witness refutes a statement |
| definition | an exact typed contract, not a completeness theorem |
| screen | a necessary compatibility test only |
| planned | the stable record exists but its implementation gate is open |

## Machine-record parity

Every stable identifier in `theorem-ledger.json` appears exactly once below.
Work 68 validates machine status, Markdown disposition, artifact existence,
and the exact partition into 70 historical plus eleven Detour identifiers.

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
| `detour.object-source-dictionary` | `definition` | `corrected` | typed object/source/relation contract and historical-ledger migration |
| `defect.associahedral-comparison-gap` | `computed` | `computed` | exact labelled cellular-to-defect comparison and zero minimal image |
| `defect.polygon-family-gap` | `computed` | `computed` | exact `n=5,6,7` panels and 72 site-labelled chosen-ear maps |
| `geometry.cluster-tropical-moduli-bridge` | `computed` | `computed` | positive finite bijections, 105/14 split, and fifteen retain-four maps |
| `rewrite.missing-square-coherence` | `computed` | `computed` | primitive bounded square class and one-cell repair |
| `rewrite.cellular-fi-functoriality` | `computed` | `computed` | nonmanifold deletion census and finite bound-poset functor |
| `complexity.shared-dag-ef-pit` | `conditional` | `corrected` | exact Newton/EF/PIT maps; geometric-connectivity transfer conditional |
| `categorification.phi-fiber-refinement` | `computed` | `computed` | three scalar functors, weighted scheme, and exact spatial-data obstruction |
| `category.rank-two-correspondence` | `computed` | `computed` | exact Legendre/Poisson maps with KZ, linear, and surface mismatches retained |
| `incidence.matroid-hodge-rigidity` | `computed` | `computed` | five represented fixtures, full resolutions, and rejected rigidity map |
| `detour.cross-lane-capstone` | `computed` | `computed` | independently reviewed typed-map capstone and bounded return boundary |

## Live headline theorem ledger

Works 68--78 now have exact, independently reviewed implementation artifacts.
The final Work-78 audit passed all 109 capstone checks and all 24 clean-cache
child gates: 1,043 advertised historical checks and 812 Detour predecessor
checks.  The scalar PIT bridge is exact, while transfer to geometric
connectivity remains conditional.  Every counterexample and rejected endpoint
remains part of the live result, and all Audit-3 global nonclaims remain in
force.

## Detour 1 stage gates

| Work | required artifact | review gate | status |
|---:|---|---|---|
| 68 | typed dictionary, source pins, ledger migration, `exp83` | source/index and historical-parity adversarial review | complete and independently reviewed |
| 69 | associahedral gap package, `exp84` | independent cell and module reconstruction | complete and independently reviewed |
| 70 | polygon family package, `exp85` | independent adjacent-n and specialization review | complete and independently reviewed |
| 71 | cluster/moduli bridge, `exp86` | independent tree, initial-form, and forgetful-map review | complete and independently reviewed |
| 72 | coherence-modulo package, `exp87` | independent cell-boundary and group-presentation review | complete and independently reviewed |
| 73 | cellular topology/FI package, `exp88` | independent local-link and naturality review | complete and independently reviewed |
| 74 | circuit polyhedra package, `exp89` | independent EF count and PIT typing review | complete and independently reviewed |
| 75 | Phi-fiber/boundary package, `exp90` | independent nerve, solve, and framing-data review | complete and independently reviewed |
| 76 | rank-two bridge, `exp91` | independent monodromy and Hochschild replay | complete and independently reviewed |
| 77 | matroid-Hodge package, `exp92` | independent saturation, resolution, and representation review | complete and independently reviewed |
| 78 | detour capstone, `exp93` | full parity and theorem-language audit | complete and independently reviewed |

## Historical snapshot boundary

The historical Audit-3 audit continues to require exactly its original 70
identifiers, 70 artifact rows, 70 human rows, and 21 independently reviewed
stage gates.  New Detour records are validated here and may not weaken that
snapshot.  In particular, Work 68 leaves unrestricted evaluation-fiber
connectivity, four-rule coherent completion/FDT, the broad boundary pairing,
and global geometric-kernel completeness open.

## Completed Detour theorem boundary

The exact dictionary accepts `(14,21,9)` for the primal simple associahedron
and `(9,21,14)` for the dual cluster boundary.  It distinguishes the 14-cone
positive tropical fan, 105-cone full tropical fan, and nine-dimensional
quotient ambient Groebner fan.  It distinguishes one real chamber from the
60-chamber whole `Mbar_(0,6)(R)`, preserves Kapranov's index, and keeps
Work-65 `M_(0,4)` separate from a fixed four-punctured surface.

Subsequent Works add only their typed bounded outcomes: the exact labelled
comparison gap and chosen-ear panel; positive finite cluster/tree maps and
retain-four morphisms; one primitive bounded coherence class; a nonmanifold
deletion census and finite bound functor; exact Newton/EF/scalar-PIT maps with
a conditional geometric transfer; three scalar-forgetting functors with no
common fibre equivalence; exact Legendre and Poisson maps with rejected KZ and
surface identifications; and a five-fixture represented-matroid panel with no
rigidity-to-Koszul map.  None discharges global geometric-kernel completeness.

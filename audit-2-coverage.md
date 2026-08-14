# Audit 2 implementation and theorem ledger

Date opened: 2026-08-14

This is the live coverage ledger for work 39 through work 46.  A row is not
complete merely because code exists: it must name the mathematical object,
the hypotheses, the kind of evidence, and the reproducible artifact.  Status
values are `corrected`, `proved`, `computed`, `counterexample`, `planned`, or
`deferred` with a reason.

`theorem-ledger.json` is the machine-readable companion.  Exp54 validates its
schema, stable identifiers, status vocabulary and required audit boundaries;
this Markdown file additionally maps every forward opportunity and deferral.

## Evidence vocabulary

| label | meaning |
|---|---|
| proved | a mathematical derivation or checked formal proof covers the stated scope |
| computed | an exhaustive exact computation covers an explicitly finite object |
| finite evidence | a bounded search or sample; never promoted to a universal theorem |
| conditional | a theorem whose hypotheses remain separate obligations |
| counterexample | a deterministic witness refutes the earlier statement |
| placeholder | code type-checks but its proposition contains no claimed content |

The JSON `status` field records theorem strength, while the coverage tables use
a stage disposition.  The total machine-to-human map is: `proved -> proved`,
`computed -> computed`, `finite_evidence -> corrected`,
`conditional -> corrected`, `open -> planned`, `refuted -> counterexample`,
`retracted -> corrected`, `definition -> corrected`, `screen -> corrected`, and
`presentation_only -> corrected`.  In particular, mapping finite evidence to a
completed correction does not upgrade it to an exhaustive computation.

## Machine-record parity

Every stable identifier in `theorem-ledger.json` appears exactly once in this
table.  Exp54 checks equality of the identifier sets, each status/disposition
pair, the existence of every indexed repository artifact, and that every
artifact-index entry is named in its record's evidence.

| stable identifier | machine status | Markdown disposition | human coverage row |
|---|---|---|---|
| `scalar.signature-completeness` | `proved` | `proved` | signed coefficient signature |
| `rewrite.rule-soundness` | `proved` | `proved` | rewrite soundness |
| `rewrite.pi0-confluence` | `conditional` | `corrected` | conditional termination/confluence |
| `rewrite.fdt` | `open` | `planned` | simple connectivity / finite derivation type |
| `rewrite.unrestricted-cycle-fillers` | `presentation_only` | `corrected` | oversized equal-boundary cycle fillers |
| `rewrite.ambient-simplex-tower` | `retracted` | `corrected` | retracted ambient simplex tower |
| `rewrite.equal-boundary-dedup` | `refuted` | `counterexample` | equal-boundary 2-cell counterexample |
| `carrier.ball-predicate` | `screen` | `corrected` | homology-ball screen |
| `carrier.sphere-predicate` | `screen` | `corrected` | homology-sphere screen |
| `incidence.orlik-solomon-betti` | `computed` | `computed` | corrected NBC/Orlik--Solomon data |
| `ball-search.seed-component` | `finite_evidence` | `corrected` | one-seed bounded search |
| `semantics.edgewise` | `definition` | `corrected` | edgewise arithmetic validity |
| `semantics.quotient` | `definition` | `corrected` | quotient validity |
| `semantics.balanced-debt` | `definition` | `corrected` | balanced-debt path validity |
| `braid.fixed-arity` | `computed` | `computed` | fixed-arity braid normal form |
| `braid.arity-reindex` | `refuted` | `counterexample` | invalid arity reindexing counterexample |
| `stellar.degree-three-ansatz` | `computed` | `computed` | historical degree-at-most-three solve |
| `pentagon.restricted-scheme` | `computed` | `computed` | restricted nonreduced pentagon scheme |
| `associator.two-fixed-rules` | `computed` | `computed` | two fixed associator systems |
| `sixj.historical-projection` | `retracted` | `corrected` | retracted raw-F projection |
| `categorification.catphi` | `presentation_only` | `corrected` | presentation-only zero-differential table |
| `valuation.face-local-universality` | `proved` | `proved` | universal signed-face valuation theorem |
| `defect.graph-cochain-exactness` | `proved` | `proved` | exact defect cochain and cycle telescope |
| `defect.hexagon-quotient` | `computed` | `computed` | selected finite scalar defect quotient |
| `incidence.orlik-terao-reciprocal` | `computed` | `computed` | coefficient-sensitive OT and support-matroid invariants |
| `toric.signed-unit-markov-graver` | `proved` | `proved` | signed-unit Markov/Graver theorem |
| `debt.hexagon-minimax` | `computed` | `computed` | exact hexagon debt barrier |
| `stellar.all-degree-coboundary` | `proved` | `proved` | all-degree determinant/coboundary classification |
| `stellar.closed-boundary-no-go` | `proved` | `proved` | cochain Stokes vanishing theorem |
| `boundary.rank-two-special-frobenius` | `proved` | `proved` | normalized-special rank-two trace system |
| `pentagon.local-artin-scheme` | `computed` | `computed` | complete restricted local Artin decomposition |
| `pentagon.normalized-one-four-cut` | `computed` | `computed` | full polynomial normalized Pachner cut |
| `statesum.ideal-nilpotent-separator` | `computed` | `computed` | square-zero ideal observable invisible on support |
| `statesum.restricted-induced-classification` | `proved` | `proved` | four induced closed partition functions |
| `sixj.fibonacci-spherical-projection` | `proved` | `proved` | convention-fixed weighted spherical tensor |
| `dw.z2-branched-cocycles` | `proved` | `proved` | two pointed branched oriented theories |
| `statesum.rank-two-induced-panel` | `computed` | `computed` | RP3-separated pointed partition profiles |
| `boundary.phi-tv-pairing` | `open` | `planned` | explicit boundary observable and pairing |
| `rewrite.finite-occurrence-fiber` | `computed` | `computed` | exhaustive finite AC fiber with occurrence-typed edges and explicit exits |
| `rewrite.finite-polygraphic-invariants` | `computed` | `computed` | genuine branching complex and exact nonabelian/integral/twisted/relative invariants |
| `rewrite.finite-normal-section` | `computed` | `computed` | nullhomotopic section loops with a noncontractibility obstruction |
| `braid.colored-action-groupoid` | `proved` | `proved` | transitive color-word orbit and stabilizer exact sequence |
| `braid.groupoid-phi-refinement` | `proved` | `proved` | groupoid lift augmenting to `Phi` with a pure-linking separator |
| `category.typed-braided-prop-fragment` | `proved` | `proved` | type-safe arity change and declared braid/polynomial semantics |
| `link.reduced-burau-alexander` | `computed` | `computed` | exact Alexander anchors and finite Markov panel |
| `categorification.coefficientwise-cancellation` | `proved` | `proved` | minimal coefficientwise sign-cancellation complex |
| `categorification.elementary-chain-equivalences` | `proved` | `proved` | explicit pair-stabilization homotopy and basis isomorphisms |
| `carrier.local-link-certificates` | `proved` | `proved` | exact local combinatorial-manifold links |
| `carrier.certified-pachner-history` | `computed` | `computed` | two exact replayed Pachner construction histories |
| `carrier.poincare-a5-separator` | `computed` | `computed` | finite-gauge separator for a homology-sphere pair |
| `carrier.global-recognition` | `open` | `planned` | arbitrary 3-sphere/3-ball recognition |

## Live headline theorem ledger

| claim/object | exact status | hypotheses and scope | evidence |
|---|---|---|---|
| Signed coefficient signature `c_K` and `Phi` | proved for the declared face-local scalar model | finite signed faces; commutative integer polynomial target; face identity and sign convention fixed | `theory-1.md` §§1–3 and Lean algebraic certificates |
| Universal additive face valuation | proved in work 40 | invariants are additive, sign-canceling, and depend only on the face monomial; the finite factor is unique on the observed `Phi` image | `apoly/defect_algebra.py`; exp55; work 40 §1 |
| Selected hexagon defect quotient | completely computed | the complete 14-vertex flip graph with labels `[1,a,b,1,1,1]`; quotient only by its 21 supplied scalar edge defects | six distinct generators reduce to `<a-1,b-1>` over `QQ`, and all 14 potentials have quotient class `4`; exp55/work 40 §6 |
| Rewrite soundness | proved rule-by-rule for the represented rules | soundness only; it gives `rewrite => equal evaluation`, not its converse | existing Python/Lean soundness checks |
| Rewrite termination/confluence | conditional/open for the full oriented system modulo AC | `Capstone.pi0_confluent` assumes `WellFounded` and `LocallyConfluent`; the Huet modulo-AC bridge and full termination remain obligations | `env-lean/EnvLean/Capstone.lean`; `exp54` §C |
| Unrestricted evaluation-fiber classification | open | a common ancestor has evaluation-compatible normal forms; equality of evaluations does not imply a rewrite connection | work 21/25 corrections; the finite work-44 theorem does not supply the missing global implication |
| Finite `U_(4,3)` `x`-fiber | completely computed | all 383 AC classes are enumerated independently; 50 fiber objects, 111 typed internal edges, 24 explicit exits, and 83 genuine join cells | `apoly.polygraph`; 53/53 checks in exp59; independent theorem-scope review |
| Finite polygraphic invariants | exact for the declared complex | two Tietze presentations give `pi1=1`; integral homology is `(Z,0,Z^21)`; one 82-cell subcomplex has nontrivial twisted data | exp59 §§D–F and all 83 relative attachment traces |
| Simple connectivity / finite derivation type | not established globally | the work-44 finite complex has trivial `pi1` but nonzero `H2`; one finite computation is not FDT for the unrestricted presentation | perfect-group counterexample in `exp54` §C; work 44 §§7–9 |
| Work-21/23 equal-boundary 2-generators | exact only by definition; no FDT content | arbitrary 1-cycles are admitted against the zero chain, with no ordered/composable path or occurrence witness | Lean `universalCycleFiller` / `universalCycleFillerO`; `exp54` §C |
| “Anick resolution” / tower contractibility | retracted as a theorem | redex-subset simplices are not Anick chains; `squiertower_contractible : True := trivial` is a placeholder | static regression in `exp54` §C |
| Equal-boundary 2-cell deduplication | refuted | without a supplied 3-cell, two disks with the same boundary may carry nonzero `H2` | rank-one kernel witness in `exp54` §C |
| Carrier contractibility / PL-ball / `S3` predicates | renamed as homology screens | incidence plus homology only; no links, `pi1`, or recognition certificate | `apoly.cell` and `apoly.pachner`; `exp54` §D |
| Orlik–Solomon Betti data | corrected and computed | circuit matroid of the supplied ordered hyperplane normals; NBC basis | `apoly.incidence.orlik_solomon`; `exp24`; `exp54` §D |
| Ball-graph completeness, work 31–34 | retracted; bounded positive evidence only | graph nodes are generated by a BFS from one seed; stored connectedness is tautological; independent targets are positive witnesses | `apoly.completeness`; `exp54` §B |
| Edgewise arithmetic validity | defined exactly | `D(e)=0` | `apoly.semantics` |
| Quotient validity | defined exactly | a supplied exact ideal-normal-form oracle reduces `D(e)` to zero | `apoly.semantics` |
| Balanced-debt reachability | defined exactly, not called soundness | individual defects may be nonzero; accumulated endpoint debt is zero | `apoly.semantics`; `exp54` §A |
| Genuine fixed-arity braid normal form | retained | fixed arity and Sage/Garside equality | `apoly.braid`; prior exp41 checks |
| `sigma_i^2 != 1` as Reidemeister I failure | corrected | this distinguishes braid from the symmetric quotient; R-I requires twist/framing data | `exp54` §E; work 26 erratum |
| Generatorwise braid deletion/merge | refuted | no homomorphism `B_n -> B_(n-1)` is induced by the implemented rule | Yang–Baxter counterexample in `exp54` §E |
| Colored braid action groupoid | proved for every finite multiplicity vector | `O_alpha // B_n` is transitive and the base-word isotropy is the preimage of the Young subgroup | exact sequence `1 -> P_n -> B_alpha -> product S_alpha -> 1`; exp60/work 45 |
| Colored refinement of `Phi` | proved for finite decorated face sums | scalar forgetting is linear and external-block-tensor multiplicative; internal path composition is deliberately separate | equal scalar `x^2*y` is separated by pure linking `(0,0,0)` versus `(1,0,0)` |
| Typed braided diagram fragment | proved for the declared syntax/semantics | seven typed generators; fixed-arity braid quotient and cartesian polynomial evaluator kept distinct | all 12 displayed equations and the `3->4->4->2->1` distributivity path pass; without nullary constants the semantic image is not the whole polynomial Lawvere theory |
| Reduced-Burau Alexander panel | exact finite computation | oriented closures; normalization only by `+/-t^k` | four anchors, Artin relations, conjugation, and five positive/five negative Markov examples in exp60 |
| Minimal coefficientwise cancellation complex | proved for every finite historical table | collapse sign degree to parity and pair opposite parities by identity at each monomial | Euler polynomial is `Phi`; `H0/H1` ranks are positive/negative coefficient parts; total rank is the absolute coefficient |
| Elementary chain equivalences | proved for the named move family | append/delete one split identity pair and reorder bases within degree | integral `i,p,h` satisfy `p*i=id` and `d*h+h*d=id-i*p`; no arbitrary arithmetic or geometric moves are included |
| Exact local carrier certificates | proved for finite pure tetrahedral complexes | all triangle incidences and every vertex/edge link | `S2/D2` and `S1/interval` classification; tetrahedron and boundary `Delta4` pass, triple-face branching fails |
| Replayed Pachner histories | exact finite computation | the supplied guarded `1<->4` and `2<->3` inverse histories | states `1,4,1` and `2,3,2` retain valid links, literal labeled boundaries, and exact endpoints |
| Poincare/standard-sphere detector | exact exhaustive computation | actual Sage presentations and all `60^2` assignments into `A5` | same integral homology/local links, but `pi1` orders `120/1`, Hom counts `121/1`, and finite-gauge values `121/60` versus `1/60` |
| Arbitrary `S3`/`B3` recognition | open | local links, homology, `pi1`, finite targets, and supplied histories are incomplete in general | no global recognizer or arbitrary Pachner-history search is claimed |
| Degree-`<=3` stellar solve | retained only in that bounded polynomial ansatz | oriented face weight over characteristic zero in exp50 | work 35; all-degree replacement proved and reviewed in work 41/exp56 |
| Work-36 binary symmetric pentagon points | computed set-theoretically | binary edge colors, geometric `S4`-constant scalar tensor, unweighted contraction | exp51, 20 rational support points |
| Work-36 pentagon ideal radicality | refuted | same explicit 74-generator ideal over `QQ` | length 113 versus reduced length 20; exp51/exp54 |
| Work-36 local Artin scheme | completely computed within the restricted ansatz | all 20 rational support points and their primary local quotients | Hilbert types `(1,11,20,9,1)^1`, `(1,7,6,1)^2`, `(1,3,1)^5`, `(1,1)^4`, `(1)^8`; exp57 |
| Normalized restricted `1<->4` cut | completely computed scheme-theoretically | all 64 polynomial equations `nu*Z1-Z4`, with no division by amplitudes | zero line plus embedded origin before saturation; radical nonzero length-15 cut after irrelevant-ideal saturation; exp57 |
| Ideal-valued reduced-evaluation loss | explicit square-zero separator | original length-113 pentagon quotient, before the full nonzero Pachner saturation | `W^2-W/2` is nonzero and square-zero but vanishes on all 20 support points; full nonzero cut kills it; exp57 |
| Restricted induced invariant classes | four closed partition functions | closed combinatorial 3-manifolds in the normalized binary unweighted ansatz | multiplicities `6/1/4/4` for `1`, `2^b0`, `2^(-b0)|H1(F2)|`, `|H1(F2)|`; exp57/work 42 |
| Fibonacci spherical projection | proved in one convention-fixed positive gauge | fixed rule `tau^2=1+tau`, dimensions `(1,phi)`, positive pivotal structure | invertible `Tet=F/sqrt(d_e*d_f)`; `1536` symmetry, `512` weighted pentagon, `15` bubble, and `64` normalized stellar identities; exp58 |
| Pointed `Z/2` DW theories | both normalized cohomology classes proved with branching and orientation | cocycles `(-1)^(epsilon abc)`, inverse weights under orientation reversal | exact cocycle, oriented `2<->3`, and normalized `1<->4` identities; exp58 |
| Rank-two induced invariant panel | two pointed profiles plus separate selected Fibonacci values | explicit mod-two cohomology rings and the constructed spherical datum | `RP3` gives `1` versus `0`; no Fibonacci homology-sphere value is inferred; exp58/work 43 |
| `Phi`/TV boundary pairing | open | requires an explicit boundary condition, observable, state vector and cylinder projector | spherical bulk identities and the rank-two Frobenius algebra do not construct the pairing |
| Work-37 associator solve | exact for the two fixed rules and their declared gauge | pointed classes plus nonpointed action `b->rb`, `c->r^-1c`, invariant quotient `C[a]/(a^2+a-1)` | the `b=c` slice has four points over two residual-`Z2` gauge orbits; exp52/work 37; not a classification of every rank-two based ring or ribbon category |
| Work-38 symmetry/projection | old projection retracted and replaced | the old action paired the wrong edges and raw `F` entries are not spherical tetrahedral symbols | corrected order-24 action equals geometric `S4`, `exp54` §F; the convention-fixed weighted spherical projection is proved in work 43/exp58 |
| `CatPhi` zero-differential tables | presentation data, not a move invariant | Euler characteristic is `Phi`; cancellation can change homology | explicit `2(+ab)` versus `3(+ab)+1(-ab)` regression in `exp54` §I; work 46 replaces it only for pair insertion/removal and basis reordering |

## Requirement coverage by audit section

| audit-2 item | disposition | stage | status/evidence |
|---|---|---:|---|
| §4.1 seed-BFS and balanced-path completeness claims | retract universal claims; retain independent-target witnesses | 39 | corrected in source/docs; `exp54` §§A–B |
| §4.2 wrong work-38 tetrahedral action/projection | preserve wrong action as a failing witness; use correct opposite-edge columns | 39, 43 | historical projection retracted in work 39; genuine Fibonacci `F<->Tet` projection and weighted obstruction completed in work 43/exp58 |
| §4.3 nonreduced work-36 ideal | expose quotient/radical/local algebras and full-Pachner cut | 39, 42 | complete local Artin data, 17-component unsaturated cut, and radical length-15 nonzero saturation in work 42/exp57 |
| §4.4 invalid braid arity reindexing | freeze YB counterexample; replace maps by typed nodes | 39, 45 | counterexample retained; fixed-arity Garside arrows and the complete typed distributivity path replace the invalid map in work 45 |
| §4.5 higher rewrite overclaims | mark conditional/placeholders; build actual finite fiber machinery | 39, 44 | corrections retained; work 44 exhausts one 50-object induced fiber with genuine cells and explicit bound exits |
| §4.6 carrier and CatPhi names | rename screens; construct move-invariant complex and real certificates | 39, 46 | screen APIs retained honestly; minimal cancellation complex, local links, actual `pi1`, replayed histories, and finite-gauge detector complete; arbitrary recognition remains explicitly open |
| §4.7 OS beta error | NBC Betti vector plus coefficient-sensitive OT layer | 39, 40 | corrected OS vectors; four exact represented circuits, reciprocal-torus test, NBC Hilbert series, and support-matroid Tutte/characteristic polynomials in work 40/exp55 |
| §5.1 universal valuation/no-go | factorization statement with exact finite hypotheses | 40 | proved for additive sign-cancelling face-local valuations; finite factor unique on the observed `Phi` image |
| §5.2 defect is exact | cochain identity for all paths/cycles | 40 | exact graph-cochain API; six pentagon and three square boundaries checked in exp55 |
| §5.3 defect ideals / ideal TV | quotient rings, local rings, ideal state sums; delimit uncomputed syzygies | 40, 42 | selected hexagon quotient `<a-1,b-1>` in work 40; full restricted pentagon local rings, square-zero separator, normalized cut, and ideal state sums in work 42/exp57; no defect-syzygy or free-resolution classification is claimed |
| §5.4 semantic debt | minimax debt height and zero-debt comparison | 40 | exact bottleneck height `2`; no zero-defect `T0`--`T9` path; zero-height toric macro leaves geometry |
| §6.1 weighted circuit defects / reciprocal spaces | coefficient-aware circuits, OT ideal, NBC/Hilbert/Tutte data | 40 | completed for the exact represented `U_(2,4)` example; `T=x^2+2x+2y+y^2` and `chi=q^2-4q+3`; coefficient versus support dependence separated |
| §6.2 toric fibers / Markov and Graver moves | signed-signature matrix, integer kernel, realizability filter | 40 | `4x20`, rank/kernel `4/16`, minimal Markov 16, Graver 42 modulo sign, fiber `576/2` algebraic/geometric |
| §6.3 all-degree stellar equation | coboundary proof, determinant basis, dimension, characteristic/orientation, closed no-go, Frobenius escape | 41 | proved in all degrees/all characteristics under strict alternation; 43/43 exp56 and independent finite-field review |
| §6.4 full pentagon scheme / gauge quotient | local Artin/Hilbert/tangent data, normalized `1<->4` scheme, and the available associator gauge quotient | 37, 42 | restricted work-36 local scheme/full cut completed in work 42; for the separate nonpointed work-37 associators the exact quotient is `C[a]/(a^2+a-1)`; no gauge quotient relating that associator problem to the restricted 11-coordinate scheme is claimed |
| §6.5 actual spherical `6j` / DW | branching, dimensions, bubble/unit/pivotal data, gauge, correct symmetry | 43 | Fibonacci positive spherical datum and both pointed branched `Z/2` cocycles pass every exact local identity; arbitrary rank-two classification remains out of scope |
| §6.6 classify induced invariants | evaluate reduced/ideal solutions on a panel and quotient by induced data | 42, 43 | four restricted functions in work 42; two pointed DW profiles separated by `RP3` and separate Fibonacci state-space values in work 43 |
| §6.7 actual homotopy fibers/polygraphs | actual rewrite cells, AC branchings, nonabelian/integral/twisted/relative invariants | 44 | complete for `U_(4,3)`: 53 exact checks, two Tietze presentations, Smith/Fox/attachment calculations, and independent scope review |
| §6.8 colored braid groupoids | action groupoid, stabilizers, exact sequence, refinements augmenting to `Phi` | 45 | complete: general stabilizer theorem, 144 mixed-orbit transports, 25,181 finite quotient checks, and a pure-linking separator |
| §6.9 scalar category / typed braided PROP | polynomial-map target plus arity-typed braid/merge/copy nodes | 45 | complete for the declared fragment: seven typed nodes, 12 equations, and exact cartesian interpretation; the missing nullary constants mean the kernel quotient is only the generated nonunital image, and full Lawvere/PROP universality remains open |
| §6.10 move-invariant categorification | cancellation complex and explicit chain equivalences/homotopies | 46 | complete for the named pair-insertion/removal and degree-preserving permutation moves; minimal homology factors through `Phi`, and a filtered geometric refinement remains open |
| §6.11 carrier recognition/detectors | links, `pi1`, certified histories or honest recognizer, homology-sphere pair | 46 | local certificates, two supplied histories, actual presentations, and exhaustive `A5` separator complete; arbitrary `S3/B3` recognition deferred because these detectors are not complete |
| §6.12 boundary state-space pairing | test a first Frobenius boundary enrichment; do not claim a `Phi`/TV map without an observable | 41, 43 | rank-two trace algebra and spherical bulk data completed separately; no observable/cylinder pairing exists, so the bridge remains explicitly open |
| §7.1 Newton/secondary/fiber polytopes | incidence-to-signature projection with toric fibers | 40 | finite hexagon projection/fiber completed; extension complexity deferred because no theorem claim depends on it |
| §7.2 Reeb/persistent flip invariants | debt-height/level-subgraph data | 40 | informative 0-dimensional sublevel merge threshold/minimax height is `2`; no full persistence-barcode classification is claimed |
| §7.3 Hochschild deformation theory | no associative deformation complex is selected for the historical quantum-plane parameter | 45 | typed syntax now exists, but no specific associative algebra object, bimodule, or Hochschild cochain differential has been chosen; `HH^2/HH^3` remains explicitly deferred rather than guessed |
| §7.4 modular/FS invariants | add one convention-fixed braid/link specialization and delimit the missing ribbon data | 43, 45 | exact reduced-Burau Alexander/Markov panel completed; Fibonacci/Yang–Lee `R`-symbols, hexagons, twists, modular matrices, and FS indicators remain deferred because they were not constructed |
| §7.5 realization-space invariant rings | OT/Plücker data retained; full `PGL` quotient needs a specified realization family | 40 | represented reciprocal-linear/OT example completed; generic quotient deferred for lack of a finite input moduli problem |

## Stage gates

| work | required artifact | review gate | status |
|---:|---|---|---|
| 39 | definitions/theorem ledger, corrections, deterministic counterexamples | independent adversarial review of every downgrade | complete and independently reviewed |
| 40 | defect/OT/toric/debt implementation | verify algebraic claims and geometric-realizability caveat | complete and independently reviewed |
| 41 | all-degree stellar theorem and first Frobenius boundary model | symbolic and characteristic/orientation review | complete and independently reviewed |
| 42 | nonreduced/full-Pachner scheme and ideal invariants | independent CAS and induced-invariant review | complete and independently reviewed |
| 43 | spherical rank-two and branched DW data | convention audit plus exact Pachner regressions | complete; 48 exact checks and independent convention review |
| 44 | genuine finite evaluation fiber/polygraphic invariants | presentation-dependence and theorem-boundary review | complete; 53 exact checks and independent adversarial review |
| 45 | colored braid groupoid, typed PROP, link refinements | Markov/Reidemeister/type-correctness review | complete; 73 exact checks and independent convention review |
| 46 | move-invariant complex and carrier certificates | homotopy-map and homology-sphere adversarial review | complete; 62 exact checks plus independent matrix/link/Pachner/relator-enumeration review |

# Theory 351 blind benchmark halo

Frozen fresh sentinel at repository commit `7e8b24b60cf16e7ae44a801cecb7752e6b986376`. This is campaign 2 of the requested five. `automatic_promotions = 0`.

The four v31 client specifications and all fifteen hard gates are unchanged in this pre-frontier receipt. The executed probes check exact specification digests, stable gate IDs, output types, normalized residuals, guard fields, and manifest bindings. No graph route expansion or receiver construction is claimed.

Benchmark manifest semantic digest: `6bb0cc91c450282001e725866aa7681e1e762eca82858dec291fb53711e1809f`. Atlas semantic digest: `4ee17191f6ddb990a71ae7a770343486c701ad6dc94067ba810849b24fb5018d`. Grammar target digest: `3d9b28348fd9340ca9c8f11fdf350a0630d9af072c6e02198b94b2a06fac9afd` (length 45574). All file SHA-256 pins and inherited source-version pin digests are in the JSON packet.

| Client | Spec digest | Residual digest | Hard gates | Result |
|---|---|---|---|---|
| classical-hodge | `1bbb089e44c21955b7e7dcf0914374ce146a0252587ac4dfcdca70637fc023db` | `59b9d9a4c6345a288e91960ae6fedcdc2257b39e5b41c99732853917c691b202` | 3 | unchanged-open |
| categorical-kahler | `843ef34915d8651165206a6c7b03979ab42230ab52acef117a2a5198ffeeeea0` | `fac99bfc4f78f3564b65436c75da258cae866878346bf762f5a1785e87120d6e` | 4 | unchanged-open |
| discrete-lie | `b129c3f2a2dfd8270b6ce053e7823abe0e05a05a7afd562b6036384c27789e20` | `915c32015bdc74f235f2e62129104db952e588841ab290c603481b05d35051ac` | 4 | unchanged-open |
| condensed-perfectoid | `64d4c6fb6ea57b061b68a2c2d3cdbb9e09450d071f1e8060aed8e1f29ec5c34b` | `0aa872b26a578830c711887c6a88e633ec1e1009515fe3596d52a9bb959ebdcf` | 4 | unchanged-open |

Client input sorts below are the exact declared interfaces. They are not newly invented producer signatures.

## classical-hodge

Input interfaces: `SelectedHodgeClass`, `FilteredPeriodPacket`, `ChowCarrier`, `PositivityWall`. Target: `GlobalAlgebraicCycleRealization`.

| Stable hard gate | Native output sort | Exact discharge test |
|---|---|---|
| `HODGE-CYCLE-CLASS-PASSAGE` | `CycleClassMap` | an executable cycle-class map commutes with comparison |
| `HODGE-GLOBAL-CYCLE-SPAN` | `AlgebraicCycleFamily` | a guarded family covers the full target class space |
| `HODGE-FILTERED-PERIOD` | `FilteredPeriodComparison` | the comparison square commutes with filtration and coefficients |

Guards: branch: not applicable unless an analytic adapter introduces one; coefficient: Q-cycle and Q-Hodge class; no C-only coercion; domain: smooth projective complex variety named by the candidate; grading: codimension p versus Hodge bidegree (p,p); receiver: Chow-to-filtered-period comparison on the same object; variance: cycle class is covariant for proper push and contravariant for flat pull.

Hostile controls: transcendental Hodge class control; coefficient mismatch; local period match without global cycle.

Conditional trigger: a later typed delta supplies `CycleClassMap` for `HODGE-CYCLE-CLASS-PASSAGE`, with an actual producer signature, named same-object receiver and checkable guards. The bounded follow-up checks that signature and its exact checker against the named discharge test (at most one typed delta check and one receiver probe, graph depth zero). No producer is inferred or named here. The trigger is inactive because no campaign delta was visible.

## categorical-kahler

Input interfaces: `ResponseJet`, `OperationalHigherDiagram`, `HarmonicCarrier`, `MomentPacket`. Target: `NativeCategoricalKahlerComparison`.

| Stable hard gate | Native output sort | Exact discharge test |
|---|---|---|
| `KAHLER-OFF-DIAGONAL-RESPONSE` | `OffDiagonalResponse` | the full response matrix satisfies the named identity |
| `KAHLER-NATIVE-GEOMETRIC-ARROW` | `GeometricMorphism` | the arrow exists in the conjecture receiver, not only freely |
| `KAHLER-SAME-OBJECT-COMPARISON` | `SameObjectComparison` | a typed comparison preserves all object data |
| `KAHLER-NONLINEAR-MOMENT` | `NonlinearMomentCorrespondence` | the nonlinear correspondence is natural and receiver-valid |

Guards: branch: retain any logarithmic or analytic branch introduced by a response model; coefficient: receiver-declared real/complex coefficient object; no silent base change; domain: the same categorical Kahler carrier on both sides; grading: response order, cohomological degree, and categorical rank kept separate; receiver: native geometric/categorical receiver, not a freely adjoined diagram; variance: naturality direction fixed by the named conjecture arrows.

Hostile controls: same dimensions but different carrier; failed naturality square; positive local response without global reconstruction.

Conditional trigger: a later typed delta supplies `OffDiagonalResponse` for `KAHLER-OFF-DIAGONAL-RESPONSE`, with an actual producer signature, named same-object receiver and checkable guards. The bounded follow-up checks that signature and its exact checker against the named discharge test (at most one typed delta check and one receiver probe, graph depth zero). No producer is inferred or named here. The trigger is inactive because no campaign delta was visible.

## discrete-lie

Input interfaces: `ActionGroupoid`, `BuildingApartment`, `CartanDefect`, `TraceRankPacket`. Target: `EquivariantGlobalization`.

| Stable hard gate | Native output sort | Exact discharge test |
|---|---|---|
| `LIE-EQUIVARIANT-CHAIN-MAP` | `EquivariantChainMap` | the map commutes with incidence and every registered action |
| `LIE-MEASURABLE-BOUNDARY-MAP` | `MeasurableBoundaryMap` | measurability and equivariance hold almost everywhere |
| `LIE-APARTMENT-GLOBALIZATION` | `GlobalBuildingMorphism` | all overlap and opposition coherences vanish natively |
| `LIE-COVOLUME-ARITHMETICITY` | `RigidityRealization` | the resulting map satisfies the theorem's lattice and field hypotheses |

Guards: branch: Cartan chamber and place are retained; coefficient: declared integral/real/local-field module; localization is explicit; domain: named lattice action and building/boundary; grading: cell degree separate from trace rank and root length; receiver: measurable/global building morphism with rigidity hypotheses; variance: equivariant maps preserve action and augmentation.

Hostile controls: one-apartment false positive; stabilizer erasure; bounded Cartan defect without algebraic extension.

Conditional trigger: a later typed delta supplies `EquivariantChainMap` for `LIE-EQUIVARIANT-CHAIN-MAP`, with an actual producer signature, named same-object receiver and checkable guards. The bounded follow-up checks that signature and its exact checker against the named discharge test (at most one typed delta check and one receiver probe, graph depth zero). No producer is inferred or named here. The trigger is inactive because no campaign delta was visible.

## condensed-perfectoid

Input interfaces: `CondensedObject`, `FiniteFreeComparison`, `SolidBaseChange`, `PerfectoidTower`. Target: `PerfectoidComparisonNerve`.

| Stable hard gate | Native output sort | Exact discharge test |
|---|---|---|
| `COND-FINITE-FREE-COMPARISON` | `FiniteFreeCondensedComparison` | the natural comparison is an isomorphism with source hypotheses |
| `COND-SOLID-BASE-CHANGE` | `SolidBaseChange` | base change preserves the comparison and its topology |
| `COND-TENSOR-LIMIT-EXCHANGE` | `TensorLimitExchange` | the exchange morphism is an equivalence under named completeness guards |
| `COND-PERFECTOID-REALIZATION` | `PerfectoidRealization` | descent and limit coherences produce the target global section |

Guards: branch: untilt/place choices retained when present; coefficient: named condensed/solid coefficient ring with completed tensor explicit; domain: specified perfectoid tower and site; grading: cohomological degree separate from tower filtration; receiver: solid/condensed category with effective descent; variance: pullback, base change, limits, and tensor directions declared.

Hostile controls: infinite-rank tensor/product failure; nonuniform finite-stage family; descent cocycle without effective gluing.

Conditional trigger: a later typed delta supplies `FiniteFreeCondensedComparison` for `COND-FINITE-FREE-COMPARISON`, with an actual producer signature, named same-object receiver and checkable guards. The bounded follow-up checks that signature and its exact checker against the named discharge test (at most one typed delta check and one receiver probe, graph depth zero). No producer is inferred or named here. The trigger is inactive because no campaign delta was visible.

## Blindness and limits

No Theory 351 expected conclusion, frontier, proof, new source, corpus, or prior conditioned halo packet was read. Current search/data files were used for baseline pins; the source mirror was untouched. All fifteen residual ASTs are retained verbatim as parsed values, with identical before/after digests. No deep attack ran. The parent role context confirms that all four client residuals were unchanged for three campaigns, permitting this compact digest pass. No old search or proof test was replayed.

This receipt preserves the baseline specification; it neither establishes native producer absence across the atlas nor predicts the conditioned outcome. Reopen only for a new typed interface, strict residual reduction, exact obstruction, matching pinned theorem, or an affected dependency closure, with receiver-local checking and manual adjudication.

Packet canonical digest (excluding `digest`): `b4af2ec67ead83ba7bbf1aaa7a06acded75a073a5d484ccdc078a5fcfe405f5f`.

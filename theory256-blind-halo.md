# Theory 256 — blind benchmark sentinel (advisory, frozen before source intake)

This read-only baseline was taken at clean commit
`bdd38de43f95eeedcafdbf61b3ddf994f2c02c1c`, before seeing any
Theory256 plan, Batch013 conclusions, or `../poly-assist` material. The latest
standing registry is `benchmark-clients/manifest.json`, version 31, semantic
digest `6bb0cc91c450282001e725866aa7681e1e762eca82858dec291fb53711e1809f`
(file SHA-256 `05603f12d556f3a19bc6f35b174dd070fbf9e53a1100c52b5d2df7440aec0e4f`).
The atlas baseline is the Theory255 target semantic digest
`0aaaa52ee6b709dac8646d7373b803d6387948f054cc4bdb68fcf8b9b303912a`
(`atlas-deltas/theory255/atlas/manifest.json`, file SHA-256
`18deb862f160afd43a55e768faa4d4152289f5626866d42c701139182e2d6258`).
The last grammar target is Theory253 `b365bd28b01aacbe64ff88795a656c26f5c4720926b8999511f533d0fd729cd9`
(`atlas-deltas/theory253/grammar-manifest.json`, file SHA-256
`3a26430025a9cb9a27d3cf1ca748aec11886dfead2131a8d16cb056622602f1b`).
The inherited Theory255 conditioned halo (SHA-256
`bda7b7917bae1bccbc740c896f7526e49dec1b0dc11f69bf84e899620bf0d64c`)
left the v31 registry unchanged and discharged no hard benchmark output.
No new primary-source version was supplied to or read by this blind pass.

Every listed obligation currently has normalized residual
`missing-native-output`; these are **receiver sorts**, not labels to attach
to nearby finite calculations. Current input sorts and exact hard outputs are:

| Client (v31 digest) | Typed current inputs | Open obligation ID → required output sort | Blind source-to-receiver trigger |
|---|---|---|---|
| Classical Hodge (`1bbb089e…`) | `SelectedHodgeClass`, `FilteredPeriodPacket`, `ChowCarrier`, `PositivityWall` | `HODGE-CYCLE-CLASS-PASSAGE` → `CycleClassMap`; `HODGE-GLOBAL-CYCLE-SPAN` → `AlgebraicCycleFamily`; `HODGE-FILTERED-PERIOD` → `FilteredPeriodComparison` | A coefficient-correct native Chow-to-Hodge map, a guarded family spanning the targeted rational classes, or a commuting same-object filtered comparison. Otherwise no-change. |
| Categorical Kähler (`843ef349…`) | `ResponseJet`, `OperationalHigherDiagram`, `HarmonicCarrier`, `MomentPacket` | `KAHLER-OFF-DIAGONAL-RESPONSE` → `OffDiagonalResponse`; `KAHLER-NATIVE-GEOMETRIC-ARROW` → `GeometricMorphism`; `KAHLER-SAME-OBJECT-COMPARISON` → `SameObjectComparison`; `KAHLER-NONLINEAR-MOMENT` → `NonlinearMomentCorrespondence` | An off-diagonal response satisfying the named full-matrix identity, a native geometric arrow, a same-carrier comparison, or a natural nonlinear relation. Formal finite jets or free diagrams alone are no-change. |
| Discrete-Lie (`b129c3f2…`) | `ActionGroupoid`, `BuildingApartment`, `CartanDefect`, `TraceRankPacket` | `LIE-EQUIVARIANT-CHAIN-MAP` → `EquivariantChainMap`; `LIE-MEASURABLE-BOUNDARY-MAP` → `MeasurableBoundaryMap`; `LIE-APARTMENT-GLOBALIZATION` → `GlobalBuildingMorphism`; `LIE-COVOLUME-ARITHMETICITY` → `RigidityRealization` | A named lattice-action chain comparison preserving incidence and action, an a.e. measurable equivariant boundary map, panel/opposition-coherent global building map, or realization under the theorem's lattice and field hypotheses. Bare incidence or one apartment is no-change. |
| Condensed-perfectoid (`64d4c6fb…`) | `CondensedObject`, `FiniteFreeComparison`, `SolidBaseChange`, `PerfectoidTower` | `COND-FINITE-FREE-COMPARISON` → `FiniteFreeCondensedComparison`; `COND-SOLID-BASE-CHANGE` → `SolidBaseChange`; `COND-TENSOR-LIMIT-EXCHANGE` → `TensorLimitExchange`; `COND-PERFECTOID-REALIZATION` → `PerfectoidRealization` | A natural comparison on named finite-free generators, topology-preserving solid base change, a guarded completed tensor/limit equivalence, or effective descent and limit coherence on a specified site and tower. Ordinary algebraic tensor or local sections alone are no-change. |

Receiver guards are mandatory. Hodge requires a named smooth projective
complex variety, rational coefficients, codimension $p$/bidegree $(p,p)$,
and correct push/pull variance. Kähler requires one categorical carrier,
declared real/complex coefficients and analytic branch when present, with
response order distinct from cohomological degree and a naturality square in
the conjecture's direction. Discrete-Lie requires a named lattice action and
building/boundary, declared integral/real/local-field module, retained Cartan
chamber/place and stabilizers, and action/augmentation preservation.
Condensed-perfectoid requires a named condensed/solid ring, explicit completed
tensor, specified site/tower and untilt/place, and effective descent.

Hostile controls for conditioning: a local period match without a global
cycle or a complex-to-rational coefficient shortcut; same-dimensional but
different Kähler carriers or failed naturality; one apartment, erased
stabilizers, or bounded Cartan defect without algebraic extension; and
infinite-rank tensor/product failure, nonuniform finite stages, or an
ineffective descent cocycle. Theory255's exact finite arrow-cone principle
adds a cross-client source-role guard: a cone/residual requires an actual
coefficient-bearing map, while an atlas incidence, generated production
dependency, or evidence receipt is not such a map
(`theory255-adjudication.md`, SHA-256
`7d0da2784b210d10a82fcce184136cd4835f49aebb7705ff8f515e6e876b6226`).

**Bounded blind conclusion.** This is a specification-and-digest sentinel,
not a route search or deep attack. The fifteen v31 hard gates remain open;
there is no typed frontier delta here with which to establish changed
reachability. All four clients therefore receive provisional no-change
receipts at the blind boundary. Reopen a client only for a new correctly
typed native interface, strict residual reduction, exact obstruction, or
primary-source theorem whose *full hypotheses* match its receiver. A later
conditioned pass must compare a pinned Theory256 delta against this baseline;
source proximity, word matching, and agent agreement cannot promote it.
`automatic_promotions=0`.

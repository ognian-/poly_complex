# Theory203 successor-frontier cartography

## Purpose and boundary

This is a bounded cartography of the strongest successor themes visible after
Theory168--202 and the Theory203 formal-kernel campaign.  It is not a proposal
to replay those campaigns, nor a claim that every named external theorem has
entered the formal kernel.  The ranking asks a narrower question:

> Which next constructions would reuse several lineages, turn a retained
> residual into a theorem-shaped obligation, and create a reusable formal or
> executable adapter?

The survey used the Theory168--202 closure and integration syntheses, the
Theory193--202 phase plans and residual ledgers, `typed-complex.md`,
`global-relation-complex-roadmap.md`, `astra-audit.md`, the current atlas and
search contracts, and the new Theory203 Lean modules. The resulting catalog
is a comprehensive, curated thematic crosswalk: individual open ports with
the same missing construction are grouped rather than repeated. It is not a
mechanically proved residual-by-residual exhaustion of the repository.

The governing rule remains **freeze evidence, not ontology**.  In particular,
search visibility, an external exact receipt, a source citation, and a Lean
proof are different authorities.

## What Theory203 changes

Theory203 does not merely add receipts.  It provides four reusable formal
premises that alter what a sensible next campaign can attempt.

1. `EnvLean.ClaimAuthority` makes proof authority a typed part of the formal
   language.  Only `KernelClaim` contains a proof; a reflected computation is
   promoted only through a kernel-checked soundness bridge.  The five
   metadata-only authorities have explicit no-universal-promotion theorems.
2. `EnvLean.FiniteGraphChain`, `EnvLean.TwoTermMappingCone`, and
   `EnvLean.CommonSpineComparison` give an actual finite chain kernel:
   incidence boundaries, algebraic connectedness certificates, graph cycle
   ranks, concrete mapping-cone homology, common-spine image/kernel/cokernel
   formulas, and path-choice independence of the resulting dimensions.
3. `EnvLean.Theory202K7TL6` turns the Theory202 `79/120/266` calculation into
   an honest theorem *conditional on native finite carriers and
   certificates*.  It also formalizes the scope stop between the graph
   one-skeleton and a tube two-cell lift.
4. `EnvLean.TraceSupertraceSeparation` formalizes the total-trace/supertrace
   envelope and the faithful-positive-trace obstruction.  The current cyclic
   and Temperley--Lieb lanes add exact finite algebraic premises in
   `CyclicLaurentRepresentation`, `CyclicCoverNaturality`, `CyclicResultant`,
   `PerfectMatching`, `AnnularTLAction`, and `AnnularTLRotation`.

These premises make finite chain, trace, cyclic-cover, and matching arguments
good formalization targets.  They do not make analytic approximation,
derived sheaf theory, perfectoid comparison, or superrigidity easy.

### Tractability key

- **H**: a reusable Lean theorem is plausible in one campaign with present
  Mathlib and finite certificates.
- **M**: the algebraic core is formalizable, but native enumerators, category
  infrastructure, or substantial source translation is needed.
- **L**: formalize only the interface, finite control, or obstruction first;
  the principal theorem is analytic, geometric, or representation-theoretic.

## Prioritized successor-theme catalog

### P0. Close the new formal kernels against native clients

#### 1. Native `K_7/TL_6` certificate generation

- **Repository anchors:** `theory201-k7-tl6-common-spine.json`,
  `theory202-k7-incidence-import.json`,
  `theory202-k7-tl-mapping-cone.json`, and
  `env-lean/EnvLean/Theory202K7TL6.lean`.
- **New formal premise:** `cone_profile_of_graph_certificates` proves the
  image/kernel/cokernel and cone profile from actual finite quivers,
  connected-chain certificates, the common-spine comparison, and the four
  cardinalities.
- **Missing adapter/theorem:** construct the 132-vertex common, associahedral,
  and TL relation graphs as finite Lean types; reflect their incidence;
  generate spanning-tree lifts and the common-spine retraction; discharge the
  cardinalities by `decide` or a proved checker.
- **Hostile/guard:** the Python enumeration is external exact evidence until
  this checker is reflected.  Six integers alone do not construct any of the
  graph maps.
- **Benchmark impact:** converts the strongest categorical-Kahler/subfactor
  relation obstruction from a conditional formal corollary into a native
  formal client and establishes the first full atlas-to-Lean round trip.
- **Lean tractability:** **H**.  Enumeration size is moderate; certificate
  design matters more than linear algebra.
- **Campaign grouping:** **A -- finite formal-client closure**.

#### 2. `K_7` facet-to-tube two-chain lift

- **Repository anchors:** `theory193-k7-stasheff-facet-packets.json`,
  `theory193-k7-support-subcomplexes.json`,
  `theory202-k7-tube-adapter-request.json`, and
  `theory202-k7-tube-obstruction-theorem.json`.
- **New formal premise:** the one-skeleton comparison and its mapping cone are
  now exact objects, so the next obstruction has a precise boundary rather
  than being an analogy between Catalan sets.
- **Missing adapter/theorem:** define the associahedral two-chain group and a
  candidate tube/bar two-chain group; lift edge replacement to a boundary-
  commuting map on addressed two-cells; compute the new cone and identify
  which of the 120 killed and 266 missed cycle classes are filled.
- **Hostile/guard:** `graph_stage_ne_tube_two_cell_stage` and the Theory202
  hostile control explicitly reject automatic extension of the graph map
  across facets.  Orientation and repeated occurrence addresses are required.
- **Benchmark impact:** a direct advance on categorical Kahler, Work2 native
  filling, operadic transfer, and the subfactor/Jones line.
- **Lean tractability:** **M**.  The chain theorem is easy once the native
  two-cell enumeration and boundary compatibility exist.
- **Campaign grouping:** **B -- higher relation and cone geometry**.

#### 3. Authority-aware atlas/Lean round trip

- **Repository anchors:** `theory203-claim-authority.md`,
  `theory203-formal-provenance.md`, `atlas-storage-semantic-contract.md`,
  `global-relation-complex-roadmap.md`, and
  `env-lean/EnvLean/ClaimAuthority.lean`.
- **New formal premise:** authority is no longer only a prose or JSON enum.
  `KernelClaim`, `ReflectedClaim`, and five metadata-only receipt types have
  different eliminators inside Lean.
- **Missing adapter/theorem:** define a small exported claim manifest that
  links an atlas address to a Lean declaration, proposition fingerprint,
  imports, provenance, and authority; provide a reflected finite-checker path
  and a dependency-sensitive invalidation rule.
- **Hostile/guard:** neither a digest nor `reportedPass = true` is a proof.
  Importing old `nativeExact` metadata must not silently produce a
  `KernelClaim`; no bulk status upgrade is allowed.
- **Benchmark impact:** affects every benchmark by allowing search to request
  formal obligations and later consume the checked theorem without confusing
  discovery and promotion.
- **Lean tractability:** **H** for the claim API and reflected examples;
  **M** for robust serialization and declaration lookup.
- **Campaign grouping:** **A -- finite formal-client closure** and
  **D -- discovery feedback**.

#### 4. Cyclic determinant/resultant naturality to the guarded Mahler limit

- **Repository anchors:** `theory202-cyclic-cover-theorem.json`,
  `theory202-resultant-identity.md`, `theory202-fk-mahler-theorem.json`,
  `theory202-cover-zero-guard.md`, and the three Theory203 cyclic Lean
  modules.
- **New formal premise:** polynomial functional calculus on the cyclic shift
  is a ring map; inflation along `M | N` intertwines every polynomial; the
  linear determinant/resultant orientation is exact, including the odd-cover
  sign hostile control.
- **Missing adapter/theorem:** add genuine Laurent evaluation through the
  shift unit, prove the characteristic polynomial uniformly, derive the
  finite Fourier product formula, stratify roots on/off the unit circle, and
  connect normalized log determinants to the source-scoped Mahler theorem.
- **Hostile/guard:** a unit-circle zero destroys the ordinary determinant;
  absolute values hide resultant orientation; finite quotient kernels are not
  automatically von Neumann kernels.
- **Benchmark impact:** strengthens factorization, prime-adjacent spectral
  observers, RDIC/L2 covers, and the analytic side of discrete-Lie.
- **Lean tractability:** **H** for Laurent/naturality/finite determinant;
  **L** for the analytic limit and determinant-class hypotheses.
- **Campaign grouping:** **A -- finite formal-client closure**, then
  **E -- trace-spectral completion**.

#### 5. From matching actions to a non-pointed annular TL/TLJ receiver

- **Repository anchors:** `theory202-annular-tl6.md`,
  `theory202-tlj-level-one.json`, `theory202-tube-completion-status.md`,
  `theory202-jones-tube-loss.json`, and the Theory203 matching/action/rotation
  Lean modules.
- **New formal premise:** perfect matchings are fixed-point-free involutions;
  reconnection is natural and idempotent; the basis action satisfies
  `e_i^2 = delta e_i`; rotation has a certified period and transports
  generators equivariantly.
- **Missing adapter/theorem:** prove distant commutation and adjacent TL braid
  relations on cyclic ports, reflect the finite noncrossing basis, construct
  the Jones--Wenzl/TLJ quotient, then build the first non-pointed level-two
  tube/bar client with its positive trace.
- **Hostile/guard:** a link-pattern module is not the annular category; a
  pointed tube is not the generic TLJ tube; a two-colour tensor toy is not a
  Bisch--Jones standard invariant.
- **Benchmark impact:** advances subfactor/Jones, the `K_7` tube target,
  Catalan/associahedral incidence, and braid/trace observers.
- **Lean tractability:** **H/M** for finite TL relations and enumeration;
  **L** for the analytic tube completion and standard invariant.
- **Campaign grouping:** **A -- finite formal-client closure**, then
  **E -- trace-spectral completion**.

#### 6. Positive trace versus derived trace-completion square

- **Repository anchors:** `theory202-trace-completion-separation.json`,
  `theory202-signed-envelope.md`, `theory202-tube-canonical-trace.md`,
  `theory202-a2-dl-trace-packet.json`, and
  `env-lean/EnvLean/TraceSupertraceSeparation.lean`.
- **New formal premise:** total trace and supertrace are evaluations of one
  trace polynomial, while a faithful positive trace cannot agree with a
  functional vanishing on the unit.  Characteristic two, even-only packets,
  and a nonfaithful zero functional delimit the theorem exactly.
- **Missing adapter/theorem:** construct a typed square from positive
  Hilbert/tube traces to signed graded or Lefschetz traces through an explicit
  signed envelope, and characterize the extra grading/completion data needed
  for the square rather than seeking a false equality.
- **Hostile/guard:** positivity is not cohomological cancellation;
  supertrace zero does not imply a zero object; higher-rank completion cannot
  be inferred from the two-dimensional separator.
- **Benchmark impact:** clarifies classic Hodge, Frobenius/Langlands, tube
  algebras, and spectral RDIC in one reusable no-go/completion packet.
- **Lean tractability:** **H** for finite graded trace algebra; **L** for
  C*- or von Neumann completions.
- **Campaign grouping:** **A -- finite formal-client closure** and
  **E -- trace-spectral completion**.

### P1. Use the cone kernel as a cross-lineage theorem generator

#### 7. Bounded-chain common spines and exact-triangle calculus

- **Repository anchors:** `theory184-secondary-filler-criterion.md`,
  `theory185-tetrahedral-synthesis.md`, `theory193-integration-synthesis.md`,
  and the Theory203 two-term cone modules.
- **New formal premise:** the concrete two-term cone already has genuine
  quotient homology, `H_2` as the induced-kernel, vanishing `H_0` under a
  surjectivity guard, and an Euler rank law.
- **Missing adapter/theorem:** generalize from degrees `1 -> 0` to bounded
  finite complexes; prove the long exact homology sequence, functoriality,
  cone-of-composite comparison, and a guarded octahedral/three-route packet.
  Then lift `SpineComparison` degreewise.
- **Hostile/guard:** equal Euler characteristics or graph `H_1` profiles do
  not imply a chain equivalence.  A common connected overlap is weaker than
  the split chain data in `SpineComparison`.
- **Benchmark impact:** gives object-per-dimension, Work2, ComparisonNerve,
  K7, Hodge-comparison, and condensed comparison a common exact residual
  language.
- **Lean tractability:** **M**.  Mathlib homological-complex infrastructure is
  available, but the direct finite model should remain as a regression
  control.
- **Campaign grouping:** **B -- higher relation and cone geometry**.

#### 8. Path-choice torsors and secondary cone classes

- **Repository anchors:** `theory202-path-replacement-map.md`,
  `theory202-rotation-relative-h1.md`,
  `theory196-choice-representation-synthesis.md`,
  and `env-lean/EnvLean/CommonSpineComparison.lean`.
- **New formal premise:** every valid common-spine path choice has identical
  image, kernel, cokernel, and cone-homology *dimensions*.
- **Missing adapter/theorem:** identify the affine space of retractions/path
  choices, express the difference of two choices as a cycle-valued map, and
  construct the secondary homotopy or obstruction comparing their actual
  induced maps.  Store this as a choice groupoid, not a preferred path.
- **Hostile/guard:** path replacement is not canonical.  Equality of ranks
  neither gives equality of maps nor a canonical isomorphism of proof paths.
- **Benchmark impact:** strengthens fold provenance, proof-fibre geometry,
  K7 support transport, and the categorical-Kahler choice problem.
- **Lean tractability:** **M/H** for the affine linear algebra; **M** for its
  higher-cell packaging.
- **Campaign grouping:** **B -- higher relation and cone geometry**.

#### 9. Spectral mapping cones as quantitative RDIC residuals

- **Repository anchors:** `theory182-RDIC-persistent-Laplacian.md`,
  `theory197-relation-laplacian.md`, `theory199-nonlinear-stability-frontier.json`,
  `theory202-tube-laplacian.md`, and the Theory203 cone kernel.
- **New formal premise:** cone homology already measures exactly killed,
  missed, and degree-zero residual directions.  Theory182--202 separately
  provide metric, persistent, trace, and tube Laplacian coordinates.
- **Missing adapter/theorem:** put compatible inner products on a finite
  mapping cone; prove the finite Hodge identification of zero modes with cone
  homology; retain the nonzero singular spectrum as a quantitative
  `distance-to-lift`; then compare ordinary dimension with RDIC trace rank.
- **Hostile/guard:** nonzero spectrum depends on the metric and normalization;
  trace rank is not incidence degree; a scalar Poincare gap does not perform
  nonlinear rounding to a building morphism.
- **Benchmark impact:** could make spectral search explanatory, provide a
  stability observer for discrete-Lie/superrigidity, and quantify K7/tube and
  Hodge comparison defects.
- **Lean tractability:** **M** for finite real inner-product spaces and zero
  modes; **L** for von Neumann spectra and nonlinear stability.
- **Campaign grouping:** **B -- higher relation and cone geometry** and
  **E -- trace-spectral completion**.

#### 10. Polynomial state sums as typed chain/trace observers

- **Repository anchors:** `typed-complex.md`, `theory-1.md`,
  `presentation-matrix-resolution-atlas.md`,
  `determinant-overlap-arithmetic-atlas.md`, and the Theory203 graph/trace
  kernels.
- **New formal premise:** the formal layer now has exact finite incidence,
  quotients, traces, and proof authority, but the original polynomial
  face-sum remains mostly outside the new kernel.
- **Missing adapter/theorem:** formalize the finite face-product/ambient-sum
  state sum over a commutative semiring; prove invariance for the stable local
  moves actually used; define its factorization and trace decategorifications;
  and record the kernel/cofiber when equal polynomials come from unequal
  complexes.
- **Hostile/guard:** equality of polynomial observers is not equivalence of
  incidence complexes, just as supertrace zero is not a zero object.
- **Benchmark impact:** reconnects the main poly lineage to the formalized
  fold, factorization, graph, and search machinery rather than leaving the
  new Lean core as an isolated late-stage island.
- **Lean tractability:** **H** for finite state sums and algebraic moves;
  **M** for a reusable quotient/rewrite semantics.
- **Campaign grouping:** **A -- finite formal-client closure**.

#### 11. Folded EML/ETP DAG homology

- **Repository anchors:** `theory187-eml-fifth-coherence.md`,
  `theory187-etp-fifth-operation.md`, `theory191-eml-dag-port.md`,
  `theory191-object-per-dimension-port.md`, and `typed-complex.md`.
- **New formal premise:** graph folds and common-spine cones can distinguish
  preserved shared cycles, killed histories, and missed target relations,
  while Theory187 already retains higher sharing histories without conflating
  analytic branches.
- **Missing adapter/theorem:** define a typed finite DAG whose nodes carry EML
  or general ETP operation signatures, make tree-to-DAG sharing a chain map,
  and prove a fold theorem separating evaluation preservation from sharing-
  history homology.  Extend from binary EML to multi-operation/multi-arity ETP
  schemas without materializing every term.
- **Hostile/guard:** a graph cycle is not an analytic identity; branch/domain
  conditions remain semantic labels; matching cone ranks do not prove two
  EML functions equal.
- **Benchmark impact:** directly strengthens EML, ETP, fold,
  object-per-dimension, compiler sharing, and the reflective grammar.
- **Lean tractability:** **M**.  The structural DAG theorem is finite and
  tractable; analytic EML evaluation should remain a guarded receiver.
- **Campaign grouping:** **B -- higher relation and cone geometry**.

#### 12. Jet--cotangent--ramification cone

- **Repository anchors:** `differential-constraint-atlas.md`,
  `cotangent-ramification-atlas.md`, `higher-jet-homological-sieve-atlas.md`,
  and the Jacobian--ramification--factorization front in
  `global-relation-complex-roadmap.md`.
- **New formal premise:** a two-term map now has a reusable kernel/cokernel
  and cone obstruction calculus; finite polynomial/Jacobian matrices are a
  natural client.
- **Missing adapter/theorem:** represent the linearized relation by its
  Jacobian/cotangent two-term complex; identify ramification kernel and
  obstruction cokernel; lift EML first jets; then test whether the Hessian is
  a secondary cone class under composition.
- **Hostile/guard:** a linearization is not the nonlinear solution space;
  vanishing Jacobian can mean ramification rather than equivalence; analytic
  branches and domains cannot be erased.
- **Benchmark impact:** joins EML, systems of equations, factorization,
  Kahler differentials, metric distortion, and the original object-per-
  dimension aspiration.
- **Lean tractability:** **H/M** for polynomial derivatives and finite
  cotangent presentations; **L** for global analytic/sheaf statements.
- **Campaign grouping:** **B -- higher relation and cone geometry**.

### P1. Rebuild discovery around executable composition

#### 13. Singular network response as a linear-relation cone

- **Repository anchors:** `astra-audit.md` opportunity E,
  `semantic-comparison-atlas.md`, `theory194-linear-relation-rank.md`, and the
  Theory203 graph/cone modules.
- **New formal premise:** finite kernels, images, quotients, and mapping cones
  are available independently of matrix invertibility.
- **Missing adapter/theorem:** construct the boundary potential/current linear
  relation by existential elimination; prove equivalence with Schur response
  when the interior block is invertible; prove associative staged
  composition; retain the internal-solution fibre as a cone residual at a
  singularity.
- **Hostile/guard:** signed singular networks are not automatically passive
  Lagrangian networks, and a well-defined relation is not a smooth response
  jet at the pole.
- **Benchmark impact:** gives the relation-first atlas a native singular
  client and links graph incidence, fold, response geometry, and exact
  constraint solving.
- **Lean tractability:** **H/M** over finite-dimensional fields.
- **Campaign grouping:** **C -- compositional discovery clients**.

#### 14. Grove substitution, partition residuals, and information loss

- **Repository anchors:** `astra-audit.md` opportunities A--D,
  `nested-grove-coherence-atlas.md`, `grove-plucker-information-atlas.md`, and
  `response-jet-forest-information-atlas.md`.
- **New formal premise:** the graph kernel can record expanded forest chains
  and comparison fibres; the authority kernel can keep enumerated candidates
  separate from theorems.
- **Missing adapter/theorem:** first classify exact response collisions by the
  least separating boundary partition; construct a common refinement for
  direct versus staged grove folds; then prove the conditional-covariance
  decomposition of Fisher-information loss on an actual parameter-
  independent forest map.  Classify where strong Rayleigh behavior survives.
- **Hostile/guard:** full response does not determine all grove partitions;
  marked grove measures need not be negatively dependent; coefficient
  matching is not a natural substitution bijection.
- **Benchmark impact:** advances polyhedral/fold geometry, Plucker and
  amplituhedron-adjacent charts, information residuals, and search's ability
  to infer missing hypotheses from counterexamples.
- **Lean tractability:** **M** for finite combinatorics and conditional finite
  probability; larger stability classification is **L/M**.
- **Campaign grouping:** **C -- compositional discovery clients**.

#### 15. Morse flow categories as geometric attachment clients

- **Repository anchors:** `astra-audit.md` opportunity G,
  `relative-handle-global-atlas.md`, `exact-cotangent-relation-atlas.md`, and
  the Work2 native-filler distinction.
- **New formal premise:** an incidence differential and its cone can now be
  checked without pretending they reconstruct the geometric filler.
- **Missing adapter/theorem:** build the four-critical-point Morse flow
  category for `cos(theta)+cos(phi)` on the torus; retain oriented
  zero-dimensional trajectories and compactified one-dimensional boundary
  strata; map its chain shadow into the finite graph kernel; compare two
  Morse choices by a continuation cone.
- **Hostile/guard:** `d^2=0` alone does not reconstruct compactification,
  gluing, framing, or bubbling control.  Delete one broken-trajectory endpoint
  while retaining the matrix as the required hostile twin.
- **Benchmark impact:** gives object-per-dimension and Work2 their clearest
  geometric relative-attachment client and opens Floer theory without
  claiming a Floer construction prematurely.
- **Lean tractability:** **M** for the finite Morse combinatorics; **L** for a
  sourced Floer-homotopy receiver.
- **Campaign grouping:** **C -- compositional discovery clients**.

#### 16. Formal-obligation-driven automata and recursive search

- **Repository anchors:** `theory183-three-automata-state-contract.json`,
  `theory184-foundry-automata-bridge.md`, `theory197-search-abductive.md`,
  `theory202-v3-search.json`, and `astra-audit.md` sections 2--3.
- **New formal premise:** `ConnectedChainCertificate`, `SpineComparison`,
  `TwoTermMap`, `ReflectedClaim`, and `RotationSystem` expose missing data as
  actual typed fields.  These fields are better grammar goals than a manually
  assigned similarity score.
- **Missing adapter/theorem:** compile unresolved structure fields and theorem
  premises into search states; permit constructors to discharge them;
  preserve ordered arguments, multiplicity, orientation, context, and
  authority; return a reconstructible obligation DAG and first hostile
  separator.  Measure new reach prospectively on withheld families.
- **Hostile/guard:** reject malformed or noncomposable paths before a higher-
  cell comparison; feature subsets are not routes; a filled metadata packet
  is not a proof; no bounded separator means only `unresolved`.
- **Benchmark impact:** this is the most direct self-catalytic use of the Lean
  campaign: formal schemas improve candidate generation, while exact local
  checkers retain promotion authority.
- **Lean tractability:** **H** for a small reflected grammar/checker; **M** for
  atlas-scale orchestration.
- **Campaign grouping:** **D -- proof-bearing discovery feedback**.

### P2. Reopen analytic and benchmark fronts through the new exact core

#### 17. Regular-cover and nonabelian `L^2` determinant/torsion ladder

- **Repository anchors:** `theory199-l2-betti.md`,
  `theory200-governance-residuals.json`,
  `theory201-successor-residuals.json`, and
  `theory202-laurent-l2-panel.json`.
- **New formal premise:** graph chain ranks and finite cyclic functional
  calculus are now kernel-checked algebraic models; the `PSL_2(Z)`
  `b_1^(2)=1/6` and circle-cover computations remain exact external clients.
- **Missing adapter/theorem:** formalize finite regular-cover chain
  functoriality, then construct one Bass `C_2*C_3` normal residual tower;
  define closed Laplacians and trace spectral distributions; state and verify
  determinant-class and heat-kernel guards before `L^2` torsion.
- **Hostile/guard:** finite quotient kernel is not `L^2` kernel; Mahler measure
  one is not acyclicity; an operator determinant is not chain torsion.
- **Benchmark impact:** a major RDIC/discrete-Lie advance and a common bridge
  to factorization and subfactor trace spectra.
- **Lean tractability:** **H/M** for finite covers and chain identities;
  **L** for von Neumann approximation and determinants.
- **Campaign grouping:** **E -- trace-spectral completion**.

#### 18. Standard-invariant spectral RDIC beyond Jones-polynomial loss

- **Repository anchors:** `theory200-planar-standard-invariant-panel.json`,
  `theory200-governance-residuals.json`, `theory202-tube-fuss-panel.json`, and
  `theory202-jones-tube-loss.json`.
- **New formal premise:** the TL matching action supplies a formal finite
  generator layer, while the trace-separation theorem explains why a scalar
  closure trace cannot recover the graded/tube object.
- **Missing adapter/theorem:** construct a native non-pointed TLJ tube/bar
  complex and one genuine Bisch--Jones Fuss--Catalan standard invariant;
  attach incidence-resolved trace spectral measures; compare the amenable TLJ
  control with a nonzero first-`L^2`-Betti Fuss control.
- **Hostile/guard:** principal graph and Jones polynomial are lossy observers;
  positivity, categorification, and tube analytic completion are independent
  obligations.
- **Benchmark impact:** unifies Catalan incidence, object-per-dimension,
  subfactor `L^2` homology, spectral RDIC, braid closure, and K7 transport.
- **Lean tractability:** **M** for planar generators and finite bar chains;
  **L** for the standard invariant and analytic completion.
- **Campaign grouping:** **E -- trace-spectral completion**.

#### 19. Equivariant psRDIC and quantitative superrigidity

- **Repository anchors:** `theory199-groupoid-enriched-psrdic-definition.json`,
  `theory199-superrigidity-native-filler-ladder.json`,
  `theory199-nonlinear-stability-frontier.json`, and
  `theory199-governance-residuals.json`.
- **New formal premise:** the finite cone kernel cleanly separates local
  observer vanishing, formal attachment, and native filling; graph incidence
  also supplies the linear zero-mode model for link expansion.
- **Missing adapter/theorem:** instantiate a finite `A_2` apartment-overlap
  complex with Cartan/cross-ratio defects; define the gauge-quotiented defect
  energy; prove a finite local spectral coercivity statement; identify the
  additional measurability, overlap-to-global, field/place, and ambient-
  algebraicity obligations for a genuine extension.
- **Hostile/guard:** a map on one apartment is not a building morphism; small
  scalar energy is not nonlinear rounding; local compatibility is not a
  native ambient representation.
- **Benchmark impact:** the best targeted continuation of the discrete-Lie
  benchmark and a stringent test of spectral cone search.
- **Lean tractability:** **M** for finite buildings and linear coercivity;
  **L** for measurable boundary maps and superrigidity.
- **Campaign grouping:** **E -- trace-spectral completion** and
  **F -- guarded external benchmarks**.

#### 20. Condensed-perfectoid completion through cyclic and cone diagrams

- **Repository anchors:** `theory190-condensed-duality-residuals.json`,
  `theory195-solid-finite-free-residuals.md`,
  `theory198-condensed-cubical-comparison.json`, and
  `theory202-benchmark-halo.json`.
- **New formal premise:** cyclic inflation is functorial along finite towers,
  and bounded mapping cones can express the finite-level comparison defect.
  Earlier campaigns already provide exact finite-free, perfect, strict-pro,
  and cubical controls.
- **Missing adapter/theorem:** construct an inverse-system chain map whose
  finite cones are compatible; distinguish limit, derived-limit, completion,
  and solidification residuals; then attempt one native uniform perfectoid
  comparison under stated boundedness/nuclearity hypotheses.
- **Hostile/guard:** finite-level commutation does not imply completed
  commutation; bijective characteristic-`p` Frobenius does not manufacture an
  untilt; unbounded products require a source theorem.
- **Benchmark impact:** reactivates the currently inactive condensed-
  perfectoid halo through a concrete finite-to-completed obstruction rather
  than another broad analogy.
- **Lean tractability:** **M** for inverse diagrams and finite cones; **L** for
  solid/analytic-ring and perfectoid comparison.
- **Campaign grouping:** **F -- guarded external benchmarks**.

#### 21. Ramified Weil--Deligne and geometric Langlands completion ladder

- **Repository anchors:** `theory202-weil-constructor-status.json`,
  `theory202-unramified-satake-weil-square.json`,
  `theory202-a2-dl-trace-packet.json`,
  `theory202-affine-sheaf-status.json`, and
  `theory201-successor-residuals.json`.
- **New formal premise:** the unramified Weil/Satake square and finite A2
  trace/count packets have exact finite algebra, while trace authority and
  cyclic actions are now formalized separately from source-scoped geometry.
- **Missing adapter/theorem:** build, in order, a tame ramified
  Weil--Deligne object with monodromy `N`; a nontrivial `SL_2` packet with
  component-group action; the full `GL_3(F_q)` action on Coxeter A2
  Deligne--Lusztig cohomology; then an affine-flag sheaf-convolution functor
  and a local-shtuka receiver.  Each stage should expose the next cone.
- **Hostile/guard:** Satake class is not general LLC; Gauss sum needs additive
  character and measure conventions; point count is not the representation;
  Soergel `K_0` is not a derived sheaf category; finite Hecke is not affine.
- **Benchmark impact:** gives the Langlands continent a disciplined native-
  completion ladder and multiple formal finite controls.
- **Lean tractability:** **M** for a finite tame Weil--Deligne algebra core;
  **L** for DL cohomology, sheaf convolution, and shtukas.
- **Campaign grouping:** **F -- guarded external benchmarks**.

#### 22. Classic Hodge cycle-pass as a typed cone obstruction

- **Repository anchors:** `theory194-non-tate-cycle-firewall.json`,
  `theory197-cycle-hodge-separation.json`,
  `theory197-hodge-lift-residual.md`,
  `theory202-trace-separation.md`, and the Chow/Hodge typed coordinates from
  Theory195--197.
- **New formal premise:** exact kernels/cokernels can now hold the failure of a
  candidate cycle map, and the trace kernel prevents Frobenius or Lefschetz
  cancellation from being misread as positive Hilbert evidence.
- **Missing adapter/theorem:** choose one explicit finite-dimensional cycle-
  class presentation, define the algebraic-cycle source and Hodge target as a
  chain map, compute its cone, and make the unresolved class a named
  cokernel element with symmetry, filtration, and positivity data.  Search
  may then ask for a correspondence that kills that specific element.
- **Hostile/guard:** matching Betti/Hodge vectors, supertrace identities, or
  a Tate-looking finite-field trace do not construct an algebraic cycle;
  source-scoped standard conjectures remain source scoped.
- **Benchmark impact:** turns the classic Hodge gap from a topic label into a
  precise construction problem that can accept future Chow, toric, Schubert,
  or correspondence adapters.
- **Lean tractability:** **M** for finite graded linear algebra and cone
  bookkeeping; **L** for the geometric cycle construction.
- **Campaign grouping:** **F -- guarded external benchmarks**.

#### 23. Factorization/primality through carry and resultant complexes

- **Repository anchors:** `theory189-binomial-defect-complex.json`,
  `theory191-kummer-carry-ranks.json`, `theory197-prime-operator-frontier.md`,
  `theory202-cyclic-resultant-factorization.json`, and
  `theory202-prime-line-guard.md`.
- **New formal premise:** cyclic polynomial evaluation and determinant
  factorization are formal; resultant orientation is fixed; earlier exact
  work identifies the first nonzero binomial-defect coefficient with the
  least prime divisor and separates verification from construction.
- **Missing adapter/theorem:** construct a multiplicity-aware arithmetic
  chain complex whose local fibres are Kummer carry/divisor packets and whose
  cyclic spectral observer is a resultant; prove its CRT/localization law;
  compare its thermal grading with the Bost--Connes chart without erasing
  certificate-construction cost.
- **Hostile/guard:** resultant factorization is not an integer primality test;
  bounded digits collide on primes and composites; a fast verifier is not an
  efficient factor constructor.
- **Benchmark impact:** gives the main factorization/prime/poly line a richer
  exact geometry and a legitimate spectral bridge, even if no complexity
  breakthrough occurs.
- **Lean tractability:** **H/M** for finite carries, CRT, and determinants;
  **L** for prime asymptotics or algorithmic complexity.
- **Campaign grouping:** **F -- guarded external benchmarks**.

## Suggested campaign grouping

The themes should not be attempted as one flat backlog.  Five coherent
campaigns expose dependencies while leaving room for discovery.

| Campaign | Core themes | Closure criterion |
|---|---|---|
| **A. Finite formal-client closure** | 1, 3, finite parts of 4--6, 10 | At least one external exact client is rebuilt by a reflected Lean checker, exported with authority, and re-imported into the atlas without status inflation. |
| **B. Higher relation and cone geometry** | 2, 7--12 | One genuine two-cell or bounded-complex lift is constructed; one nonliftable hostile twin is retained; the residual is searchable. |
| **C. Compositional discovery clients** | 13--16 | Search generates at least one candidate from executable constructors rather than a supplied row, and native mathematics proves or refutes it. |
| **E. Trace-spectral completion** | analytic part of 4--6, 9, 17--19 | One finite-to-analytic comparison states every determinant/trace/metric guard and closes one previously named residual without extrapolating to higher rank. |
| **F. Guarded external benchmarks** | 20--23 | Each benchmark receives one explicit map and one named cone/cokernel or native filler request; no campaign score substitutes for the missing geometry. |

The best immediate combined campaign is **A plus the first half of B**:
native `K_7/TL_6` certificate generation, authority-aware publication,
finite cyclic and TL relation closure, and the facet-to-tube lift attempt.
It has the highest ratio of reusable theorem infrastructure to source-heavy
new mathematics.  Its results would then make campaigns C, E, and F less
speculative.

## Coverage and non-repetition audit

The catalog subsumes every Theory202 successor residual:

- Bass and Laurent determinant approximation: themes 4 and 17;
- generic annular TL, non-pointed TLJ, and native Fuss--Catalan: themes 5 and
  18;
- K7 facet-to-tube lifting: theme 2;
- ramified Weil--Deligne and nontrivial local packet: theme 21;
- full A2 Deligne--Lusztig action, affine sheaf convolution, and local
  shtukas: theme 21;
- higher-rank trace completion: themes 6, 17, and 19.

It also assigns each Astra opportunity a construction rather than repeating
the recommendation: higher grove partitions, substitution, information
residuals, and negative dependence enter theme 14; singular response enters
theme 13; the independent arithmetic benchmark enters themes 16 and 23; and
Morse/Floer attachments enter theme 15.

Finally, the roadmap's three transversals are represented explicitly:

- descent--fold--residual: themes 7, 8, 11, 17, and 20;
- Jacobian--ramification--factorization: themes 12 and 23;
- coherence--integration--dynamics: themes 2, 9, 14, 15, and 18.

The creative step is not the topic list.  It is the reuse of a small number
of newly formalized obligations--certificate, chain map, cone, trace
envelope, rotation system, and claim authority--as generators of precise
questions across otherwise different charts.  That is the strongest route
from Theory203's selective formalization to a more self-catalytic global
relation complex.

#!/usr/bin/env python3
"""Publication vocabulary for Theory 167.

This module is deliberately declarative.  It records the strongest licensed
statements of the campaign and, just as importantly, the residuals that stop
them from being silently promoted into global theorems.
"""

PHASES = (
    ("governance", 9621, 9628),
    ("partial-action-HDA", 9629, 9648),
    ("HodgePDCompletion", 9649, 9674),
    ("semistable-Hodge-clients", 9675, 9704),
    ("affine-A2", 9705, 9720),
    ("infinite-arithmetic", 9721, 9734),
    ("weighted-tree-context", 9735, 9752),
    ("counterfactual-search", 9753, 9768),
    ("integration-publication", 9769, 9780),
)

GUARDS = (
    "carrier", "coefficient", "degree", "branch", "orientation",
    "locality", "authority", "quantifier", "scale", "receiver",
    "stratum", "level", "variance", "metric", "address",
    "analytic-domain", "bit-complexity", "source-status", "global-sign",
    "completion", "controller", "history",
)

# name, inputs, output, authority, retained residual
RESULTS = (
    ("OccurrenceZeroSmashMonoid", ("NamedOccurrences", "PartialToggles"),
     "TensorFiveMapWithZero", "family-proved", "prime addresses retained"),
    ("IntervalTranslationMonoid", ("ExponentInterval", "AnonymousToggle"),
     "BoundedTranslationWithZero", "family-proved", "named occurrences forgotten"),
    ("EquitableLinearDescent", ("OccurrenceAction", "ExponentFibres"),
     "WeightedExponentAction", "family-proved", "not an automaton congruence"),
    ("MinimalFibreController", ("OccurrenceAction", "ExponentMap"),
     "ExactCascadeController", "family-proved", "formal product is larger than valid graph"),
    ("PartialTraceHDA", ("IndependentPartialToggles",),
     "CubicalConcurrencyCarrier", "family-proved", "not a Peiffer or Koszul identification"),
    ("IntegralBooleanOrientation", ("ProperBooleanBoundary", "IntegralCoefficients"),
     "TopSignLine", "family-proved", "canonical generator remains absent"),
    ("HodgePDCompletionPilot", ("FiniteCDGA", "DegenerateCyclicPairing", "AdaptedSplitting"),
     "AcyclicDualPairExtension", "finite-exact", "tested pilot, not a general functor"),
    ("RadicalPDQuotient", ("HodgePDCompletionPilot",),
     "NondegenerateDifferentialPDQuotient", "finite-exact", "quotient loses acyclic radical"),
    ("SpecialPropagator", ("AdaptedSplitting", "PairingTwist"),
     "ContractingHomotopyPacket", "finite-exact", "integral and characteristic-two guards"),
    ("ResponseCoboundary", ("NilpotentResponse", "SpecialPropagator"),
     "SplitTriangularLift", "finite-exact", "telemetry is not nonzero cohomology"),
    ("RestrictedGaugeCechClass", ("TwoChartResponse", "RestrictedGaugeCoefficient"),
     "RelativeSurvivor", "finite-exact", "dies for the full gauge coefficient"),
    ("TwoParameterPlumbing", ("TwoNodes", "FormalParameters"),
     "SemistableDiagonalTrait", "source-backed-model", "bounded local family only"),
    ("TwoNodeMonodromyPacket", ("TwoParameterPlumbing", "BranchCycles"),
     "CommutingNilpotentsAndDiagonalSum", "finite-exact", "not a derived nearby functor"),
    ("GraphResidueWeightComparison", ("NormalizationComplex", "ResidueComplex", "DualGraph"),
     "ExplicitChainMapPacket", "source-backed-model", "standard curve theorem supplies global language"),
    ("AffineA2StarAction", ("LatticeStar", "GL3F2"),
     "GenuineRadiusOneAction", "finite-exact", "radius-one client only"),
    ("SteinbergApartmentOrientation", ("ProjectiveLink", "CoordinateApartment"),
     "IntegralTopHomologySign", "finite-exact", "not an affine Satake category"),
    ("FiniteIwahoriHeckePacket", ("Chambers", "PanelAdjacency"),
     "QuadraticBraidOperators", "finite-exact", "finite residue quotient"),
    ("ArithmeticShiftCstarCarrier", ("PositiveIntegerHilbertBasis", "MultiplicationShifts"),
     "ToeplitzTypeCstarSystem", "family-proved", "not universal Bost--Connes"),
    ("ArithmeticGibbsKMS", ("LogHamiltonian", "BetaGreaterThanOne"),
     "InfiniteKMSState", "family-proved", "no phase classification or prime theorem"),
    ("FactorObserverFirewall", ("ArithmeticShiftCstarCarrier", "MobiusObserver"),
     "OptionalFactorSidecar", "family-proved", "observer remains factor-dependent"),
    ("WeightedTreeSemantics", ("RankedColouredOperations", "PlanarTrees"),
     "ExactTypedEvaluation", "finite-family-exact", "support forgets weights"),
    ("ContextComposition", ("OneHoleContexts", "TypedGrafting"),
     "ResidualAction", "finite-family-exact", "context is not physical sharing"),
    ("HodgeTreeTransferPilot", ("SpecialPropagator", "DecoratedTrees"),
     "SignedLowArityTransfer", "finite-exact", "not a general A-infinity transfer theorem"),
    ("AssociahedralTreeIncidence", ("BinaryTrees", "Rotations"),
     "EnumeratedFaceCoherence", "finite-exact", "bounded arities"),
    ("TypedTreeDAGFold", ("RepeatedTypedSubtrees", "CopyProvenance"),
     "SemanticsPreservingSharing", "finite-exact", "folding requires typed decorated equality"),
    ("CounterfactualSearchAction", ("NativeClients", "PartialSearchActions"),
     "ReachableSearchHDA", "designed-benchmark", "single fixed client family"),
    ("PartialMooreQuotient", ("ReachableSearchHDA", "OutcomeColours"),
     "MinimalColouredBehaviourQuotient", "finite-exact", "not a syntactic monoid"),
    ("ControllerPortabilityFailure", ("TrainingMinimalWord", "HeldOutBranchClient"),
     "TypedNegativeWitness", "native-negative", "one leave-one-client-out fixture"),
)

ALTERNATIVES = (
    ("NamedOrAnonymousToggle", ("OccurrenceAction",), "TwoLossProfiles"),
    ("CubicalOrKoszulReading", ("BooleanCarrier",), "CoefficientTypedReadings"),
    ("ExtensionOrRadicalQuotient", ("DegenerateCyclicCDGA",), "CommonPDTarget"),
    ("RestrictedOrFullGauge", ("ResponseCechObject",), "CoefficientRelativeCohomology"),
    ("GraphOrResidueOrWeight", ("TwoNodeDegeneration",), "ChainComparedPackets"),
    ("SphericalResidueOrAffineStar", ("A2LocalGeometry",), "AddressedLocalModels"),
    ("FiniteCutoffOrInfiniteCore", ("ArithmeticDynamics",), "CompatibleKMSDiagnostics"),
    ("SupportOrWeightedTreeOrContextOrDAG", ("OperationSyntax",), "ResolutionLadder"),
    ("OracleOrTrainingWordOrTypedSchedule", ("SearchClientFamily",), "ControllerAlternatives"),
)

OPEN = (
    ("HistoricalActionIncidence", ("PartialTraceHDA", "Theory166OrientationTorsors"),
     "NativeSourceHigherCells", "source neighbouring-cell diagrams"),
    ("FunctorialHodgePDCompletion", ("HodgePDCompletionPilot",),
     "GeneralGuardedAdapter", "general existence, naturality, and positivity"),
    ("ClassicHodgeCyclePass", ("GraphResidueWeightComparison", "HodgePDCompletionPilot"),
     "ArbitraryAlgebraicCycles", "global cycle construction and rationality"),
    ("DerivedGlobalNearbyCycles", ("TwoParameterPlumbing",),
     "NearbyFunctorAndLMHS", "global family, sheaves, and comparison theorems"),
    ("ThickAffineAndSatake", ("AffineA2StarAction", "FiniteIwahoriHeckePacket"),
     "BruhatTitsSatakePacket", "unbounded building and categorical convolution"),
    ("GlobalLanglands", ("ThickAffineAndSatake",),
     "ReciprocityComparison", "global automorphic and Galois categories"),
    ("UniversalBostConnes", ("ArithmeticShiftCstarCarrier", "ArithmeticGibbsKMS"),
     "BCSymmetryBreakingSystem", "full algebra, symmetry, and phase diagram"),
    ("PrimeAsymptotics", ("ArithmeticGibbsKMS", "FactorObserverFirewall"),
     "PrimeDistribution", "analytic continuation and cancellation"),
    ("EfficientIntegerFactorization", ("FactorObserverFirewall",),
     "PolynomialBitAlgorithm", "factor recovery remains absent"),
    ("CompleteWeightedRewriteTheory", ("WeightedTreeSemantics", "ContextComposition"),
     "SemanticTreeCongruence", "unbounded arity and analytic branch semantics"),
    ("GeneralHomotopyTransfer", ("HodgeTreeTransferPilot",),
     "CyclicAInfinityTransfer", "all Stasheff identities and naturality"),
    ("PortableSearchController", ("CounterfactualSearchAction",),
     "CrossClientPolicy", "prospective diverse client family"),
    ("SpectralSearchController", ("ReachableSearchHDA",),
     "AdaptiveSpectralPolicy", "causal prospective advantage"),
)

SCHEMAS = (
    ("PartialActionSchema", ("TypedState", "PartialGenerator"), "ActionHDA", "undefinedness retained"),
    ("EquitableDescentSchema", ("FineAction", "WeightedFibres"), "LinearQuotient", "not set descent"),
    ("HodgePDCompletionSchema", ("CyclicComplex", "AdaptedSplitting"), "GuardedCompletion", "pilot domain only"),
    ("SemistableDiagonalSchema", ("MultiParameterPlumbing", "DiagonalTrait"), "MonodromySum", "curve model"),
    ("ApartmentRepresentationSchema", ("LocalBuilding", "ApartmentOrbit"), "OrientationModule", "bounded locality"),
    ("KMSCompletionSchema", ("ShiftCore", "TraceClassGibbs"), "KMSState", "beta and domain guarded"),
    ("WeightedContextSchema", ("TypedTree", "OneHoleContext"), "ContextResidual", "decorations retained"),
    ("TreeDAGFoldSchema", ("DecoratedSubtreeEquality", "CopyPort"), "SharedDAG", "provenance retained"),
    ("CounterfactualSearchSchema", ("NativeClient", "PartialActionAlphabet"), "ProposalQueue", "no automatic promotion"),
)

SEPARATORS = (
    "equitable descent != automaton congruence",
    "cascade != equivalence",
    "HDA != Peiffer != Koszul",
    "raw determinant != homological sign",
    "response telemetry != nonzero cohomology",
    "support != weighted semantics",
    "HodgePD finite adapter != classical Hodge",
    "bounded semistable model != global derived nearby cycles",
    "radius-one affine star != Satake or Langlands",
    "beta-greater-than-one KMS != universal Bost--Connes",
    "Moore quotient != syntactic monoid or portable controller",
    "search != proof authority",
)

__all__ = [
    "PHASES", "GUARDS", "RESULTS", "ALTERNATIVES", "OPEN", "SCHEMAS",
    "SEPARATORS",
]

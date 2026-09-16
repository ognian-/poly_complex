#!/usr/bin/env python3
"""Publication catalog for Theory 165."""

PHASES = (
    ("governance", 9381, 9388),
    ("equivariant-kernel", 9389, 9408),
    ("three-chart-descent", 9409, 9428),
    ("nodal-specialization", 9429, 9444),
    ("affine-Hecke", 9445, 9460),
    ("signed-arithmetic-dynamics", 9461, 9484),
    ("validation", 9485, 9496),
)

GUARDS = (
    "carrier", "coefficient", "degree", "branch", "orientation", "locality",
    "authority", "quantifier", "scale", "receiver", "stratum", "level",
    "variance", "metric", "address", "analytic-domain", "bit-complexity",
)

# name, inputs, output, status, retained residual
RESULTS = (
    ("YoungOrbitKernel", ("OccurrenceFlags", "ColourYoungSubgroup"), "AugmentationKernelFamily", "family-proved", "modular extension data absent"),
    ("YoungKostkaDecomposition", ("AugmentationKernelFamily", "CharacteristicZero"), "ProductSpechtMultiplicities", "family-proved", "basis not canonical"),
    ("DeterminantKernelHomology", ("RepeatedOccurrenceKernel",), "ProductSignTopLine", "family-proved", "chain kernel remains larger"),
    ("TripleCechDescent", ("ThreeRationalCharts", "DegreeBudget"), "BoundedCechCohomology", "finite-exact", "not unrestricted sheaf cohomology"),
    ("TransitionTwoJetCocycle", ("MobiusChartTransitions",), "CoordinateJacobianHessianCocycle", "finite-exact", "selected finite overlap"),
    ("CovariantCurvatureTransport", ("PulledBackSquareObservable",), "ChartIndependentEdgeWeights", "finite-exact", "same-formula transport fails"),
    ("CoefficientDomainWall", ("RationalEvaluation",), "GoodPrimeRankPacket", "finite-exact", "characteristics two three five excluded"),
    ("NodalSpecializationClient", ("LocalFamilyXYEqualsT",), "VanishingCycleKernel", "finite-exact", "global nearby functor absent"),
    ("RelativeVariationIsomorphism", ("RelativeInterval", "NormalizationBranches"), "BranchDifferenceLine", "finite-exact", "orientation choice retained"),
    ("GerstenVariationPort", ("BranchDivisor", "VanishingLoop"), "CommonSignedLine", "guarded-comparison", "regulator absent"),
    ("AffineA2WindowModel", ("AffinePermutations",), "ThinAlcoveApartment", "finite-exact", "not a thick building"),
    ("AffineHeckeRegularAction", ("ThinAlcoveApartment", "ParameterQ"), "HeckeOperators", "finite-exact", "Satake category absent"),
    ("OccurrenceWeylRetraction", ("OccurrenceA2", "AffineA2WindowModel"), "FiniteWeylLink", "finite-exact", "lattice action absent"),
    ("AtlasEndpointCycleFamily", ("HigherIncidence", "CanonicalEndpoints"), "ThirtyEightSignedSidecars", "exact-finite-reconstructed", "semantic orientation not inferred"),
    ("SparseAtlasHodge", ("ThirtyEightSignedSidecars",), "CertifiedSparseDiagnostics", "finite-exact", "bounds not complete spectra"),
    ("MultiplicationShiftSemigroup", ("FiniteSupportIntegers",), "PartialCutoffShifts", "finite-exact", "cutoff leakage retained"),
    ("FormalLogEnergy", ("PrimeExponentWords", "MultiplicationShifts"), "EnergyDerivation", "finite-exact", "analytic generator not closed"),
    ("CyclotomicCovariance", ("RationalPhaseResidues", "MultiplicationShifts"), "CovariantPhaseAction", "finite-exact", "C-star completion absent"),
    ("FiniteDirichletTrace", ("FormalLogEnergy",), "RationalPartitionSums", "finite-exact", "infinite convergence separate"),
    ("MobiusDirichletInverse", ("DivisorIncidence", "FactorComplexParity"), "ConvolutionUnit", "finite-exact", "no cancellation bound"),
    ("FactorHeatSupertrace", ("FactorComplexHodge",), "MobiusReceiver", "source-bounded-standard", "analytic family not constructed"),
    ("BostConnesAdjacentGateway", ("MultiplicationShiftSemigroup", "CyclotomicCovariance", "FormalLogEnergy"), "FiniteArithmeticDynamics", "guarded-gateway", "not the full Bost-Connes system"),
    ("ExplicitCarrierComplexityNegative", ("CutoffIntegerCarrier",), "ExponentialBitSizeWitness", "native-negative", "succinct schema remains open"),
)

ALTERNATIVES = (
    ("OrbitStabilizerOrYoungRule", ("ColourFlags",), "KernelMultiplicityPacket"),
    ("CechCochainOrDualChain", ("BoundedDescent",), "SameFiniteRanks"),
    ("RelativeIntervalOrQuotientCircle", ("NodalBranches",), "VanishingLine"),
    ("WindowOrGalleryModel", ("AffineA2",), "SameThinApartment"),
    ("PrimeWordOrRealLog", ("IntegerEnergy",), "AdditiveEnergyReceiver"),
    ("MobiusRecurrenceOrEuler", ("DivisorIncidence",), "MobiusReceiver"),
    ("DenseOrSparseFiniteOperator", ("SignedBoundary",), "ExactHodgeDiagnostics"),
    ("FiniteTruncationOrVirtualSchema", ("ArithmeticDynamics",), "ImplementationCarrier"),
)

# name, inputs, output, missing bridge
OPEN = (
    ("ModularEquivariantKernel", ("YoungOrbitKernel",), "IntegralModularDecomposition", "extension and torsion data"),
    ("UnboundedSheafDescent", ("TripleCechDescent",), "SheafCohomology", "cover and unrestricted section theorem"),
    ("DerivedNearbyCycles", ("NodalSpecializationClient",), "NearbyCycleFunctor", "derived comparison and global family"),
    ("MetricSpecialization", ("NodalSpecializationClient",), "QuantitativeCollapseTheorem", "controlled metric comparison"),
    ("ThickAffineBuilding", ("AffineA2WindowModel",), "BuildingGeometry", "thickness and residues"),
    ("SatakeLanglands", ("AffineHeckeRegularAction",), "ParameterCorrespondence", "categories and reciprocity"),
    ("LatticeRigidity", ("OccurrenceWeylRetraction",), "DiscreteLieRigidity", "lattice action and boundary theory"),
    ("SemanticAtlasOrientation", ("AtlasEndpointCycleFamily",), "MeaningfulTwoMorphisms", "source semantic orientation"),
    ("FullBostConnes", ("BostConnesAdjacentGateway",), "CstarDynamics", "completion and covariance theorem"),
    ("KMSClassification", ("BostConnesAdjacentGateway",), "EquilibriumPhases", "analytic states and symmetry breaking"),
    ("PrimeAsymptotics", ("MobiusDirichletInverse",), "PrimeDistribution", "analytic continuation and cancellation"),
    ("EfficientIntegerFactorization", ("ExplicitCarrierComplexityNegative",), "PolynomialBitAlgorithm", "succinct access without factor oracle"),
    ("ClassicHodgeCyclePass", ("GerstenVariationPort", "TripleCechDescent"), "ArbitraryHodgeCycles", "global algebraicity and cycle-class surjectivity"),
    ("CategoricalKahlerComparison", ("TransitionTwoJetCocycle", "DerivedNearbyCycles"), "DaggerComparison", "global categorical construction"),
    ("CondensedPerfectoidBaseChange", ("CoefficientDomainWall",), "SolidPerfectoidComparison", "derived solidification and base change"),
)

SCHEMAS = (
    ("YoungAugmentationSchema", ("EquivariantFlagMap",), "IsotypicKernel", "coefficient guard"),
    ("TripleCechJetSchema", ("Charts", "Overlaps", "TwoJets"), "DescentResidual", "degree budget"),
    ("RelativeVariationSchema", ("Specialization", "Normalization"), "VanishingReceiver", "local only"),
    ("AffineHeckeSchema", ("CoxeterApartment", "Parameter"), "RegularHeckeAction", "thin scope"),
    ("EndpointCycleSchema", ("Incidence", "Endpoints"), "BoundaryOrRefusal", "semantic authority separate"),
    ("SparseCertificateSchema", ("VerifiedBoundary",), "CertifiedHodgeDiagnostic", "certificate not full spectrum"),
    ("ArithmeticDynamicsSchema", ("SemigroupShift", "Energy", "Phase"), "FiniteDynamicsGateway", "completion separate"),
    ("DirichletSupertraceSchema", ("GradedFactorCarrier",), "MobiusTrace", "asymptotics separate"),
    ("AnalyticAlgorithmicFirewallSchema", ("FiniteIdentity",), "TypedOpenHorn", "no inference across authority"),
    ("ProspectiveAblationSchema", ("FrozenMask", "NativeClient"), "ExternalReviewQueue", "zero automatic promotion"),
)

__all__ = ["PHASES", "GUARDS", "RESULTS", "ALTERNATIVES", "OPEN", "SCHEMAS"]

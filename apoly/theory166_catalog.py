#!/usr/bin/env python3
"""Publication catalog for Theory 166."""

PHASES=(
 ("governance",9501,9508),("semantic-orientation",9509,9528),
 ("integral-modular-Young",9529,9552),("multi-node-nearby",9553,9576),
 ("thick-spherical-building",9577,9592),("finite-KMS-arithmetic",9593,9608),
 ("validation",9609,9616),
)
GUARDS=("carrier","coefficient","degree","branch","orientation","locality","authority",
        "quantifier","scale","receiver","stratum","level","variance","metric","address",
        "analytic-domain","bit-complexity","source-status","global-sign")
RESULTS=(
 ("SemanticOrientationLine",("EndpointUnitCycle","NativeSourceAuthority"),"GuardedOrientationTorsor","native-semantic-audit","no canonical generator"),
 ("OrientationWithholding",("FrontierOrSeparatorCell",),"TypedRefusal","native-negative","combinatorial line retained"),
 ("IntegralYoungKernel",("OccurrenceFlags","ExponentFlags","Z"),"FreeAugmentationKernelComplex","family-proved","not semisimple"),
 ("OrbitSplittingCriterion",("TransitiveGSet","CoefficientRing"),"UnitOrbitSizeCriterion","family-proved","extension retained when nonsplit"),
 ("ModularYoungExtension",("OrbitSize","Prime"),"SplitOrNonsplitAugmentation","family-proved","not a Specht decomposition"),
 ("IntegralDeterminantHomology",("IntegralYoungKernel",),"TorsionFreeProductSignLine","family-proved","chain kernel remains larger"),
 ("YoungBaseChange",("IntegralDeterminantHomology","Fp"),"ModularTopLine","family-proved","sign trivializes in characteristic two"),
 ("ThreeCoverCechTotal",("BarbellGraph","ThreeSubgraphs"),"RankTwoGlobalH1","finite-exact","finite graph model"),
 ("TwoNodeSpecialization",("BarbellGraph","PathGraph"),"RankTwoVanishingKernel","finite-exact","not a derived functor"),
 ("TwoNodeVariation",("VanishingPair","BranchDifferencePair"),"EquivariantIdentityComparison","finite-exact","local graph scope"),
 ("TwoResidueGerstenPort",("TwoNodeVariation",),"RankTwoResiduePacket","guarded-comparison","global regulator absent"),
 ("ThickSphericalA2",("PG2q",),"ProjectiveIncidenceBuilding","finite-family-exact","q=2,3,5 clients"),
 ("SteinbergApartmentSpan",("ProjectiveFrames","IncidenceGraph"),"TopH1OfRankQCube","source-plus-finite","spherical only"),
 ("IncidenceHeckeIdentity",("PointLineIncidence",),"GramAndChamberHeckeLaws","finite-exact","not Satake"),
 ("ThinThickApartmentAdapter",("AffineA2Apartment","SphericalA2Building"),"CommonHexagonType","guarded-adapter","ambient geometries differ"),
 ("FiniteMatrixKMS",("MatrixUnits","GibbsWeights"),"ExactKMSState","finite-exact","no thermodynamic limit"),
 ("TruncatedShiftKMS",("PartialMultiplicationShift","GibbsState"),"ExactBoundaryAwareKMS","finite-exact","finite partial isometry"),
 ("VirtualArithmeticCore",("BinaryIndex","Shift","Phase","FormalEnergy"),"SuccinctFactorFreeSchema","family-proved","no C-star representation"),
 ("FactorObserverSeparation",("VirtualArithmeticCore","MobiusObserver"),"OptionalFactorSidecar","family-proved","Mobius still factor-dependent"),
)
ALTERNATIVES=(
 ("RepresentativeOrOrientationLine",("SignedEndpointKernel",),"SameSignTorsor"),
 ("RationalSpechtOrIntegralExtension",("YoungKernel",),"CoefficientSensitivePacket"),
 ("KernelLESOrModularMatrices",("IntegralYoungKernel",),"SameBettiVector"),
 ("CechTotalOrGlobalGraph",("ThreeCover",),"SameBarbellHomology"),
 ("ConeOrVariationPair",("Specialization",),"SameVanishingRank"),
 ("IncidenceGramOrChamberHecke",("ProjectivePlane",),"SphericalOperatorPacket"),
 ("FiniteCarrierOrVirtualIndex",("ArithmeticDynamics",),"ShiftPhaseEnergy"),
)
OPEN=(
 ("CanonicalSemanticOrientation",("SemanticOrientationLine",),"FunctorialGenerator","extra native orientation datum"),
 ("FrontierCellClosure",("OrientationWithholding",),"ClosedSemanticCoherence","open source relations"),
 ("IntegralDerivedYoungCategory",("ModularYoungExtension",),"DerivedModularDecomposition","extension algebra and functorial resolutions"),
 ("GlobalNearbyCycles",("TwoNodeSpecialization",),"DerivedNearbyFunctor","algebraic family and sheaf comparison"),
 ("MixedHodgeVariation",("TwoNodeVariation",),"LimitMixedHodgePacket","filtrations and global monodromy"),
 ("ThickAffineBuilding",("ThickSphericalA2","AffineA2Apartment"),"BruhatTitsBuilding","affine residues and valuation group"),
 ("SatakeLanglands",("IncidenceHeckeIdentity",),"CategoricalParameterComparison","categories and reciprocity"),
 ("BostConnesCompletion",("VirtualArithmeticCore","FiniteMatrixKMS"),"CstarArithmeticDynamics","completion and infinite representation"),
 ("ThermodynamicKMS",("FiniteMatrixKMS",),"EquilibriumPhaseClassification","limit states and symmetry breaking"),
 ("PrimeAsymptotics",("FactorObserverSeparation",),"PrimeDistribution","analytic continuation and cancellation"),
 ("EfficientFactorization",("VirtualArithmeticCore",),"PolynomialBitFactorAlgorithm","factor recovery remains absent"),
 ("ClassicHodgeCyclePass",("TwoResidueGerstenPort",),"ArbitraryAlgebraicCycles","global cycle construction"),
 ("CategoricalKahlerComparison",("ThreeCoverCechTotal","IntegralDerivedYoungCategory"),"DaggerComparison","global categorical geometry"),
)
SCHEMAS=(
 ("SemanticOrientationFilter",("EndpointLine","SourceStatus"),"PromoteGuardOrWithhold","source authority required"),
 ("OrbitExtensionSchema",("TransitiveOrbit","Coefficient"),"AugmentationExtension","orbit size invertibility"),
 ("IntegralKernelBaseChangeSchema",("FreeKernelComplex","Prime"),"ModularHomology","torsion audit"),
 ("FiniteCechSpecializationSchema",("Cover","Specialization"),"VariationPacket","local scope"),
 ("ProjectiveBuildingSchema",("FiniteField",),"SphericalA2Client","prime-field clients"),
 ("KMSMatrixUnitSchema",("DiagonalEnergy","GibbsState"),"FiniteKMSCertificate","finite dimension"),
 ("VirtualObserverSeparationSchema",("LazyCore","OptionalObserver"),"ComplexitySeparatedPacket","observer query accounting"),
 ("ExternalSearchReviewSchema",("ProspectiveMask","MultiInputSearch"),"ReviewQueue","zero automatic promotion"),
)
__all__=["PHASES","GUARDS","RESULTS","ALTERNATIVES","OPEN","SCHEMAS"]

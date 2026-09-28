"""Main-reviewed Theory309 scoped publication specification."""
from theory257_adjudication import install,json_data
from theory309_interfaces import SPECS
COMPONENTS=[
 ('Prym','Boundary Chow corners retract through curves','theory309-prym.md','theory309-prym.json',['Prym','Hodge','factorization','object-per-dimension'],'No native octic/Prym comparison, arbitrary cycle spanning or standard curve-projector identification.'),
 ('lattice','Native nonlinear everywhere-sharp equivariant section','theory309-integral.md','theory309-integral.json',['poly','factorization','fold','Hodge'],'Full nonattaining minima, remaining radical directions and saturation stay open; equivariance is of classes, not selected vectors.'),
 ('carry','Literal sharp class and full-coordinate witness','theory309-carry.md','theory309-native-probes.json',['fold','automata','search'],'No arbitrary code-to-lattice or historical source-to-port binding.'),
 ('metric','Unimodular chain reduction versus spectral splitting','theory309-metric.md','theory309-metric.json',['Work2','poly','metrics','spectral','object-per-dimension'],'No regular-polyhedral or simple-homotopy collapse from chain matrices; dynamic residual and hidden determinant cannot be discarded.'),
 ('search','Three guarded local constructors','theory309-search.md','theory309-native-probes.json',['search','meta-grammar'],'No ranking-gain or autonomous discovery claim.'),
 ('halo','Fresh blind and source-conditioned benchmark halo','theory309-conditioned-halo.md','theory309-conditioned-halo.json',['benchmarks'],'All15 broad obligations remain open.'),
 ('policy','Grouped exact trajectories and readiness','theory309-policy.md','theory309-policy.json',['search','trajectory'],'No independent holdouts or model training.')]
SCHEMAS=[(name,[ins],out,slug,['literal typed receiver; no historical binding']) for (name,ins,out,_),slug in zip(SPECS,['carry','metric','Prym'])]
SCHEMAS += [
 ('FixedSharpFiberCriterion',['FiniteGroupAction','EquivariantSurjection','InvariantSharpFibers','AllStabilizersHaveFixedSharpPoints'],'EquivariantSharpSection','lattice',['orbit representatives and exact fixedness; no additivity implied']),
 ('NativeFixedFiberReduction',['ActualSignedS4Frame','AllSubgroups','AllSyndromeSubspaces','StablePairImageContainmentCertificates'],'NativeEverywhereSharpSectionExists','lattice',['30 subgroups;67 subspaces;546 stable certificates;1464 guarded exclusions']),
 ('UnimodularSpringCore',['ActualK7IntegerBoundary','LiteralIntegerPort','IncidenceDegree'],'IntegralTwoTermCoreWithMetricMemory','metric',['20 unit pairs; remaining degree m sum ell; metrics and attaching maps retained']),
 ('IntegralSpectralSplitCriterion',['RationalDirectSplitting','ExactRationalProjector'],'UnimodularAdaptedBasisCriterion','metric',['integral projector iff integral unimodular adapted basis; fixed splitting only']),
 ('DynamicMetricCore',['FullTransformedMetricPencil','InvertibleEliminatedBlock','FullPortData'],'SchurCoreWithDeterminantResidual','metric',['parameter-dependent; no ordinary one-state realization inference']),
 ('CorrectedFactorRetraction',['NativeComposableFactorMaps','ActualCompositeIdempotent'],'NativeCorrectedSourceProjector','Prym',['q=vdu not raw vu; actual grades and supports']),
 ('BoundaryCurveCycleProducer',['NamedPrymBoundaryChowCorner','GradedFourierFactors','FiniteEtaleCurveAtlasTransfer','RationalEvenHodgeClass'],'ScopedBoundaryAlgebraicCycle','Prym',['named h=2 eta sector only; twists0,-1,-2; no octic bridge'])]
WORKS=[]
def works(slug,*titles):WORKS.extend((t,'theory309-'+slug+'.md') for t in titles)
works('integral','Stabilizer fixed-fiber criterion','Complete subgroup and syndrome-subspace reduction','All546 stable native image containments','Independent48-variable certificate reconstruction','Canonical nonlinear section and additive hostile','Full175-coordinate sharp witness and123-bit address')
works('metric','Dual-tree unimodular boundary normal form','Twenty integral unit pairs and residual degree','Transformed metrics and dynamic Schur core','Fractional projector obstructs integral spectral splitting','Balanced top Hodge covariance and hidden spectrum','Equal Gram distinct integer cores')
works('prym','Actual repaired Chow factors','Corrected source idempotent and nilpotent hostile','Graded curve retract and finite atlas transfer','Native cycle production in the even boundary corner')
works('carry','Literal sharp selection with receiver guards')
works('search','Frozen source-contact adjudication','Three executable local receivers')
works('conditioned-halo','Fresh four-client blind and conditioned sentinels')
works('policy','Origin-grouped trajectories and closed training gate')
works('main-integration','Independent review and scoped campaign closure')
COORDS=[
 ['fixed-fiber',[30,67,546,1464],['all subgroups','all syndrome subspaces','stable proved pairs','nonstable guarded pairs'],'lattice','FiniteNativeFixedFiberProfile',{'coefficient':'F2','scope':'complete finite reduction for native S4, not bounded tail sampling'}],
 ['sharp-extension',[48,44,4],['native frame dimension','code quotient dimension','carry dimension'],'lattice','NativeNonlinearSectionRanks',{'coefficient':'F2','scope':'equivariant coset section, not additive or vector-equivariant'}],
 ['integral-spectral',[20,1,11,10],['unit pairs','remaining chain coordinate','external spectral dimension','hidden spectral dimension'],'metric','ChainSpectralResolutionProfile',{'coefficient':'Z/Q','scope':'unit facet spring; different notions of reduction'}],
 ['spectral-projector',[19,48],['projector entry numerator','denominator'],'metric','IntegralSplittingObstruction',{'coefficient':'Q','scope':'entry(1,1) zero-based of fixed G=I orthogonal projector'}],
 ['curve-twists',[0,-1,-2],['D1','D2','D3'],'Prym','RelativeCorrespondenceTwists',{'coefficient':'Q','scope':'source objects (D,Q_i,1-i); not one common correspondence twist'}],
 ['curve-source-degrees',[2,1,0],['D1 to H2','D2 to H3','D3 to H4'],'Prym','SourceCohomologicalDegrees',{'coefficient':'Q','scope':'boundary sector rank1,2,1; D2 has no even image'}],
 ['finite-atlas-transfer',[16],['representable atlas degree'],'Prym','FiniteTransferDegree',{'coefficient':'Q','scope':'D to [D/Gamma], not coarse quotient degree'}]]
if __name__=='__main__':
 install('theory309-publication-spec.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))

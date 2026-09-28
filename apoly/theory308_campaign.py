"""Main-reviewed Theory308 publication specification."""
from theory257_adjudication import install,json_data
from theory308_interfaces import SPECS
COMPONENTS=[
 ('Prym','Exact rational Chow graph-character projector','theory308-prym.md','theory308-prym.json',['Prym','Hodge','factorization','object-per-dimension'],'No octic/Prym native correspondence or general Hodge spanning.'),
 ('lattice','Native code carries and sharp-norm obstruction','theory308-integral.md','theory308-integral.json',['poly','factorization','fold','Hodge'],'Complete minimum classification and saturation remain open; nonlinear sharp sections and nonequivariant sharp linear sections are undecided.'),
 ('carry','Generic binary code-carry group','theory308-carry.md','theory308-native-probes.json',['factorization','fold','automata'],'A literal code group does not supply a lattice norm receiver.'),
 ('metric','Native CW spring and integral topology separator','theory308-metric.md','theory308-metric.json',['Work2','poly','metrics','spectral','object-per-dimension'],'No regular-polyhedral realization or old K7 homology equivalence.'),
 ('search','Typed local carry and cellular constructors','theory308-search.md','theory308-native-probes.json',['search','meta-grammar'],'No historical source-to-port bindings or ranking gain.'),
 ('halo','Fresh four-client and exact-source review','theory308-conditioned-halo.md','theory308-conditioned-halo.json',['benchmarks'],'All15 broad obligations remain open.'),
 ('policy','Verifier-constrained trajectory readiness','theory308-policy.md','theory308-policy.json',['search','trajectory'],'No independent holdouts; training remains disabled.')]
SCHEMAS=[(name,[ins],out,slug,['literal typed instance; receiver-local guards']) for (name,ins,out,_),slug in zip(SPECS,['carry','metric'])]
SCHEMAS += [
 ('StackTorsionGraphAverage',['ExactStackTheoremOfSquare','RationalPrymFourierCorrespondence','ExponentTwoChowTranslation','FourierDiagonalIdentity'],'RationalChowGraphCharacterProjector','Prym',['actual stack line isomorphism; twisted inertia retained; graph variance']),
 ('NativeCarryFrame',['ActualOcticIntegralGram','RationalOrthogonalFrame','BinaryIntegralityCode'],'NativeFortyEightDimensionalCarrySubgroup','lattice',['full integral embedding and native signed action']),
 ('SharpCarryFiber',['NativeFortyEightDimensionalCarrySubgroup','LiteralCodeTail'],'SharpBoundAttainmentFiber','lattice',['support syndrome span; not all coset minima']),
 ('NativeSharpSectionObstruction',['NativeCarryExtensionMatrices','SharpSupportAnnihilators','BinaryInconsistencyWitness'],'NoEverywhereSharpEquivariantAdditiveSection','lattice',['named code basis and actual S4 actions; nonlinear sections undecided']),
 ('CWRowExtension',['FreeIntegerChainComplex','PinchRealizableAttachingMaps','IntegerRowExtension'],'NativeCWChainExtension','metric',['n>=3; modifies old attaching maps; no regularity claim']),
 ('GramTorsionSeparator',['PairedNativeCWChainExtensions','PositiveCellMetrics','ExactEqualEnergyCertificate','DistinctIntegralSmithData'],'EqualMetricDifferentIntegralHomology','metric',['D1 weighted versus Dm; |m|>1; same Gram is not an integral chain equivalence']),
 ('BalancedTopLift',['TwoConnectedK7CWSpring','BalancedPort','RelativeHurewiczData'],'NativeCWTopAttachment','metric',['relative pair connectivity and spherical realization required'])]
WORKS=[]
def works(slug,*titles):WORKS.extend((t,'theory308-'+slug+'.md') for t in titles)
works('prym','Stack theorem of square forces two-torsion','Twisted Chow character and graph variance','Fourier sector equals graph-average projector','Native action on repaired boundary Chow pieces')
works('integral','Full48-dimensional carry subgroup','Native signed action and4096 equivariant sections','Support-syndrome classification of sharp fibers','Two independent sharp-class counts','Eighteen-equation sharp-equivariance obstruction','All63 zero-tail directions retained')
works('metric','Integral chain row-extension obstruction sequence','Native K7 CW spring realization','Equal metric energy with unequal integral torsion','Balanced spherical top-cell attachment')
works('carry','Generic code-carry law and selective Lean kernels')
works('search','Frozen source-contact manual adjudication','Two literal constructors and hostile receiver probes')
works('conditioned-halo','Fresh blind and source-conditioned benchmark halo')
works('policy','Grouped trajectories and closed training gate')
works('main-integration','Independent reconstruction and bounded closure')
COORDS=[
 ['carry-extension',[48,44,4,111,63],['frame group','code quotient','carry kernel','full radical','full zero-tail kernel'],'lattice','ExactExtensionRankProfile',{'coefficient':'F2','scope':'native subgroup, not all radical'}],
 ['sharp-count',[281474775394057,201316599,281474976710656],['sharp frame classes','nonattaining frame classes','all frame classes'],'lattice','SharpNormFiberCounts',{'coefficient':'Z','scope':'all full radical sharp-bound classes lie in frame group; not complete minima'}],
 ['sharp-split-obstruction',[604,176,173,174,18],['equations','variables','rank','augmented rank','contradiction support'],'lattice','ExactBinaryObstructionProfile',{'coefficient':'F2','scope':'no S4-equivariant additive section sharp on all codewords'}],
 ['equivariant-splits',[528,176,164,12,4096],['equations','variables','rank','affine dimension','sections'],'lattice','EquivariantSplittingProfile',{'coefficient':'F2','scope':'native additive splitting exists; norm-neutral splitting does not'}],
 ['CW-m2',[21,1,2,0],['boundary rank','free H3 rank','torsion H3 order','H4 rank'],'metric','IntegralHomologyProfile',{'coefficient':'Z','scope':'incidence degree2; equal-energy weight model instead has no torsion'}],
 ['eta-graph-grades',[1,2,1],['H2','H3','H4'],'Prym','CharacterBettiVector',{'coefficient':'Q','scope':'actual graph-character Chow corner; point-supported eta realization'}]]
if __name__=='__main__':
 install('theory308-publication-spec.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))

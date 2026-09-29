"""Main-owned Theory317 publication specification; work addresses are not theorem counts."""
from theory257_adjudication import install,json_data

COMPONENTS=[
 ('Hodge','Combined native roots and minimal cycle-class fields','theory317-hodge.md','theory317-hodge.json',['Hodge','factorization','poly','fold','Work2'],'Named native octic and marked two-class span over fields fixing channel branches; no generic Hodge inverse, generator descent or descent below that base.'),
 ('Work2','Actual transverse triple graphs and exact-to-Thom separator','theory317-geometry.md','theory317-geometry.json',['Work2','poly','object-per-dimension','associahedron'],'Integral product fundamental submodule with actual geometry; general nonproduct supported correction and PL-to-Chow inverse remain open.'),
 ('charts','Complex charts, global projectors and law-operator transport','theory317-charts.md','theory317-charts.json',['psRDIC','RDIC','metrics','object-per-dimension','fold'],'Actual P2 charts and separate coefficient bundles; fibre tangent checks do not certify a global tangent splitting or holomorphic orthogonal projection.'),
 ('transfer','Rational geometric model, complex filtered map and real obstruction','theory317-transfer.md','theory317-transfer.json',['categorical-Kahler','object-per-dimension','Hodge'],'Choice-parametric rational A_PL model and complex F-filtered quasiisomorphism; executable receiver only local strict-real obstruction; full W/F/rational geometric DB square absent.'),
 ('rank','Singular-unary SDR and first higher correction','theory317-transfer.md','theory317-transfer.json',['ETP','object-per-dimension','associahedron','factorization'],'Actual six-basis coefficient CDGA, not noncommutative S,T; explicit arity2 correction, no automatic all-arity relative extension.'),
 ('metric','Order-independent congruence-resolved integer elimination','theory317-metric.md','theory317-metric.json',['metrics','poly','factorization','fold','RDIC'],'Complete elimination for fixed positive3-state lattice; not generic integer optimization; modulus22 memory is essential.'),
 ('spectral','Weighted law spectrum, determinant threshold and uniform repair','theory317-spectral.md','theory317-spectral-v2.json',['spectral','RDIC','Fox-H','L2-invariants','metrics'],'Actual bounded direct-integral law observer; reduced determinant only, no generic FoxH or arbitrary tracial multiplication.'),
 ('corner','Balanced noncentral octonionic correspondence','theory317-corner.md','theory317-corner.json',['RDIC','factorization','object-per-dimension','trace','fold'],'Different specified modules and actual M3 corner; no product on an unspecified same module, associativity, II1 factor or subfactor result.'),
 ('quotient','Finite-isogeny Laurent descent with retained periods','theory317-quotient.md','theory317-quotient.json',['poly','factorization','Work2','Hodge','historical-reopening'],'Characteristic-zero torus; global primitive iff residue-free closed form; not a general singular quotient cotorsion theorem.'),
 ('runtime','One-pass verified native initialization','theory317-runtime.md','theory317-runtime.json',['search','infrastructure'],'Same source pins and declarations verified; local wallclock experiment not global search-quality evidence.'),
 ('corpus','Post-blind geometry, filtered transition and quotient challenges','theory317-corpus.md','theory317-corpus.json',['literature','historical-reopening','search'],'Selected exact primary passages, read-only mirror; source hypotheses and local typo correction retained without wholesale theorem import.'),
 ('search','Receiver-axis neighborhoods and eight-probe sketch feedback','theory317-search.md','theory317-native-probes.json',['search','automata','meta-grammar','multiscale'],'Four manually shaped post-proof sketches, frozen semantic questions; no first-origin autonomous theorem, global binding or demonstrated ranker gain.'),
 ('halo','Four-client blind and conditioned benchmark halo','theory317-conditioned-halo.md','theory317-conditioned-halo.json',['benchmarks'],'All15 broad obligations open; concrete Hodge/Kahler prerequisites advance, other clients unchanged.'),
 ('policy','Family-grouped deterministic trajectory evaluation','theory317-policy.md','theory317-policy.json',['trajectory','search'],'No independent learned temporal/lineage holdouts or training; generated receipts remain one origin family.')]

def schemas():
 from theory317_interfaces import SPECS
 groups={'hodge':'Hodge','geometry':'Work2','charts':'charts','transfer':'transfer','hom':'rank',
  'metric':'metric','spectral':'spectral','corner':'corner','quotient':'quotient'}
 out=[(n,[i],o,groups[f.__name__],['exact literal receiver; output negative flags retained; no inferred atlas record binding']) for n,i,o,f in SPECS]
 out += [
  ('NativeCombinedRootDescent',['NativeCurveMaps','KDefinedResolution','CombinedRootGaloisAction'],'NativeClassMinimalField','Hodge',['fixed s,c,map branches; nondegenerate actual cycle intersections; rational trace descent of classes not generators']),
  ('TransverseProductThomShuffle',['ActualMobiusGraphs','OrderedShuffleChains','IntegralNormalThomCocycles'],'CommutingTripleProductCaps','Work2',['27 supplied fundamental generators; support, signs and ordinary boundary admissibility; not arbitrary simplex caps']),
  ('NonzeroPeriodSeparator',['ExactSourceDecoration','ChainCompatiblePullback','TargetNonzeroPeriod'],'NoDecorationPreservingComparison','Work2',['pullback direction and exact-correction class specified; alternative correspondences remain possible']),
  ('GlobalProjectionByIntertwining',['ActualBundleCocycle','LocalRegularProjections','OverlapIntertwiners'],'GlobalImageSubbundle','charts',['identity on all overlaps, constant rank and stated regularity; finite fibre agreement insufficient']),
  ('LawSpectrumChartTransport',['LocalBilinearLaws','UnitaryLawIntertwiners','ConsistentWeightAndMeasure'],'GluedLawSpectralProjections','charts',['same operator domain and metric adjoints; fixed octonion law needs G2, not arbitrary O8']),
  ('ProjectiveBundleFilteredGeometry',['NamedDivisorCocycles','DDbarPrimitive','KahlerDiagonalHodgeComparison'],'ComplexFFilteredQuasiisomorphism','transfer',['particular projective bundle and Koszul model; separate rational PL choices; no full mixed-Hodge endpoint square']),
  ('SingularSDRBinaryRepair',['CoefficientCDGASDR','TensorContraction'],'BinaryMultiplicativityHomotopy','rank',['six-basis coefficient model; signed tensor differential; no S,T substitution']),
  ('IteratedIntegralCongruence',['FixedPositiveGram','CompleteResidueFibres','AllNearestMinimizers'],'OrderIndependentExactMinimum','metric',['mod3/mod5 staged partitions; mod22 boundary profile; integral coefficients']),
  ('EssentialInfimumRepairCriterion',['ActualFibreLocalRepair','MeasuredScalarWeight','AllLocalizedPerturbations'],'UniformRepairIffPositiveLowerBound','spectral',['bounded measurable field and fixed pointwise neighborhood; not arbitrary global geometric rigidity']),
  ('BalancedCornerMultiplication',['OppositeMatrixCorners','MiddleAlgebraBalancing','OctonionTensor'],'TracialCorrespondenceWithAssociator','corner',['rank1 outer corner in M3; source/target different modules; retain associator and trace normalization']),
  ('LaurentPrimitiveAndDescent',['FullRankCharacterLattice','InvariantClosedLaurentForm','ZeroResidueCovector'],'GlobalInvariantPrimitive','quotient',['characteristic zero; monomial decomposition; closed nonzero residue remains period obstruction'])]
 return out

WORKS=[]
def works(path,*titles):WORKS.extend((t,path) for t in titles)
works('theory317-search.md','Frozen extended frontier and receiver questions','Full-current source queue and exact passage adjudication')
works('theory317-charts.md','Actual P2 holomorphic overlap maps','Jacobian cocycle and Hermitian metric transport','Global tautological smooth projector','Equal-rank local projection gluing obstruction','Transported octonionic laws and fixed-law hostile','Law-operator and spectral projection intertwining')
works('theory317-hodge.md','Native composite normalization root gamma','K-defined octic resolution and degree64 inverse','Minimal field of each nonzero native class combination','Shared-root positive trace-cycle descent','Mixed channel root absorption and corrected rebasing')
works('theory317-geometry.md','Actual three-graph shuffle triangulation','Integral normal Thom caps on27 generators','All48 ordered triple corners','Exact nested decoration versus nonzero Thom period','Native action defect and nonproduct admissibility hostile')
works('theory317-transfer.md','Rational projective-bundle PL model with chosen primitives','Complex F-filtered geometric quasiisomorphism','Explicit real-to-complex unfiltered homotopy','Strict real filtered curvature obstruction','Full mixed-Hodge comparison obligations retained')
works('theory317-transfer.md','Six-basis singular-unary coefficient SDR','Binary multiplicativity repair and nonzero higher component')
works('theory317-metric.md','Complete residue3 and residue5 elimination','Independent joint minimizer bound','Index22 periodic correction and all minimizer branches')
works('theory317-spectral.md','General trace spectral pushforward under a weight','Power-weight heat and Mellin strip','Flat-weight determinant-class phase boundary','Uniform repair iff essential positive weight bound')
works('theory317-corner.md','Explicit matrix-corner balanced quotient','Actual fractional module ranks of octonionic multiplication','Frame transport and retained associator')
works('theory317-quotient.md','All-exponent Laurent primitive and residue theorem','Non-diagonal finite-isogeny descent','Global period separator despite local primitive agreement')
works('theory317-corpus.md','Post-blind source challenges and historical reopening')
works('theory317-search.md','Four bounded sketch families and eight exact probes','Receiver-axis neighborhood diagnostic without fabricated adapters','Nine native constructors and unchanged authority boundary')
works('theory317-runtime.md','One-pass inherited declaration construction','Cold-process timings and adversarial verification preservation')
works('theory317-conditioned-halo.md','Fresh four-client halo and conditioned no-change receipts')
works('theory317-policy.md','Origin-grouped trajectory evaluation and closed training gate')
works('theory317-main-integration.md','Independent reviews and four selective Lean kernels','Chart-bearing RDIC synthesis and append-only frontier')

def coord(slug,values,labels,target,kind,coef,scope):return [slug,values,labels,target,kind,{'coefficient':coef,'scope':scope}]
COORDS=[
 coord('projective-dimensions',[2,4,2,2,1,8],['complex','real','Cech','tangent','tautological','octonion'],'charts','DistinctDegreeProfile','Z','P2 geometry and three distinct bundles; entries not interchangeable dimensions'),
 coord('chart-coverage',[27,9,576],['Jacobian triples','metric overlaps','ordered law products'],'charts','FiniteVerificationCoverage','Z','one supplied Q(i) fibre; global formulas separately proved'),
 coord('triple-shuffle',[46080,384,8,1],['top6','face4','doubleface2','corner0'],'Work2','MarkedFundamentalChainSupport','Z','three octahedral spheres with actual product geometry'),
 coord('triple-cap-coverage',[27,54,48],['generators','single-face tests','ordered triple tests'],'Work2','FiniteVerificationCoverage','Z','native integral product submodule, not every admissible chain'),
 coord('native-fields',[8,16,16,32],['shared base','shared extension','mixed base','mixed extension'],'Hodge','AbsoluteFieldDegree','Q','literal two native pilots; channel fields fixed'),
 coord('native-descent-ranks',[2,0,2],['shared base','mixed base','mixed corrected field'],'Hodge','RealizableMarkedClassRank','Q','two-class native octic span; no arbitrary cycle generator descent'),
 coord('native-Grams',[4096,8192],['degree1x1','degree1x2'],'Hodge','ScalarGramDiagonal','Q','native I2 factors; maps and resolution supplied before numeric comparison'),
 coord('geometric-Betti',[1,0,2,0,2,0,1],list(range(7)),'transfer','GradedDimension','Q','actual P_quot(O+O(1)) over CP2 with choice-parametric rational PL and complex filtered maps'),
 coord('strict-real-curvature',['-1/4','0'],['omega squared','omega nu'],'transfer','AddressedFormCoefficient','R','lambda1/2; theta nonzero despite cohomology relation'),
 coord('singular-SDR',[6,2,36],['chain basis','cohomology basis','binary checks'],'rank','FiniteComparisonProfile','Q','coefficient CDGA Q[x]/x3 tensor Lambda(y),dy=x; not noncommutative S,T'),
 coord('integral-period',[3,5,22],['first order modulus','second order modulus','boundary correction period'],'metric','CongruenceMemory','Z','fixed positive Gram; mod22 translation(-5,7,22)'),
 coord('integral-minimum-at-one',['25','200/11','75/11'],['exact','continuous','correction'],'metric','ExactEliminationResidual','Q','integral boundary1; both minimizers retained'),
 coord('law-positive-spectrum',[[8,1],[20,7],[24,35],[36,7]],{'rows':['block8','block20','block24','block36'],'columns':['eigenvalue','multiplicity']},'spectral','SpectralMultiplicityProfile','R','fixed actual octonion law operator before scalar weighting; additional kernel14'),
 coord('flat-determinant-threshold',['1','14t','50t'],['b critical','kernel trace','positive support'],'spectral','GuardedSpectralThreshold','R','weight exp(-u^-b),b>0; determinant class iff b<1, positive gap0'),
 coord('balanced-corner',['64/3','8/3','56/3'],['source','target','kernel'],'corner','VonNeumannModuleDimension','R','actual right-M3 modules with normalized trace and rank1 corner'),
 coord('torus-residue',['1','-1/2'],['dlog(xy)','dlog(y squared)'],'quotient','PeriodCovector','Q','descended dlogx in index2 isogeny; periods2pii times values, not exact')]

if __name__=='__main__':
 assert len(WORKS)==48,len(WORKS)
 install('theory317-publication-spec.json',json_data({'components':COMPONENTS,'schemas':schemas(),'works':WORKS,'coordinates':COORDS}))

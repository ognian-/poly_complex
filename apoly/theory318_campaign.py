"""Main-owned mathematical publication specification; addresses are not theorem counts."""
from theory257_adjudication import install,json_data

COMPONENTS=[
 ('rdic','Actual von Neumann cohomology, range and chart transport','theory318-rdic.md','theory318-rdic.json',['RDIC','psRDIC','Work2','L2-invariants','spectral','object-per-dimension'],'Named central power-weighted deformation complex; no arbitrary factor cohomology, nonlinear matrix extension or spatial total complex.'),
 ('ruler','Sharp local quartic rigidity and exact positive repair','theory318-ruler.md','theory318-ruler.json',['metrics','poly','factorization','Work2'],'Actual singular ruler energy; universal local bound, not global rigidity or imported spherical moment kernels.'),
 ('Hodge','Native signed channel permutation and lower-field obstruction','theory318-hodge.md','theory318-hodge-v2.json',['Hodge','poly','factorization','fold'],'Shared degree-one native two-class plane; inherited full-source-image premise, class rather than generator descent; not arbitrary Hodge production.'),
 ('Work2','Supported nonproduct Thom comparison and boundary flux','theory318-geometry.md','theory318-geometry.json',['Work2','poly','object-per-dimension','Hodge'],'Explicit nonproduct surface and admissible boundary; all-chain integral comparison, nonempty triple intersections and arbitrary PL-to-Chow remain open.'),
 ('transfer','Terminating higher projection and unfiltered geometric homotopy','theory318-transfer.md','theory318-transfer.json',['ETP','object-per-dimension','associahedron','categorical-Kahler'],'All-arity coefficient projection and chosen unfiltered common-CDGA homotopy; no full filtered rational DB square or constructed higher inverse homotopy.'),
 ('metric','Two-boundary integral response with noncyclic memory','theory318-metric.md','theory318-metric.json',['metrics','poly','factorization','fold'],'Fixed positive integral lattice, all minimizers and 704 quotient classes; not a generic integer optimizer.'),
 ('overlap','Logarithm-cover module coboundary and retained period','theory318-overlap.md','theory318-overlap-v2.json',['EML','RDIC','Work2','fold','psRDIC'],'Constant-correction gluing on actual Cstar charts with independent coefficient variable; not arbitrary holomorphic-sheaf cohomology.'),
 ('corner','Four-corner balancing and graded octonionic coherence','theory318-corner.md','theory318-corner.json',['RDIC','factorization','associahedron','object-per-dimension','trace'],'Actual M4 corner path with graded associator; no ordinary associativity, arbitrary same-module product or new subfactor theorem.'),
 ('corpus','Exact-source metric methods and comparison guards','theory318-corpus.md','theory318-corpus.json',['literature','historical-reopening'],'Read-only selected primary sources; source-reported analytic and formal claims are not newly verified here.'),
 ('search','Question-to-construction feedback with retained residuals','theory318-search.md','theory318-native-probes.json',['search','automata','multiscale','meta-grammar'],'Eight literal receivers and four conditional sketches; no automatic record binding, autonomous theorem discovery or ranking-gain claim.'),
 ('halo','Fresh four-client benchmark and conditioned review','theory318-conditioned-halo.md','theory318-conditioned-halo.json',['benchmarks'],'All fifteen broad obligations remain open; named native Hodge and comparison prerequisites advance.'),
 ('policy','Origin-grouped deterministic trajectory evaluation','theory318-policy.md','theory318-policy.json',['trajectory','search'],'No training or independent learned holdouts; generated companions grouped by mathematical origin.')]

def schemas():
 from theory318_interfaces import SPECS
 groups={'rdic':'rdic','ruler':'ruler','hodge':'Hodge','geometry':'Work2','transfer':'transfer','metric':'metric','overlap':'overlap','corner':'corner'}
 out=[(n,[i],o,groups[f.__name__],['strict literal receiver; inspect obstruction and realization flags']) for n,i,o,f in SPECS]
 out += [
  ('CentralWeightedCohomology',['ActualSplitModuleComplex','BoundedCentralAEPowerWeight','L2ClosureConvention'],'ReducedCohomologyAndPrimitiveThreshold','rdic',['right pA modules; actual J,S and weight u^a; trace measure not renormalized; primitive domain checked']),
  ('CochainChartTransport',['ActualChartCover','DegreewiseUnitaryGauges','IntertwinedDifferentials'],'GluedCochainLaplacian','rdic',['all-point cocycle, adjoints and domain; connection is separate and may not commute with differential']),
  ('ExactMetricCertificateRepair',['LinearCoefficientMap','ExplicitRightInverse','ApproximateGramWithReserve'],'ExactPositiveGram','ruler',['coefficient identity and positivity verified; target realization and equality require separate construction']),
  ('SingularRulerQuarticModulus',['NativeRulerConstraints','SpecifiedLocalBox','ExactEliminationIdentity'],'SharpLimitingQuarticRigidity','ruler',['radius at most1/4; genuine tangent obstruction, not symmetry quotient; fixed energy convention']),
  ('SignedNativeChannelTransport',['LiteralEllipticMaps','BDefinedCorrespondences','FullNativeSourceImage'],'MinimalNativeClassField','Hodge',['shared degree-one pilot; rational origin; signed return channel; degree64 and rational trace; no integral generator descent']),
  ('SupportedGraphBoundaryComparison',['ActualNonproductGraph','AdmissibleOrdinaryBoundary','TerminalSupportedThomCochains'],'SupportedCechAndBoundaryFlux','Work2',['integer chain identity on supplied surface only; absolute exactness distinguished from relative exactness']),
  ('TerminatingHigherProjection',['SixBasisCoefficientCDGA','ExplicitUnaryBinaryProjection','HigherAritySupportVanishing'],'AllArityAInfinityProjection','transfer',['stated unshifted Koszul signs; split W,F weights; not native S,T or a supplied higher inverse homotopy']),
  ('UnfilteredGeometricHomotopy',['CommonPiecewiseSmoothCDGA','MatchingH2Maps','VanishingH3H5'],'PolynomialIntervalModelHomotopy','transfer',['actual projective-bundle receiver and chosen primitives; no automatic W/F endpoint compatibility']),
  ('NoncyclicIntegralResidual',['FixedPositiveGram','BoundaryInZ2','CompleteResidueFibres'],'OrderIndependent704ClassMinimum','metric',['retain all ties; quotient Z2/DZ2, not coordinatewise addition on HNF representatives']),
  ('AddressedLogCechCorrection',['TwoSlitLogarithmCover','IndependentProjectionModule','NormalizedOverlapDefect'],'PrimitiveIffZeroPeriod','overlap',['constant corrections, units2pii, both overlap components retained; finite cover does not kill nonzero period']),
  ('BalancedGradedFourCorner',['M4CornerPath','MiddleAlgebraBalancing','ActualOctonionTensor'],'CoherentParenthesizedTraceCorrespondence','corner',['coefficient tensor associator and graded law associator are different; retain signs and normalized trace'])]
 return out

WORKS=[]
def works(path,*titles):WORKS.extend((t,path) for t in titles)
works('theory318-search.md','Frozen extended frontier and semantic questions','Eighty source contacts with receiver-local relevance adjudication')
works('theory318-rdic.md','Actual deformation coboundaries and rational contraction','Noncentral projection module with central power differential','Reduced versus actual primitive threshold','Nonclosed image and uniform filling obstruction','Cochain trace spectrum and reduced determinant','Nonconstant chart intertwiners and separate spatial connection')
works('theory318-ruler.md','Native quartic cokernel energy and sharp transverse correction','Universal local all-points quartic modulus','Exact coefficient repair with positive reserve','Equality reconstructs actual marked ruler geometry','Family transverse and global hostile controls')
works('theory318-hodge.md','Literal c-sign branch permutation with return sign','Native signed channel action and B-defined correspondence','Minimal nonzero class field below the channel base')
works('theory318-geometry.md','Actual nonproduct Mobius graph surface','Punctured shuffle chain with nonzero ordinary boundary','Integral supported caps and ordered double-face comparison','Supported Cech primitive with period one','Absolute puncture primitive and mandatory boundary flux')
works('theory318-transfer.md','Complete terminating A-infinity projection','All-arity support proof and forced binary correction','Common-CDGA unfiltered geometric homotopy','Filtered geometric comparison obligations retained')
works('theory318-metric.md','Positive two-boundary integral metric','Complete staged elimination and all tied minima','Noncyclic quotient lattice and independent period proof')
works('theory318-overlap.md','Actual logarithm-cover constant-correction coboundary','Real trace cohomology and harmonic overlap energy','Finite-cover period transport and fold loss')
works('theory318-corner.md','Four-corner balanced quotient and tracial extension','Five parenthesizations and retained graded pentagon')
works('theory318-corpus.md','Sphere proof methods in the native metric receiver','Post-blind supported and filtered source challenges')
works('theory318-search.md','Four bounded construction sketches and eight exact probes','Eight guarded native receivers and preserved inherited services')
works('theory318-conditioned-halo.md','Fresh strict-blind four-client and conditioned benchmark review')
works('theory318-policy.md','Origin-grouped trajectories and closed training gate')
works('theory318-main-integration.md','Independent cross-reviews and selective Lean kernels','Cohomological incidence synthesis and successor frontier')

def coord(slug,values,labels,target,kind,coef,scope):return [slug,values,labels,target,kind,{'coefficient':coef,'scope':scope}]
COORDS=[
 coord('module-chain',['3/2','2','1/2'],[0,1,2],'rdic','VonNeumannChainDimension','R','actual pA, p rank1 inM2, base measure1, normalized matrix trace'),
 coord('module-cohomology',['1/2','1/2','0'],[0,1,2],'rdic','ReducedL2CohomologyDimension','R','same actual complex; independent of positive power exponent; does not imply actual filling'),
 coord('primitive-threshold',['0','1/2'],['uniform or bounded primitive exponent','single test L2 primitive upper endpoint'],'rdic','GuardedIntegrabilityThreshold','R','a>=0; test primitive iff a<1/2; uniform image filling iff a=0'),
 coord('ruler-quartic',['4/7','2'],['transversely minimized','constraint-eliminated'],'ruler','QuarticEnergyCoefficient','Q','same native singular point and fixed constraint energy, different reductions'),
 coord('ruler-sharp-correction',['-3/14','-5/14','0'],['X','Y','s'],'ruler','SecondOrderCorrection','Q','s=1+t tangent gauge fixed'),
 coord('native-fields',[4,8,16],['B','B(c)','B(gamma)'],'Hodge','AbsoluteFieldDegree','Q','shared degree-one literal native octic pilot'),
 coord('native-class-action',[[-1,0],[0,-1]],{'rows':['C','gC'],'columns':['C','gC']},'Hodge','GaloisClassMatrix','Q','sigma gamma=i gamma; nondegenerate marked plane, not action on arbitrary Betti classes'),
 coord('supported-chain',[11520,1152],['top4 simplices','ordinary boundary3 simplices'],'Work2','IntegralChainSupport','Z','unit punctured Mobius graph times sphere'),
 coord('supported-period',[1,1,1],['closed graph Thom','Cech overlap','puncture boundary flux'],'Work2','AddressedPeriod','Z','different spaces and exactness receivers; no value-only identification'),
 coord('higher-projection',[1,2],['unary','binary'],'transfer','NonzeroOperationArities','Q','six-basis coefficient CDGA, higher arities identicallyzero'),
 coord('integral-Smith',[4,176],['first invariant factor','second invariant factor'],'metric','CokernelInvariantFactors','Z','boundary quotient Z2/DZ2 oforder704, not cyclic'),
 coord('overlap-cohomology',['1/2','1/2'],[0,1],'overlap','VonNeumannCechDimension','R','constant-correction module p oftrace1/2; two addressed components'),
 coord('corner-trace',['1024','2','1022'],['source','target','kernel'],'corner','VonNeumannModuleDimension','R','four octonion factors and actual right M4 rank1 outer corner')]

if __name__=='__main__':
 install('theory318-publication-spec.json',json_data({'title':'Cohomological incidence and reconstructible metric certificates',
  'components':COMPONENTS,'schemas':schemas(),'works':WORKS,'coordinates':COORDS}))
 print('publication specification',len(WORKS),'work addresses',len(COORDS),'coordinates')

"""Main-adjudicated publication specification; work addresses are not theorem counts."""
from theory257_adjudication import install,json_data

COMPONENTS=[
 ('rdic','Stratified weighted totalization and distinct L2 thresholds','theory319-rdic.md','theory319-rdic.json',['RDIC','psRDIC','spectral','discrete-Lie','object-per-dimension'],'Explicit stratified one-dimensional base and minimal graph domain only; no gluing across a rank jump, arbitrary factor cohomology or total von Neumann trace spectrum.'),
 ('fold','Cohomological fold with retained period metric and graded law','theory319-fold.md','theory319-fold.json',['fold','RDIC','EML','associahedron','factorization'],'Finite addressed parallel-edge complex with supplied module; not an arbitrary chart cover or ungraded associative octonion product.'),
 ('Work2','Supported nonproduct triple caps and seven overlap corrections','theory319-geometry.md','theory319-geometry.json',['Work2','poly','object-per-dimension','Hodge'],'Named integral six-chain and actual faces only; no generic integral moving engine or arbitrary PL-to-Chow construction.'),
 ('Hodge','Literal changed-isogeny transport and exact four-channel Chow expansion','theory319-hodge.md','theory319-hodge.json',['Hodge','poly','factorization','fold'],'Same native rational plane and minimal class field; two-generator reduction only in cohomology, integral saturation and Chow residual remain open.'),
 ('transfer','Suspended commutative projection and filtered geometric homotopy','theory319-transfer.md','theory319-transfer.json',['ETP','object-per-dimension','associahedron','categorical-Kahler'],'Coefficient C-infinity projection and complex F-filtered homotopy on named projective bundle; no full rational W/F/DB comparison.'),
 ('metric','Rank-changing sharp rigidity and exact coefficient repair','theory319-metric.md','theory319-metric.json',['metrics','poly','factorization','RDIC'],'Positive stratum estimates do not extend uniformly through epsilon0; separate coefficient-repair and integer families are not the ruler Hessian.'),
 ('hyperkahler','Actual hyperholomorphic line and Dolbeault obstruction receiver','theory319-hyperkahler.md','theory319-hyperkahler.json',['hyperkahler','Hodge','categorical-Kahler','RDIC'],'Projective flat abelian surface, polystable double line; fixed Chern class and constant harmonic directions only, not all stable bundle moduli or new Hodge classes.'),
 ('producer','Conditional rank-two Chern-cycle producer through finite exceptional support','theory319-producer.md','theory319-producer.json',['Hodge','Work2','poly','factorization','hyperkahler'],'Requires actual supplied isogeny and Kummer embedding; finite service checks only formal Chern normalization, not a geometric producer. No arbitrary Hodge-to-bundle or octic adapter.'),
 ('corpus','Hyperkahler source scopes and Abel-Jacobi blind spot','theory319-corpus.md','theory319-corpus.json',['literature','historical-reopening'],'Selected source passages and theorem hypotheses, not independent verification of complete external proofs.'),
 ('search','Eight literal analyses and six guarded construction sketches','theory319-search.md','theory319-native-probes.json',['search','automata','multiscale','meta-grammar'],'No automatic source-record binding or first-origin search theorem; negative analysis flags and missing geometric inputs retained.'),
 ('halo','Fresh blind sentinels and conditioned four-client review','theory319-conditioned-halo.md','theory319-conditioned-halo.json',['benchmarks'],'All fifteen broad obligations remain open; concrete Hodge and filtered prerequisites advance.'),
 ('policy','Origin-grouped deterministic trajectory evaluation','theory319-policy.md','theory319-policy.json',['trajectory','search'],'No model trained or learned ranking improvement; no independent temporal or whole-lineage learned holdout.')]

def schemas():
 from theory319_interfaces import SPECS
 groups={'geometry':'Work2','hodge':'Hodge'}
 out=[(n,[i],o,groups.get(f.__name__,f.__name__),['strict literal receiver; inspect inner realization and obstruction flags']) for n,i,o,f in SPECS]
 out += [
  ('StratifiedClosedTotalization',['SuppliedWeightedModuleComplex','InvariantDenseSmoothCore','FlatLogarithmicConnection'],'MinimalClosedSquareZeroTotalDifferential','rdic',['open constant-rank strata; no crossing rank-jump interface; spatial differential not A-linear']),
  ('WeightedPeriodCochainFold',['AddressedParallelEdges','PositiveRationalMetric','SuppliedCoefficientModule'],'MetricPeriodRetainingCochainIsomorphism','fold',['metric weight and module trace remain different; retain all m-1 periods']),
  ('SupportedTripleCorrectionCube',['ActualAdmissibleSixChain','ThreeSupportedThomCochains','ActualOverlapPrimitives'],'SevenIntegralHigherCorrections','Work2',['named chain and boundary both admissible; source rational limit theorem not generalized integrally']),
  ('PointedIsogenyChowAdditivity',['ActualChangedEllipticMaps','PointedPoincareProjector','ProperNativeCycleCorrespondence'],'FourChannelRationalChowExpansion','Hodge',['translations checked before projection; two-class reduction only cohomological']),
  ('SuspendedCommutativeProjection',['TerminatingAInfinityProjection','SuspendedShuffleVanishing'],'CInfinityCoefficientProjection','transfer',['six-basis coefficient receiver; not an arbitrary geometric comparison']),
  ('FilteredCurvatureEndpointHomotopy',['NamedProjectiveBundle','TwoHermitianCurvatures','FilteredCohomologyInjection'],'ComplexFFilteredCDGAHomotopy','transfer',['chosen filtered primitives; no rational W/F or DB endpoint comparison']),
  ('RankSensitiveCertificateRepair',['ActualCoefficientMap','StratumRightInverse','CertifiedPositiveReserve'],'StratumwiseRepairedGram','metric',['zero-rank stratum separately analyzed; no uniform inverse at degeneration']),
  ('HyperholomorphicLatticeBundle',['IntegralQuaternionInvariantCurvature','ExplicitLatticeMultipliers'],'ActualHyperholomorphicLineBundle','hyperkahler',['flat projective abelian surface; cocycle and curvature sign fixed']),
  ('ConstantDolbeaultObstruction',['PolystableDoubleLine','ConstantMatrixValuedHarmonicOneForm'],'ExactCommutatorKuranishiObstruction','hyperkahler',['actual harmonic nonzero commutator obstructs second order; fixed topological Chern classes']),
  ('FiniteSupportChernCycle',['SuppliedIsogenyKummerEmbedding','RankTwoNormalBundle','RegularAmpleTwistSection'],'ExplicitSignedCodimensionTwoChowRepresentative','producer',['finite removed support on fourfold; existence-choice construction, not supplied equations; dimension inequality and determinant-zero correction']),
 ]
 return out

WORKS=[]
def works(p,*titles):WORKS.extend((t,p) for t in titles)
works('theory319-search.md','Frozen extended frontier and twelve semantic questions','Seventy-one source contacts with receiver-local relevance decisions')
works('theory319-rdic.md','Zero-stratum trace dimensions and actual primitives','Power and flat range thresholds','Vertical spectral logarithmic moment separator','Parallel connection and metric obstruction','Closed minimal stratified total differential','Reflection cocycle and L2 boundedness debt')
works('theory319-fold.md','Exact weighted mean-period cochain fold','Transported period metric and trace separation','Graded four-corner laws through the fold')
works('theory319-geometry.md','Nonproduct six-chain in a genuine algebraic graph','Admissible ordinary boundary and triple faces','Six literal cap orders and hostile staircase','Seven higher overlap corrections','Triple-overlap torus and retained boundary flux')
works('theory319-hodge.md','Changed c-to-ic degree-two elliptic adapter','Literal channel additions and indispensable translations','Exact four-channel Poincare Chow expansion','Same class plane and distinct integral lattice','Abel-Jacobi zero observer does not settle Chow residual')
works('theory319-transfer.md','Suspended shuffle and C-infinity projection','Complex filtered homotopy of actual curvature endpoints')
works('theory319-metric.md','Weighted sharp quartic modulus','All-point bound and zero-stratum loss','Rank-dependent coefficient repair','Integral response rank jump and Smith family')
works('theory319-hyperkahler.md','Actual quaternion-invariant integral curvature','Global lattice line bundle and hyperholomorphic connection','Constant Dolbeault obstruction and integrable controls','Fixed Chern class under bundle deformation')
works('theory319-producer.md','Resolved Chern producer with actual geometric premises','Finite-support Chow uniqueness','Rank-two normal-section representative and correction','Changed target and octic producer obstructions')
works('theory319-corpus.md','Exact-source hyperkahler claims and guards','DB-Massey orthogonal observer blind spot')
works('theory319-search.md','Six bounded missing-input sketches','Eight literal native analyses and inherited service preservation')
works('theory319-conditioned-halo.md','Fresh blind four-client and conditioned benchmark review')
works('theory319-policy.md','Origin-grouped trajectories with closed training gate')
works('theory319-main-integration.md','Independent mathematical reviews and selective Lean kernels','Support and domain synthesis with successor frontier')

def coord(slug,values,labels,target,kind,coef,scope):return [slug,values,labels,target,kind,{'coefficient':coef,'scope':scope}]
COORDS=[
 coord('zero-stratum-H',['tau*(t+2*b)','tau*(t+2*b)','0'],[0,1,2],'rdic','SymbolicReducedL2Dimension','R','actual supplied module;0<=b<=t; not spatial total cohomology'),
 coord('flat-threshold',['1/2','1'],['power test L2 primitive endpoint','flat reduced log determinant endpoint'],'rdic','DistinctMomentThresholds','R','first applies power weight x^a; second exp(-1/x^a); not one receiver threshold'),
 coord('period-metric',['3','2/3'],['mean','period'],'fold','TransportedMetricDiagonal','Q','two addressed edges of weights1,2; module trace retained separately'),
 coord('triple-chain',[11249,6755,384],['top six simplices','ordinary boundary five simplices','overlap torus three simplices'],'Work2','IntegralChainSupport','Z','default support-disjoint surgery in actual product graph'),
 coord('triple-caps',[150,5,1],['single four-simplices','double two-simplices','triple point multiplicity'],'Work2','SupportedIntersectionProfile','Z','all six ordered cap compositions on named admissible chain'),
 coord('correction-cube',[3,3,1],[1,2,3],'Work2','HigherCorrectionCount','Z','seven actual AW cochains, one mathematical family'),
 coord('changed-Gram',[8192,16384],['one side','both sides'],'Hodge','NativeClassGramScalar','Q','multiples of I2 in same rational plane; no new Hodge rank'),
 coord('changed-class-matrix',[[0,2],[-2,0]],{'rows':['C','gC'],'columns':['C','gC']},'Hodge','IsogenyTransportMatrix','Q','both changed sides; -2G not Galois action or a Chow reduction'),
 coord('C-infinity-arities',[1,2],['unary','binary'],'transfer','NonzeroOperationArities','Q','suspended shuffles and inherited all-arity equations'),
 coord('rank-changing-quartic',['4*mu/(5+2*mu)','8*mu*(2*mu+5)'],['sharp coefficient','transverse determinant'],'metric','SymbolicMetricFamily','Q','mu=epsilon²>=0; positive stratum not uniform at0'),
 coord('integral-Smith',[4,176],['d1','d2'],'metric','CokernelInvariantFactors','Z','epsilon1 control; epsilon0 is Z plus Z/20, not finite quotient'),
 coord('Dolbeault-Ext',[4,8,4],[0,1,2],'hyperkahler','GradedExtDimension','C','L directsum L on actual flat abelian surface, not stable simple bundle'),
 coord('line-Chern',[-2],['integral c1 squared'],'hyperkahler','ChernPairing','Z','c1=dx1dy1-dx2dy2, oriented volume1'),
 coord('producer-support',[4,2,0],['ambient dimension','cycle codimension','removed support dimension'],'producer','ChowLocalizationDimension','Z','0<4-2 makes unique extension; no geometry inferred from this numeric fingerprint'),
]

if __name__=='__main__':
 install('theory319-publication-spec.json',json_data({'title':'Support- and domain-sensitive totalization with hyperkahler cycle producers','components':COMPONENTS,'schemas':schemas(),'works':WORKS,'coordinates':COORDS}))
 print(len(WORKS),'work addresses',len(COORDS),'coordinates',len(schemas()),'schemas')

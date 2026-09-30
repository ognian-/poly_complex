"""Main-owned scoped publication, not an inflated count of new theorems."""
from theory257_adjudication import install,json_data
COMPONENTS=[
 ('tropical','Native segment synthesis and marked algebraic theta-isogeny lift','theory327-tropical.md','theory327-tropical-evidence.json',['poly','Work2','object-per-dimension','fold','tropical','Hodge'],'Exact rational-offset enumerator terminates but has no efficient complexity bound. Specified surface divisor lifts; arbitrary Hodge classes and global irrational-ray semistable model remain open.'),
 ('Hodge','Actual cut obstruction and global regulator membrane input','theory327-hodge.md','theory327-hodge-evidence.json',['Hodge','Work2','factorization','categorical-Kahler'],'Local two-fibre cut does not bound there; global membrane and regularized integral/normalization still required. Known forcing poles do not determine holomorphic remainder.'),
 ('relative','Normalized all-arity suffix bar action and finite comparison','theory327-relative.md','theory327-hodge-evidence.json',['Work2','object-per-dimension','fold','categorical-Kahler'],'Declared F/DecW receiver differs from inherited W; all-arity finite-bar coherence does not construct a full singular-Betti or geometric categorical equivalence.'),
 ('rdic','Mixed projector response, internal gap and vector cubic correction','theory327-spectral.md','theory327-spectral-evidence-v2.json',['RDIC','spectral','metrics'],'Common-domain response and a guarded nonzero-coupling internal gap are native; zero-coupling gap, KE reconstruction, global building extension and new tracial square are not supplied.'),
 ('specialization','Deck-equivariant noncyclic local-coefficient logarithmic receiver','theory327-trace.md','theory327-spectral-evidence-v2.json',['factorization','fold','RDIC','spectral','discrete-lie'],'Actual Cn x Cn deck-equivariance and trace-log gates supplied; arbitrary deck groups, general determinant class and L2-torsion remain distinct obligations.'),
 ('artin','Variance-correct finite Koszul tower and explicit derived limit','theory327-artin-tower.md','theory327-artin-evidence.json',['condensed-perfectoid','Hodge','factorization','object-per-dimension'],'Native coordinate characteristic-ell tower and explicit derived limit do not establish arbitrary unbounded solid exchange or the general geometric source theorem.'),
 ('wave41','Branch reconstruction, nonsplit stack tangent and smooth Green current','theory327-geometric.md','theory327-geometric-evidence.json',['fold','factorization','toric','discrete-lie','metrics'],'Finite quartic chart, actual nonsplit tangent bundle and smooth scalar Green potential supplied; infinity chart, global root monodromy and Ricci-flat/GH metric remain missing.'),
 ('corpus','Post-blind primary-source mechanisms and orthogonal intake','theory327-corpus.md','theory327-corpus.json',['literature','historical-reopening'],'Selected source passages and standard premises only; no wholesale proof approval or mirror management.'),
 ('search','Eight exact supplied ports and corrective sketch feedback','theory327-search.md','theory327-native-probes.json',['search','meta-grammar','automata'],'Prospective semantic questions but post-proof concrete ASTs; no generic record binding, learned ranking gain or autonomous first-origin theorem discovery.'),
 ('halo','Fresh blind and conditioned four-client sentinel','theory327-conditioned-halo.md','theory327-conditioned-halo.json',['benchmarks'],'All15 broad hard gates remain open, with native bounded partial discharges and preserved Theory271 scoped exchange.'),
 ('policy','Grouped trajectories with closed training readiness','theory327-policy.md','theory327-policy.json',['trajectory','search'],'Export and deterministic checks only; no independent learned holdouts, new weights, RL or trained improvement claim.')]

def schemas():
 from theory327_interfaces import SPECS
 slugs=['tropical','tropical','Hodge','rdic','specialization','rdic','artin','wave41']
 rows=[(n,[i],o,s,['strict literal receiver; inspect all internal construction and debt flags']) for (n,i,o,_),s in zip(SPECS,slugs)]
 rows += [
 ('EnumerativeIncidentCompiler',['FiniteExactRationalOffsetBasis','CompleteZeroMomentEndpointChain'],'FiniteNativeIncidentFilling','tropical',['enumerate all rational heights; eventual termination not an efficiency theorem; bounded pool miss is not nonfillability']),
 ('ThetaIsogenyDivisor',['PositiveMarkedRiemannMatrix','CommutingIntegralIsogeny'],'AlgebraicDivisorAndMarkedTropicalPullback','tropical',['specified family and genuine lattice map; Chern and homology matrices use complementary indices']),
 ('VertexGenusFoldResidual',['InitialNewtonCurvePackets','MarkedTropicalGraph','ActualDivisorAdjunction'],'EnrichedGenusConsistency','tropical',['local initial geometry is retained; no unconstructed global semistable model inferred']),
 ('LocalCutMembraneObstruction',['ActualTwoFibreCut','NativeFibreDualGraph'],'LocalNonBoundaryAndGlobalMembraneDebt','Hodge',['actual primitive cut/specialization; local obstruction does not prohibit a K3 membrane']),
 ('NormalizedSuffixBarLog',['DeclaredRelativeDGA','UnitLogNormalization','FDecWFiltration'],'AllArityCoherentFiniteBarAction','relative',['finite words; suspension signs and endpoint equivariance; inherited W unchanged and obstructed']),
 ('MixedClusterSecondResponse',['CommonSelfAdjointDomain','BoundedParameterDirections','CertifiedExteriorGap'],'TraceHessianAndProjectorSecondVariation','rdic',['rank-two cluster; internal eigenvector denominators not used for cluster response']),
 ('NativeAvoidedCrossing',['PositiveScalarGroundOverlap','SchurComplementRemainder','NonzeroCouplingFloor'],'QuantitativeInternalGap','rdic',['declared parameter window and coupling floor; no uniform positive gap at zero coupling']),
 ('VectorCubicCorrection',['ActualOperatorInverse','ExplicitVectorTrial','CubicBallAndResidualBounds'],'LocalActualDomainSolution','rdic',['nonlinearity norm-square times vector; inverse acts on entire Linfinity ball; no KE conclusion']),
 ('NoncyclicTwistedLog',['TorusCoverKoszulComplex','MarkedRankOneLocalCoefficient','UniformLogTailGate'],'DeckEquivariantTraceLogLimit','specialization',['Cn x Cn left deck action; positive holonomies need not be unitary; kernel convention and critical branch retained']),
 ('DerivedTraceKoszulLimit',['FiniteFreeCoordinateKoszulTower','SurjectiveTraceBonds','CorrectDegreeConversion'],'CompletedCharacterModuleDerivedLimit','artin',['trace rather than pullback; explicit acyclic positive-Tor tower; fixed finite dimension; not arbitrary solid exchange']),
 ('MarkedQuarticReconstruction',['NonzeroQuarticTarget','ActualRootAndDerivativeMark'],'FiniteChartInverseOrBoundaryResidual','wave41',['zero-root plus marking distinguishes removable and omitted branches; infinity chart not provided']),
 ('NonsplitStackTangent',['WeightedCoxQuotient','TangentJacobianCocycle','InertiaRepresentation'],'NonsplitBundleAndCoarseDescentObstruction','wave41',['weights1,1,2 or1,1,3; character-zero determinant does not imply trivial fibre inertia']),
 ('SmoothKummerGreen',['NormalizedEvenSmoothBumps','ExceptionalNeighborhoodGuard','MeanZeroCircleGreenKernel'],'ExactPotentialAndCoordinateMetricBounds','wave41',['fixed irrational semipositive class; circle estimates not unknown Ricci-flat norms'])]
 return rows

WORKS=[]
for slug,titles in [
 ('tropical',['Terminating exact-offset incident compiler','Steiner filling and minimal two-segment theorem','Complete higher-moment native separator','Specified analytic abelian theta family','Native isogeny divisor and adjugate marked class','Six-vertex local genus fold residual']),
 ('Hodge',['Actual cut specialization and primitive graph class','Local membrane obstruction versus ambient filling','Regularized regulator input and forced-pole consistency']),
 ('relative',['Next normalized relative bar coherence','All-arity suffix logarithmic action','Declared DecW and inherited-W separator','Finite Betti-Tate comparison boundary']),
 ('rdic',['Full mixed cluster trace Hessian','Actual-domain projector second response','Quantitative internal avoided-crossing gate','Second vector-cubic residual family']),
 ('specialization',['Noncyclic deck-equivariant local-coefficient complex','Two-variable trace spectral distribution','Critical kernel and logarithmic convergence guards']),
 ('artin',['Trace-compatible finite Koszul chain bonds','Derived coordinate-tower limit and degree conversion','Opposite pullback limit and variance obstruction']),
 ('wave41',['Generic marked quartic finite-chart inverse','Removable versus unramified omitted branch','Nonsplit stack tangent cocycles and inertia','Smooth Kummer Green potential and bounds']),
 ('corpus',['Post-blind exact primary-source intake']),
 ('search',['Sixty prospective declaration contacts adjudicated','Eight native ports and recursive corrective feedback']),
 ('halo',['Four-client blind and conditioned sentinel']),
 ('policy',['Origin-grouped trajectory and closed training gate']),
 ('main',['Independent mathematical review and selective Lean','Integrated scope audit and strongest successor'])]:
 path='theory327-main-integration.md' if slug=='main' else next(c[2] for c in COMPONENTS if c[0]==slug)
 WORKS.extend((title,path) for title in titles)
def c(slug,v,l,target,kind,coefficient,scope):return(slug,v,l,target,kind,{'coefficient':coefficient,'scope':scope})
COORDS=[
 c('moment-grades',[6,12,3],['moment0','moment1','moment2'],'tropical','MomentModuleGradedDimension','Q','U4,p2,R span1 sqrt2 sqrt3'),
 c('minimal-filling',[2,2],['offset tensor rank','minimal incident segment count'],'tropical','NativeFillingComplexity','Z','endpoint e1+sqrt2e2, coefficient e1 wedge e2'),
 c('theta-Chern',[[5,4],[4,5]],{'rows':['real1','real2'],'columns':['imaginary1','imaginary2']},'tropical','MarkedChernPairingMatrix','Z','M transpose M for specified surface isogeny'),
 c('theta-marked',[[5,-4],[-4,5]],{'rows':['gamma1','gamma2'],'columns':['e1','e2']},'tropical','FullMarkedCycleMatrix','Q','adjugate Chern matrix in original Pi-period basis'),
 c('theta-cover',[9,3],['complex isogeny degree','tropical covering degree'],'tropical','VarianceResolvedCoverDegree','Z','same integral M acts on two complex period copies and one tropical copy'),
 c('genus-residual',[4,6,10],['graph genus','sum initial vertex genera','divisor arithmetic genus'],'tropical','EnrichedGenusFoldProfile','Z','six Newton cubics; no global semistable model claimed'),
 c('higher-moment-hostile',[0,0,1],['zeroth','first','second'],'tropical','CompleteMomentResidual','Q','coefficient e3 wedge e4 at mixed e1 and sqrt2e2 square'),
 c('local-graph-profile',[4,4,1],['I4 vertices','I4 edges','graph H1 rank'],'Hodge','ActualCutDualGraphProfile','Z','local two-fibre union after actual common resolution; global membrane distinct'),
 c('bar-core-signs',[-1,1,-1,1,-1,1,-1,1],['n1','n2','n3','n4','n5','n6','n7','n8'],'relative','NormalizedBarCoreCoefficient','Q','all-c0 suffix, c_i has opposite sign, suspended convention'),
 c('internal-gap',['21917/65536','1/16'],['ground overlap lower','uniform internal gap lower'],'rdic','NativeAvoidedCrossingBounds','Q','default potential window and coupling abs e between1/8 and1/4; positive gap not claimed at zero coupling'),
 c('cubic-correction',['12/35','9/1120','12/1111'],['inverse Linfinity upper','contraction constant','solution correction upper'],'rdic','CertifiedVectorCubicBounds','Q','default actual domain and vector norm-square cubic; not geometric KE'),
 c('derived-Artin-Tor',[1,2,1],['Tor0','Tor1','Tor2'],'artin','CoordinateKoszulDimension','F2','g=b=1,level1,m2; perverse i=1-r'),
 c('derived-Artin-trace',[1,0,0],['Tor0','Tor1','Tor2'],'artin','ActualTraceTransitionRank','F2','g=b=1,level1 to2, positive Tor maps zero'),
 c('stack-tangent-Chern',[[4,5],[5,7]],{'rows':['P112','P113'],'columns':['c1 coefficient','c2 coefficient']},'wave41','StackTangentChernProfile','Z','Euler sequence with nonzero h squared; discriminants -4 and -3'),
 c('stack-splitting-discriminant',[-4,-3],['k2','k3'],'wave41','NativeSplittingObstruction','Z','a+b=k+2 and ab=2k+1 impossible over reals'),
 c('circle-Green-bounds',['1/6','1','1/(4*pi^2)'],['potential Linf','first derivative Linf','L2 inverse norm'],'wave41','GuardedGreenResponseBounds','R','coordinate circle operator, not Ricci-flat geometric norm'),
 c('smooth-bump-derivatives',[1,4,148],['D0','D1','D2'],'wave41','AllOrderDerivativeRecurrenceSeed','Z','exp(-1/(1-t squared)), polynomial coefficient factorial bounds')]
if __name__=='__main__':
 install('theory327-publication-spec.json',json_data({'title':'Native synthesis, algebraic lifting and coherent analytic transport','components':COMPONENTS,'schemas':schemas(),'works':WORKS,'coordinates':COORDS}))
 print(len(WORKS),len(schemas()),len(COORDS))

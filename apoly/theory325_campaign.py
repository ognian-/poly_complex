"""Main-owned mathematical publication specification, not theorem counts."""
from theory257_adjudication import install,json_data
COMPONENTS=[
 ('specialization','Native cyclic cover metric and no-gap trace control','theory325-specialization.md','theory325-specialization.json',['poly','factorization','RDIC','spectral','metrics','fold'],'Finite etale cyclic cover on r>0; Haar trace differs from point-cover traces. Uniform logarithmic integrability proved on [1/2,2], not arbitrary deck groups.'),
 ('rdic','Isolated cluster response through internal crossings','theory325-rdic.md','theory325-rdic.json',['RDIC','spectral','object-per-dimension'],'Bottom rank-two cluster with actual differential domains. Outer gap required; no off-diagonal coupling or arbitrary interior cluster concavity.'),
 ('fold','Multiplicative relative geometry and coherent projections','theory325-fold.md','theory325-fold.json',['Work2','fold','poly','categorical-Kahler'],'Actual associative relative algebra; projections coherent not strict. Full singular-Betti multiplicativity, coherent module-algebra and global categorical comparison remain.'),
 ('Hodge','Effective Kummer matching period and two-fibre exactness wall','theory325-hodge.md','theory325-hodge.json',['Hodge','poly','factorization','Work2','categorical-Kahler'],'Effective closed-cycle period is not a regulator remainder. Inhomogeneous forcing and normalized extension data, native octic correspondence and general cycle construction remain.'),
 ('corpus','Exact-source adapters and relative-log reopening','theory325-corpus.md','theory325-corpus.json',['literature','historical-reopening'],'Five source-scoped readings, not automatic theorem imports; source one-fibre and filtered-bar hypotheses retained.'),
 ('search','Typed literal analyses and construction sketches','theory325-search.md','theory325-native-probes.json',['search','meta-grammar','automata'],'Concrete ASTs post-proof. No generic record-to-port binding or autonomous first-origin discovery.'),
 ('halo','Fresh four-client blind and conditioned halo','theory325-conditioned-halo.md','theory325-conditioned-halo.json',['benchmarks'],'All fifteen broad obligations remain open; scoped Theory271 condensed products and countable-tower progress retained.'),
 ('policy','Family-grouped trajectory readiness','theory325-policy.md','theory325-policy.json',['trajectory','search'],'Four grouped origins; learned temporal/lineage gain not measured. No training, weights or automatic promotion.')]
def schemas():
 from theory325_interfaces import SPECS
 slugs=['specialization','rdic','fold','Hodge']
 rows=[(n,[i],o,s,['literal bounded supplied inputs; constructed analysis does not discharge its negative inner flags']) for (n,i,o,_),s in zip(SPECS,slugs)]
 rows += [
 ('CyclicEtalePositiveMetric',['CyclicEtaleCover','PositiveRadius','UnitCircleBase'],'GeometricTraceGramAndBalancedIsometry','specialization',['monomial versus balanced basis; normalized fibre trace; r>0']),
 ('HaarNoGapLogControl',['CyclicCoverHaarLaplacian','RadiusInHalfToTwo'],'UniformLogTailAndContinuousFKDeterminant','specialization',['diffuse zero atom absent; N(lambda)<=sqrt(lambda); not moving finite-cover approximation']),
 ('MovingCoverLogSeparator',['RootSamplingCover','RadiusOnePlusSuperexponentialRoot'],'WeakConvergenceWithoutLogConvergence','specialization',['operator varies with cover degree; not a counterexample to fixed-operator approximation']),
 ('BottomClusterResponse',['ActualCommonSelfAdjointDomain','PositiveBoundedPerturbation','OuterSpectralGap'],'ClusterResponseHessianAndResidualCertificate','rdic',['bottom cluster only; internal crossings allowed; actual domain not Ritz surrogate']),
 ('RelativeRightConeProduct',['ActualMarkedAlgebraicPair','OrderedAWProduct','EndpointRestriction'],'NativeNonunitalRelativeDGA','fold',['right-cone signs; naive kernel weight not filtered equivalence']),
 ('CoherentBarProjection',['StrictMultiplicativeInclusion','FilteredChainSDR','ConilpotentTensorBar'],'AllArityProjectionAndGaugeSimplices','fold',['finite perturbation series each length; dimension1 coalgebra homotopy, higher bar-chain coherences']),
 ('RelativeLogModulePairing',['CompactSupportTwistedLogComplex','OrdinaryLogOneForm'],'NonzeroRelativeLogPairing','fold',['distinct receivers; period2*pi*i; not internal B multiplication']),
 ('KummerEffectiveMatchingPeriod',['ActualKummerFamily','MarkedGraphDifference','PositiveIntegralBranches'],'CertifiedComplexPeriodDisk','Hodge',['0<|a+1|<=1/8; pullback and quotient degree fixed; no regulator-radius inference']),
 ('TwoFibreExactnessWall',['FixedTwoCriticalValueDomain','PrimitiveMatchingCoordinate','NonzeroPeriod'],'PhaseQualifiedExactnessObstruction','Hodge',['given form; pointwise punctured phase possible, continuous nonzero extension across center impossible']),
 ('NormalFunctionExtensionDebt',['HomogeneousPeriodEquation','ProjectedResidue'],'NamedInhomogeneousAndInitialDataDebt','Hodge',['obstruction certificate only, not native normal-function constructor'])]
 return rows
WORKS=[]
for slug,titles in [
 ('search',['Frozen semantic questions and source contacts','Literal receiver instantiation and guarded sketch feedback']),
 ('specialization',['Finite etale cyclic algebra and geometric positive trace','Balanced metric and genuine cover transport','Incidence-resolved spectral distribution','Uniform logarithmic tails without a spectral gap','Moving finite-cover determinant separator']),
 ('rdic',['Actual-domain isolated bottom-cluster theorem','Residual-to-projection and Hessian bounds','Crossing block family and complete heat tail']),
 ('fold',['Actual associative AW relative product','Strict finite inclusion and all-gauge projection obstruction','All-arity filtered bar perturbation','Coherent gauge simplices in all dimensions','Nonzero relative-log module pairing']),
 ('Hodge',['Fixed two-fibre domain and integral matching coordinate','Common vanishing cycle and outer boundary monodromy','Kummer graph period with exact normalization','Effective complex period disk and Hodge coefficient','Exactness wall and phase winding','Derived period ODE and extension-data separator']),
 ('corpus',['Readonly five-source mechanism intake','Historical relative-log and categorical reopening']),
 ('halo',['Four-client blind and conditioned benchmark consequences']),
 ('policy',['Grouped trajectory readiness and leakage boundary']),
 ('main',['Independent receiver-local adjudication','Selective Lean algebraic kernels','Synthesis and strongest successor'])]:
 p='theory325-main-integration.md' if slug=='main' else next(c[2] for c in COMPONENTS if c[0]==slug)
 WORKS.extend((title,p) for title in titles)
def c(slug,values,labels,target,kind,coefficient,scope):
 return (slug,values,labels,target,kind,{'coefficient':coefficient,'scope':scope})
COORDS=[
 c('cyclic-Gram',['1','1','1'],['1','x','x^2'],'specialization','GeometricGramDiagonal','Q','n3 r1 unit-circle normalized fibre trace'),
 c('cyclic-gap-support',['0','4'],['lower','upper'],'specialization','DiffuseSpectralSupport','R','r1 Haar Laplacian |U-1|^2; zero atom0'),
 c('log-UI-exponent',['1/2'],['CDF exponent'],'specialization','UniformSpectralTailExponent','R','r in[1/2,2], N(lambda)<=sqrt(lambda), 0<lambda<1'),
 c('point-diffuse-kernel',['1/3','0'],['point z1 kernel','Haar kernel'],'specialization','DifferentTraceKernelProfiles','Q','n3 r1; different traces, not a contradiction'),
 c('cluster-rank',[2],['spatial rank'],'rdic','IsolatedBottomClusterRank','Z','actual singular and regular blocks, coefficient multiplicity not yet applied'),
 c('relative-chain-profile',[1,2,1],['degree0','degree1','degree2'],'fold','RetainedRelativeChainRanks','Q','B with e,c0,ci,v; de=c0+ci'),
 c('bar-nonlinearity',['-1/4'],['coefficient of se'],'fold','HigherProjectionCoefficient','Q','Pbar_2(sg0,sf0[0]), gauge1/2; stated suspension signs'),
 c('relative-log-pairing',[1],['coefficient'],'fold','RelativeLogCupCoefficient','Q','[g0]*[dlog z]=[b-1]; period 2*pi*i retained'),
 c('two-fibre-Betti',[1,1,4],['H0','H1','H2'],'Hodge','DomainBettiVector','Z','fixed W_a; all higher homology0'),
 c('component-quotient',[3,1,2],['component rank','free quotient rank','V+Zbeta index'],'Hodge','IntegralMatchingProfile','Z','H2 rank4; V saturated, gamma primitive quotient and beta twice gamma modulo V'),
 c('period-disk',['1/8','272/1029','1/4'],['radius','exact lower constant','weaker lower constant'],'Hodge','EffectiveClosedPeriodBound','Q','|Z|>=constant*pi^2*|epsilon|; NOT regulator radius'),
 c('Hodge-coefficient',['49/65536'],['quadratic lower coefficient'],'Hodge','EffectiveHodgeProjectionBound','Q','c(a)>=1+coefficient*|a+1|^2 on radius1/8; regular extension term absent')]
if __name__=='__main__':
 install('theory325-publication-spec.json',json_data({'title':'Effective matching periods, coherent relative products and geometric trace control','components':COMPONENTS,'schemas':schemas(),'works':WORKS,'coordinates':COORDS}))
 print(len(WORKS),len(schemas()),len(COORDS))

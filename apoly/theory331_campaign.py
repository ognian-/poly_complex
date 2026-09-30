"""Receiver-local recovery inventory, not a multiplication of theorem counts."""
from theory257_adjudication import install,json_data
COMPONENTS=[
 ('compiler','Actual residual cubic surface and integral Chow relation','theory331-geometry.md','theory331-geometry.json',['poly','factorization','Hodge','Work2'],'A degree-six representative in the old rank-two span, not Hodge exhaustion, smoothness or irreducibility.'),
 ('work2','Derived cylinder cover, integral fillings and geometric cup transport','theory331-work2.md','theory331-work2.json',['Work2','fold','object-per-dimension','ETP'],'Native filling is proved only for the declared full cylinder chain receiver; no generic observer-zero implication.'),
 ('Hodge','Ambient normal-pole separator and finite overlap comparison','theory331-hodge.md','theory331-hodge.json',['Hodge','Fox-H','object-per-dimension','circulation'],'A corrected cut is not a smooth corrected ambient form; finite convex overlap descent is not global Kummer regulator normalization.'),
 ('metric','Boundary-flux harmonic gluing on the actual metric','theory331-metric.md','theory331-metric.json',['metrics','spectral','RDIC','fold'],'The weak solution and trace quotient are theorem-defined; no explicit Green kernel, global Ricci-flat metric or canonical meromorphic correction.'),
 ('artin','Continuous section fracture and pointwise-invisible derived debt','theory331-completion.md','theory331-completion.json',['condensed-perfectoid','object-per-dimension','fold'],'Declared coordinate/Tate topology and ordinary module Rlim only; no solidification, arbitrary profinite client or unbounded T179 discharge.'),
 ('corpus','Post-blind transferable mechanisms and source scope','theory331-corpus.md','theory331-corpus.json',['literature','historical-reopening'],'Selected read-only source mechanisms, not whole-paper endorsement or new autonomous literature discovery.'),
 ('search','Guarded realization services and prospective question feedback','theory331-search.md','theory331-native-probes-v1.json',['search','automata','meta-grammar'],'Concrete ASTs supplied after manual proofs; no automatic atlas record binding or measured discovery acceleration.'),
 ('halo','Fresh four-client sentinel and conditioned bounded advances','theory331-conditioned-halo.md','theory331-conditioned-halo.json',['benchmarks'],'All fifteen broad benchmark hard gates stay open; fresh and reused roles are explicitly distinguished.'),
 ('policy','Canonical grouped trajectories and closed training gate','theory331-policy.md','theory331-policy.json',['trajectory','search'],'Deterministic export/evaluation only; no trained weights, independent-sample count or holdout gain.')]

def schemas():
 from theory331_interfaces import SPECS
 rows=[(n,[i],o,s,['strict actual literal packet; residual and authority retained']) for (n,i,o,_),s in zip(SPECS,['compiler','work2','Hodge','metric','artin'])]
 rows += [
 ('ResidualCompleteIntersection',['ActualSmoothCubic','OrderedScrollMinors','ExceptionalLinearComponent'],'ResidualSurfaceCycle','compiler',['J intersection L retained; no reduced/smooth assertion']),
 ('ExplicitPrincipalDivisorSum',['FundamentalThreeCycles','NonzeroRationalFunctions','NormalizationPushforward'],'IntegralChowRelation','compiler',['six actual functions; scheme multiplicities retained']),
 ('DependentGeometricProducer',['ActualResidualSurface','IntegralChowRelation'],'OldSpanGeometricRepresentative','compiler',['new support, not new independent Hodge class']),
 ('DerivedCoverSpecialization',['ActualTorusCover','IntegralDeckHomomorphism','OrientedChainBasis'],'CylinderDGAModel','work2',['Tor retained; no naive tensor homology']),
 ('LaurentNativeFilling',['FullCylinderChainComplex','IntegralLaurentCycle','ZeroEvaluationAtOne'],'ExplicitIntegralTwoChain','work2',['exact division by z-1; native bounded coefficient input']),
 ('GeometricCupTransport',['OrientedTorus','IntegralOneClasses','ActualCylinderCover'],'NativeCupPullback','work2',['geometric form periods and chain degrees distinct']),
 ('AmbientNormalPoleSeparator',['ActualTubeCoordinates','MeromorphicOneForm','NonzeroExteriorDerivativePole'],'NoScalarSmoothCorrection','Hodge',['scalar dQ leaves d beta unchanged; no exclusion of other corrections']),
 ('FiniteOverlapTotalization',['CommonCenterConvexOverlaps','PointedIntegrationComparisons','SignedCechHomDifferential'],'NativeFiniteDescent','Hodge',['D=delta+(-1)^p partial; not arbitrary cover/global normalization']),
 ('BoundaryFluxSchur',['ActualMetric','H01Coercivity','InterfaceTraceQuotient'],'NativeHarmonicGluing','metric',['common trace and opposite conormal flux, outer flux preserved']),
 ('IndependentForcingDefect',['NonmanufacturedPositiveForcing','NonnegativeBumpTrace','HarmonicPositivity'],'NonzeroPatchFluxResidual','metric',['f=1; not a fabricated solution forcing']),
 ('ContinuousSectionFracture',['ConvergentSequenceProfiniteSpace','DeclaredCoordinateTopologies','ContinuousPrincipalPartLift'],'ExactSectionFracture','artin',['discrete source topology rejected']),
 ('ContinuousRoosObstruction',['StationaryInjectiveModuleTower','ContinuousMovingSupportSections','DiscontinuousForcedDiagonal'],'PointwiseInvisibleH1','artin',['ordinary A-module Rlim, not a claimed sheaf derived comparison']),
 ('FiniteFreeCompletedBaseChange',['FiniteFreeBaseModule','FiniteStageSectionSurjections','AdicCompletion'],'ContinuousAdicSections','artin',['algebraic tensor alone misses x^n sequence'])]
 return rows

WORKS=[]
for slug,titles in [
 ('compiler',['Exact scroll-cone and exceptional-plane decomposition','Actual degree-six residual surface cycle','Six explicit principal divisor certificates','Integral Chow relation and dependent Gram coordinate']),
 ('work2',['Native cylinder cover from the actual torus map','Derived Koszul specialization and oriented basis','Explicit integral Laurent cycle fillings','Original geometric cup and rank-law transport']),
 ('Hodge',['Actual normal chart and ambient derivative pole','Cut-to-current extension and retained normalization debt','Signed finite convex-overlap comparison']),
 ('metric',['Actual metric interface and trace quotient','Harmonic Schur gluing and opposite flux','Nonmanufactured positive forcing defect','Retained outer boundary current']),
 ('artin',['Declared profinite section topology','Exact continuous coefficient fracture','Pointwise-invisible stationary derived obstruction','Finite-free completed section base change']),
 ('corpus',['Read-only post-blind mechanism intake and historical reopening']),
 ('search',['Prospective source contacts and receiver-local dispositions','Five guarded native realization services','Bounded missing-producer sketches and hostile controls']),
 ('halo',['Fresh four-client sentinel and conditioned no-change gates']),
 ('policy',['Grouped deterministic trajectories and explicit no-training gate']),
 ('main',['Independent mathematical challenge and selective formal kernels','Integrated synthesis and strongest successor'])]:
 p='theory331-main-integration.md' if slug=='main' else next(c[2] for c in COMPONENTS if c[0]==slug)
 WORKS.extend((t,p) for t in titles)

def coordinates():
 def c(s,v,l,t,k,coef,scope):return(s,v,l,t,k,{'coefficient':coef,'scope':scope})
 return [
 c('cycle-degrees',[3,3,6,3,12],['cone Sigma','old S','residual U','exceptional V','quadric section Z'],'compiler','ActualCycleDegreeProfile','Z','same pinned cubic; fundamental scheme cycles'),
 c('residual-Gram',[[3,3,6],[3,7,2],[6,2,16]],{'rows':['h2','S','U'],'columns':['h2','S','U']},'compiler','IntegralIntersectionGram','Z','rank2; U=3h2-S, not full Hodge dimension'),
 c('Chow-relation',[-3,1,1],['Z02','S','U'],'compiler','NativePrincipalDivisorRelation','Z','six rational functions on actual carriers'),
 c('derived-cover',[1,1,0],['Tor0 rank over S/(z-1)','Tor1 rank','higher Tor nonzero'],'work2','DerivedCoverProfile','Z','actual cylinder; integer chain degree separate'),
 c('cup-transport',[1,-1,0],['torus alpha cup beta','torus beta cup alpha','cylinder degree2 pullback'],'work2','GeometricCupProfile','Z','chosen orientation and actual covering map'),
 c('ambient-pole',[5,6,0],['normal coefficient leading pole','d beta leading pole','scalar exact smoothing exists'],'Hodge','AmbientNormalPoleProfile','Z','actual local tube and marked branch; logical last coordinate'),
 c('overlap-degrees',[-1,-2,-3],['K degree','J degree','N degree'],'Hodge','CechHomComparisonDegrees','Z','finite common-center convex overlaps, total signs retained'),
 c('flux-gluing',[1,1,1],['matching trace required','opposite conormal sum zero required','outer flux retained'],'metric','BoundaryFluxAuthorityProfile','logical flags','actual patch H01 weak receiver; not explicit kernel'),
 c('section-fracture',[1,0,1],['coordinate-topology exactness','discrete-source lift','moving support required'],'artin','ContinuousFractureProfile','logical flags','T=omega+1, fixed topology and coefficient'),
 c('pointwise-H1',[1,0,0],['nonzero section class','nonzero point evaluations','higher Hi nonzero'],'artin','PointwiseInvisibleDerivedProfile','logical flags','ordinary A-module Rlim of declared tower'),
 c('completed-basechange',[0,1],['algebraic tensor contains h(n)=x^n','completed tensor contains h'],'artin','FiniteFreeSectionCompletionProfile','logical flags','finite free module and surjective finite stage system')]

def build():
 install('theory331-publication-spec-v1.json',json_data({'schema':'Theory331PublicationSpec-v1','title':'Native boundary realization, geometric residual cycles and pointwise-invisible section debt','components':COMPONENTS,'works':WORKS,'schemas':schemas(),'coordinates':coordinates(),'historical_source_role_coverage':279845,'work_addresses_not_independent_theorems':True,'automatic_promotions':0}))
if __name__=='__main__':build()

"""Main-adjudicated campaign scopes; work addresses are recovery units."""
from theory257_adjudication import install,json_data
COMPONENTS=[
 ('specialization','Finite-flat regular representation and collapsing trace spectra','theory322-specialization.md','theory322-specialization.json',['poly','factorization','RDIC','spectral','Fox-H','metrics','fold'],'Actual u^r=t receiver, supplied coefficient metric and normalized parameter trace; not a general nearby-cycle functor or an inferred atom.'),
 ('rdic','Nonharmonic singular channel and unequal transmission spectrum','theory322-rdic.md','theory322-rdic.json',['RDIC','spectral','object-per-dimension'],'Actual named channel/domains only; no unrestricted transmission classification or discrete-Lie globalization.'),
 ('fold','Relative cone repairs retaining boundary flux and periods','theory322-fold.md','theory322-fold.json',['Work2','fold','poly','categorical-Kahler'],'Off-face primitive differs from nonzero full-costar Thom class; cone boundary data do not erase flux or supply a rational W/F/DB inverse.'),
 ('Hodge','Actual quadric nondivisor class and nodal higher-cycle input','theory322-hodge.md','theory322-hodge.json',['Hodge','poly','factorization','Work2'],'Changed quadric/K3 receivers, not an octic correspondence; generic indecomposability remains source-scoped with exact hypotheses.'),
 ('corpus','Readonly higher-cycle sources and orthogonal cellular reopening','theory322-corpus.md','theory322-corpus.json',['literature','historical-reopening'],'Selected primary mechanisms and actual local reconstruction; source theorem is not a certified numeric parameter or a universal cycle inverse.'),
 ('search','Frozen questions and guarded construction feedback','theory322-search.md','theory322-native-probes.json',['search','meta-grammar','automata'],'Post-proof literal execution is not autonomous discovery, generic record binding or measured ranking improvement.'),
 ('halo','Four-client blind and conditioned review','theory322-conditioned-halo.md','theory322-conditioned-halo.json',['benchmarks'],'All fifteen broad obligations remain open; named new receivers do not silently change standing targets.'),
 ('policy','Origin-grouped trajectory evaluation','theory322-policy.md','theory322-policy.json',['trajectory','search'],'No training or learned holdout gain; related receipts count as one mathematical origin.')]

def schemas():
 from theory322_interfaces import SPECS
 rows=[(n,[i],o,'Hodge' if f.__name__=='hodge' else f.__name__,['literal supplied input; inspect negative and source-scoped result flags']) for n,i,o,f in SPECS]
 rows += [
  ('RegularRepresentationSpecialization',['FiniteFreeMonogenicAlgebra','OrderedCoefficientBasis'],'CommutingSpecializationSquare','specialization',['actual quotient u^r=t; fixed basis, not an arbitrary nearby-cycle functor']),
  ('CollapsingSpectralMeasure',['CompanionOperator','PositiveTrace','NormalizedParameterMeasure'],'WeakSpectralLimitWithKernelJump','specialization',['fixed coefficient metric; weak convergence does not preserve zero mass']),
  ('MetricSensitiveCollision',['EvaluationMetric','FixedCoefficientMetric'],'DegeneratingSimilarityResidual','specialization',['root-evaluation metric becomes singular; keep trace and metric distinct']),
  ('SingularChannelSpectralReduction',['ActualClosedComplex','SignedAdjointDomain','ReducingSingularPair'],'ScalarDeterminantSpectralFamily','rdic',['named power-one channel; complete boundary/domain hypotheses']),
  ('UnequalTransmissionResponse',['ActualMatchingDomain','PositiveUnequalLengths'],'ScaleDependentSecularGap','rdic',['fixed metric; equal-length isospectrality not generalized']),
  ('RelativeConeFluxRepair',['ActualFormGauge','RestrictionMap','BoundaryFlux'],'FluxRetainingRelativeCorrection','fold',['off-face and full costar are distinct relative pairs']),
  ('QuadricPrimitiveCycle',['SplitQuadricFourfold','ActualRulingPlanes'],'NondivisorPrimitiveChowClass','Hodge',['changed cellular receiver; no map to native octic supplied']),
  ('NodalExceptionalHigherCycle',['ResolvedNodalFibre','OppositeDivisorFunctions'],'ClosedHigherCycleWithSourceScopedDetector','Hodge',['divisor cancellation checked; nonzero regulator requires source hypotheses and normalization'])]
 return rows

WORKS=[]
def w(p,*titles):WORKS.extend((t,p) for t in titles)
w('theory322-search.md','Frozen successor questions and 48 source contacts','Guarded construction search and corrective feedback')
w('theory322-specialization.md','Actual finite-flat algebra and regular representation','Base change to the nilpotent collision fibre','Trace spectral weak limit and Betti discontinuity','Explicit diffuse collapse with heat and Mellin transforms','Full versus reduced determinant at collision','Degenerating evaluation metric and star-closure jump')
w('theory322-rdic.md','Actual nonharmonic singular-pair Hilbert complex','Signed adjoint and scalar spectral determinants','Unequal-length matching response and lost isospectrality')
w('theory322-fold.md','Off-face gauge repair with a boundary component','Full-costar flux obstruction in the relative cone','Tensor corners and eight retained bulk periods','Geometric integration and higher relative comparison')
w('theory322-hodge.md','Actual ruling planes and rational equivalence','Primitive quadric class outside divisor products','Cellular higher-product limitation','Normalized nodal and exceptional higher-cycle functions','Source-scoped regulator detector and receiver boundary')
w('theory322-corpus.md','Readonly exact-source intake and historical reopening')
w('theory322-conditioned-halo.md','Fresh four-client blind and conditioned deltas')
w('theory322-policy.md','Origin-grouped trajectories with training gate closed')
w('theory322-main-integration.md','Independent mathematical and operational review','Constructive synthesis and next missing comparisons')

def c(s,v,l,t,k,scope):return [s,v,l,t,k,{'coefficient':'Q','scope':scope}]
COORDS=[
 c('quadric-middle',[1,2,1],['divisor-product rank','middle Hodge rank','primitive rank'],'Hodge','GuardedCohomologyRanks','split smooth quadric fourfold, not native octic'),
 c('quadric-primitive',[1,-1],['plane A','plane B'],'Hodge','ChowCoordinates','actual difference A-B outside Q h^2'),
 c('quadric-square',[2],['primitive square'],'Hodge','IntersectionPairing','actual plane normalization'),
 c('flat-length',[4],['scheme length'],'specialization','FiniteFlatDegree','u^4=t, special fibre length four'),
 c('kernel-jump',['0','1/3'],['positive parameter','special fibre'],'specialization','TraceKernelJump','r4,k1,alpha1/3, fixed coefficient metric'),
 c('spectral-first-moment',['37/36'],['uniform t in (0,1/2)'],'specialization','TraceSpectralMoment','r4,k1,alpha1/3, normalized parameter measure'),
 c('metric-condition',['3/2'],['evaluation metric condition exponent'],'specialization','MetricDegenerationExponent','r4 and positive real parameter at zero'),
 c('star-closure',[16,4],['nonunit modulus','unit modulus'],'specialization','StarAlgebraDimension','r4 in fixed coefficient metric, ordinary algebra dimension not trace rank'),
 c('relative-flux',[1,-1,0],['Thom class','boundary flux','repaired exact sum'],'fold','RelativePeriodPairing','full costar pair and closed cone cycle'),
 c('bulk-periods',[8],['retained triple mixed periods'],'fold','PeriodCoordinateCount','actual three-factor disk/link geometry')]

if __name__=='__main__':
 install('theory322-publication-spec.json',json_data({'title':'Relative realizations and specialization-aware spectra','components':COMPONENTS,'schemas':schemas(),'works':WORKS,'coordinates':COORDS}))
 print(len(WORKS),len(schemas()),len(COORDS))

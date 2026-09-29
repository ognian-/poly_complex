"""Main-owned coherent scopes; work addresses preserve proofs, not theorem counts."""
from theory257_adjudication import install,json_data
COMPONENTS=[
 ('specialization','All-rank finite-flat star collisions and metric transport','theory324-specialization.md','theory324-specialization-v2.json',['poly','factorization','RDIC','spectral','metrics','fold'],'Actual new finite-flat family; fixed trace/metric/measure. Uniform bounds conditional, not arbitrary affiliated-operator transport.'),
 ('rdic','Actual-domain response and heat certificates','theory324-rdic.md','theory324-rdic.json',['RDIC','spectral','object-per-dimension'],'Named singular domain and bounded exact certificates; no arbitrary extension or sampled universal gap.'),
 ('fold','Native algebraic relative-pair gauges and mixed weights','theory324-fold.md','theory324-fold.json',['Work2','fold','poly','categorical-Kahler'],'New algebraic relative receiver; old depth-shifted filtration unchanged; no automatic global categorical arrow.'),
 ('Hodge','Projected K3 degeneration and equivariant sixfold splitting','theory324-hodge.md','theory324-hodge.json',['Hodge','poly','factorization','Work2'],'Nearby divisor quotient differs from central NS. Effective remainder/radius and native octic correspondence remain missing.'),
 ('corpus','Exact-source normal-function and local categorical challenge','theory324-corpus.md','theory324-corpus.json',['literature','historical-reopening'],'Local one-singular-fibre hypotheses cannot silently globalize across a two-fibre collision.'),
 ('chart','Enforced advisory-chart code closure','theory324-chart.md','theory324-chart-validation-v1.json',['search','storage'],'Checked source integrity under trusted interpreter/guard, not malicious-process isolation or mathematical promotion.'),
 ('search','Typed questions and receiver-local construction feedback','theory324-search.md','theory324-native-probes.json',['search','meta-grammar','automata'],'New concrete ASTs are post-proof; no autonomous discovery or generic record-to-port binding.'),
 ('halo','Fresh four-client blind sentinels and scoped consequences','theory324-conditioned-halo.md','theory324-conditioned-halo.json',['benchmarks'],'All fifteen standing broad obligations remain open; scoped receiver advances do not substitute targets.'),
 ('policy','Family-grouped trajectory readiness evaluation','theory324-policy.md','theory324-policy.json',['trajectory','search'],'No learned temporal/lineage gain claimed; no training or weights; exact guard control retained.')]
def schemas():
 from theory324_interfaces import SPECS
 rows=[(n,[i],o,'Hodge' if f.__name__=='hodge' else f.__name__,['literal bounded supplied input; inspect conditional and negative flags']) for n,i,o,f in SPECS]
 rows += [
 ('FiniteFlatStarFamily',['NonzeroSlopeFamily','PolynomialBase'],'SquareZeroStarSpecialization','specialization',['actual finite-flat degree d+1; integer degree distinct from trace rank']),
 ('UniformMetricTransport',['NamedDifferential','TwoPositiveMetricBounds','FixedTraceAndMeasure'],'SingularValueAndLogComparison','specialization',['uniform positive constants required; convergence also needs weak/zero-atom hypotheses']),
 ('DiffuseStarLogCollapse',['StarMultiplicationFamily','CoefficientMetric','NormalizedDiffuseTrace'],'KernelJumpAndReducedLogResidual','specialization',['rank d>=2 for collapse; d1 is a no-jump control']),
 ('CertifiedSpectralResponse',['ActualSelfAdjointDomain','RationalTrialSpace','SpectralIsolation'],'ResponseAndHeatEnclosure','rdic',['operator membership and exact tails; not equality with Ritz values']),
 ('NativeRelativeGauge',['AlgebraicMarkedPair','BifilteredCechCone','GaugeHomotopy'],'FilteredRelativeComparison','fold',['unshifted Hodge and shifted complex weight; retain the underlying-acyclic diagonal pair, which is not W-graded acyclic']),
 ('NearbyDivisorProjection',['ResolvedK3Boundary','SpecializedNearbyDivisorLattice'],'NonzeroProjectedBoundary','Hodge',['nearby lattice not full central NS; coefficient guards retained']),
 ('K3PositiveHodgeResidue',['ProjectedBoundary','PositiveK3HodgePlane','AdmissibleLogExpansion'],'ResidueLowerBoundWithEffectiveDebt','Hodge',['bound one; no effective remainder or numerical radius supplied']),
 ('EquivariantMarkedRetract',['ActualQuadricRulings','SignSourceAction','ExtendingCorrespondences'],'IntegralMarkedOrRationalInvariantSplit','Hodge',['no integral invariant retraction in middle-factor class; marked integral retract exists']),
 ('LocalFibreCollisionGate',['ActualEllipticDiscriminant','FixedCentralDisk','OneFibreCategoryTheorem'],'TwoFibreReceiverResidual','corpus',['cannot use one-singular-fibre theorem uniformly on colliding pair'])]
 return rows
WORKS=[]
def w(p,*titles):WORKS.extend((t,p) for t in titles)
w('theory324-search.md','Frozen questions and parent-atlas source adjudication','Conditional construction sketches and corrected feedback')
w('theory324-specialization.md','All-rank finite-flat star geometry','Faithful multiplication and square-zero specialization','Trace ranks and exact determinant packet','Diffuse logarithmic collapse with rank-one control','Uniformly conditioned metric transport')
w('theory324-rdic.md','Domain-valid nested spectral trial spaces','Certified ground-state response','Complete heat trace and explicit tail bounds')
w('theory324-fold.md','Native algebraic two-point relative pair','Unshifted Hodge and shifted complex weights','Explicit relative gauge homotopies','Graded obstruction to erasing an acyclic pair')
w('theory324-hodge.md','Actual specialization of the two nearby root classes','Nonzero boundary modulo the nearby divisor lattice','Positive Hodge projection and residue lower bound','Effective regulator remainder and radius residual','All marked integral product retractions','Invariant rational splitting with sign action','Specialization and decomposable quotient compatibility')
w('theory324-corpus.md','Readonly normal-function source challenge','Local one-fibre category versus a two-fibre collision')
w('theory324-chart.md','Enforced advisory-chart dependency closure','Bounded shared cache and source mutation controls')
w('theory324-conditioned-halo.md','Four-client blind and conditioned benchmark receipts')
w('theory324-policy.md','Grouped trajectory and readiness evaluation')
w('theory324-main-integration.md','Independent mathematical and operational review','All-rank Lean algebraic kernels','Synthesis and strongest successor frontier')
def c(s,v,l,t,k,co,scope):return[s,v,l,t,k,{'coefficient':co,'scope':scope}]
COORDS=[
 c('star-Hilbert',[1,3],['degree0','degree1'],'specialization','LocalAlgebraHilbertProfile','Q','rank3 star central fibre'),
 c('star-kernel',['1/4','3/4'],['positive parameter','central'],'specialization','TraceKernelJump','R','rank3 alpha1/4 Euclidean coefficient metric'),
 c('star-Gram',['9/4096'],['determinant'],'specialization','MetricDeterminant','Q','rank3 slopes1,2,3 t1/2 evaluation metric divided by4'),
 c('metric-factors',['1/6','6'],['lower','upper'],'specialization','ConditionalSpectralComparison','Q','conditional metric bounds G0[1/2,2] G1[1/3,3]'),
 c('nearby-NF',[19,256],['rank','Gram determinant'],'Hodge','DivisorLatticeProfile','Z','displayed trivial fibre-section lattice, not full integral NS saturation'),
 c('projected-beta',[0,1,0,-1],['Eold','Cplus','Enew','Cminus'],'Hodge','ProjectedDivisorCoordinates','Q','projection away from specialized nearby N'),
 c('K3-boundary-square',[-4],['square'],'Hodge','IntersectionPairing','Z','beta unchanged by nearby projection; full central NS quotient differs'),
 c('local-root-index',[2],['index'],'Hodge','LatticeIndex','Z','displayed local root sublattice only'),
 c('residue-lower-bound',[1],['lower bound'],'Hodge','HodgeProjectionBound','R','positive K3 Hodge plane in smooth marked disk; no effective radius'),
 c('marked-projector',[[1,0],[-1,0]],['A','B'],'Hodge','ChowProjectorMatrix','Z','k1 marked projector, not swap invariant'),
 c('invariant-projector',[['1/2','-1/2'],['-1/2','1/2']],['A','B'],'Hodge','ChowProjectorMatrix','Q','sign source action, middle-factor invariant projector'),
 c('relative-Betti',[0,1,1],['H0','H1','H2'],'fold','RelativeBettiVector','Q','P1 relative to two marked points, not old real cone')]
if __name__=='__main__':
 install('theory324-publication-spec-v2.json',json_data({'title':'Projected degeneration, native relative geometry and metric transport',
  'components':COMPONENTS,'schemas':schemas(),'works':WORKS,'coordinates':COORDS}))
 print(len(WORKS),len(schemas()),len(COORDS))

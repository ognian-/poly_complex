"""Main-authored mathematical publication specification and dispositions."""
from theory257_adjudication import install,json_data

COMPONENTS=[
 ('geometry','Four elliptic channels and actual non-Tate32 cycles','theory299-hodge.md','theory299-hodge.json',['poly','factorization','classical-Hodge'],'4504-dimensional complementary projector; no claim this is rational Hodge rank; absolute graph columns and arbitrary cycles unpaid'),
 ('planes','Index-four gluing of marked integral sectors','theory299-hodge.md','theory299-hodge.json',['integral-homology','object-per-dimension','classical-Hodge'],'Integral cycle representatives for glued halves and numeric graph normalization unpaid'),
 ('metric','Guarded marked-ruler realization and collision rigidity','theory299-metric.md','theory299-metric.json',['poly','factorization','Work2','metric'],'Singular chart needs separate real-lift analysis; global source constructibility not admitted'),
 ('conditioning','Fixed-target free-parameter conditioning pilot','theory299-conditioning.md','theory299-conditioning.json',['metric','spectral','numerical'],'Bounded numerical design probe, not a universal optimizer or constructibility proof'),
 ('rdic','Moving coisometric images and exact gauge classification','theory299-transport.md','theory299-transport.json',['RDIC','fold','object-per-dimension'],'Projection transport needs transported differential; no fractional point-set cell or automatic chain equivalence'),
 ('kahler','Full image invariance versus original gauge equivariance','theory299-transport.md','theory299-transport.json',['categorical-Kahler','RDIC'],'Original gauge action and full moment equality require extra conditions; Conjecture5.8 remains open'),
 ('circulation','Native triangle gluing and addressed response inversion','theory299-transport.md','theory299-transport.json',['metric','poly','fold','spectral','circulation'],'Known addressed triangle model only; arbitrary inverse geometry, group spectra and genuine Ricci flow unpaid'),
 ('work2','Moved integral products and exact boundary obstruction','theory299-native.md','theory299-native.json',['Work2','poly','integral-products'],'Admissibility is not homologous replacement; explicit boundary correction and integral comparison homotopy unpaid'),
 ('solid','Right coefficient localization and native second-layer products','theory299-native.md','theory299-native.json',['factorization','FilteredSPC','condensed-perfectoid'],'Full right-H conormal, complete multiplication kernel and analytic/solid coefficient realization unpaid'),
 ('coherence','Continuous nonformal Heisenberg receiver','theory299-native.md','theory299-native.json',['associahedron','object-per-dimension','smooth','discrete-Lie'],'Literal simplicial triangulation/sign adapter, infinite-word completion and native H comparison unpaid'),
 ('native','Three supplied exact constructors','theory299-search.md','theory299-native-probes.json',['search','metric','RDIC'],'Literal supplied inputs only; no automatic atlas-record-to-port binding'),
 ('search','Mechanism requests and exact source-contact triage','theory299-search.md','theory299-search-reviewed.json',['reflective','multiscale','abductive','grammar'],'Bounded retrieval yielded contacts rather than autonomous new constructions; missing producer remains explicit'),
 ('halo','Fresh blind and conditioned benchmark halo','theory299-conditioned-halo.md','theory299-conditioned-halo.json',['benchmark-halo'],'All15 broad standing gates remain open despite scoped advances'),
 ('AC','No native Andrews-Curtis trigger','theory299-ac.md','theory299-ac.json',['AC','Work2'],'Metric stiffness and chain gluing do not expand to legal AC moves')]

SCHEMAS=[
 ('MarkedRulerStopExact',['MarkedRulerStopInput'],'MarkedRulerStopCertificate','native',['finite bounded rational inputs, positive radii, q nonzero, exact root']),
 ('MetricTriangleGluingExact',['MetricTriangleGluingInput'],'MetricTriangleGluingCertificate','native',['positive exact heights and common oriented unit interface']),
 ('FullGaugeImageExact',['FullGaugeImageInput'],'FullGaugeImageCertificate','native',['finite rational square blocks, sum c* c=I; distinguish image from original equivariance']),
 ('EllipticFourChannel',['SmoothOcticRootCover','FourNamedEllipticMaps','NativeThetaCorrespondence','NativeBlowupTransfer'],'NonTate32CycleReceiver','geometry',['s²!=4; finite etale coefficient root cover; signed rational cycles, not arbitrary Hodge class']),
 ('IntegralSectorGluing',['AbsoluteMarkedIntegralPairing','Saturated343PlaneLattice','FourCharacterLattice'],'IndexFourGluedLattice','planes',['full unimodular lattice includes degree-one supplement; integral cohomology not integral cycle image']),
 ('StopCollisionRigidity',['NonsingularEliminationChart','PositiveConstraintWeights','ExactStop'],'JacobianHessianKernelCertificate','metric',['repeated root iff infinitesimal rank loss; zero mode not finite flex']),
 ('FullGaugeImageClassification',['IsometricCoefficientFrame','AllCrossProductsCentral'],'FullGaugeInvariantImage','rdic',['complex matrix algebra; original conjugation equivariance requires each block central']),
 ('MovingProjectionTransport',['DifferentiableIsometryFamily'],'KatoProjectionTransport','rdic',['coefficient parameter smooth; chain differential must be transported separately']),
 ('TriangleFrequencyInverse',['AddressedSingleTriangleResponse','KnownUnitBaseModel'],'RecoveredTriangleMetric','circulation',['exact rational response pole and residue; static response or eigenvalues alone insufficient']),
 ('MovedAdmissibleProduct',['SpecifiedMovedIntegralGraphPair','AllStaircaseFaceChecks'],'AdmissibleIntegralProduct','work2',['bounded two-curve family; no homotopy to original graphs without boundary corrections']),
 ('RightKConormalClosure',['NativeHYInjection','ActualKSubfield','RightCoefficientAction'],'LocalizedConormalSubmodule','solid',['S=beta(K0)[Y] nonzero; not arbitrary H[Y] localization or full J']),
 ('SecondIdealLayerFamily',['ActualRhoLambdaReceiver','WholeI3Killed','InfiniteBaseField'],'IndependentSecondLayerWords','solid',['eB^i e with native right-theta parity; no full tensor injectivity']),
 ('HeisenbergContinuousHigher',['TwistedCompactHeisenbergQuotient','InvariantDGAContraction'],'ContinuousNonzeroMasseyReceiver','coherence',['real coefficients; completed projective tensors at fixed length, direct sum lengths; no old simplicial gauge cast']),
 ('MetricFoldResidual',['NativeTriangleStiffness','SpecifiedHiddenVertices'],'StaticResponseWithMetricResidual','circulation',['retain interpolation and vertical energy; forgetting these is lossy']),
 ('FixedTargetConditioningProbe',['SignedQuinticTarget','GuardedParameterFamily','PrecisionAndBudget'],'NumericalConditioningObservation','conditioning',['bounded numerical observation only; no exact global construction claim'])]

WORKS=[]
def works(path,*titles):WORKS.extend((t,path) for t in titles)
works('theory299-hodge.md','Two new degree-eight elliptic maps','Four-channel orthogonality on smooth fibres','Native rank32 non-Tate correspondence','Galois orbit decomposition of new characters','Index-four integral lattice upper bound','Two explicit integral gluing witnesses','Full lattice discriminants and unpaid cycle halves')
works('theory299-metric.md','Guarded marked-ruler inverse','Singular chart versus genuine no-real-lift','Half-radius inverse and obstruction','Root collisions and geometric Jacobian','Positive residual-energy Hessian','Isolated collision versus nonlinear flex','Quintic preparation and signed scaling','Exact non-designed quintic placement')
works('theory299-conditioning.md','Fixed-target parameter conditioning probe')
works('theory299-transport.md','Actual unit-base triangle realization','Native metric interface gluing','Static fold with retained interpolation residual','Addressed frequency inversion','Full-gauge image classification','Image invariant does not mean original equivariance','Gauge strata in a smooth Pauli family','Moving projection and differential-compatibility debt')
works('theory299-native.md','All151 integral staircase face patterns','Moved graph boundary obstruction','Output-scale hostile product family','Actual right-K localization','Strict new conormal denominator','Infinite second ideal-layer family','Native right-action parity in degree two','Heisenberg twisted-face receiver','Nonzero Massey class and finite contraction','Continuous fixed-length completed comparison')
works('theory299-search.md','Three exact supplied search constructors','Fourteen hostile service inputs','Nine frozen source questions and54 contacts','Guarded multi-input mechanism charts')
works('theory299-corpus.md','Read-only source adapter and surprise intake')
works('theory299-conditioned-halo.md','Fresh four-client blind and conditioned halo')
works('theory299-policy.md','Grouped post-outcome trajectory readiness')
works('theory299-ac.md','No native AC trigger')
works('theory299-main-integration.md','Independent review and selective Lean integration')

def coord(slug,values,labels,target,kind,coefficient,guard):
 return [slug,values,labels,target,kind,{'coefficient':coefficient,'scope':guard}]
COORDS=[
 coord('hodge-projectors',[32,10203,4504],['actual nonTate receiver','total algebraic receiver','complementary projector'],'geometry','MarkedProjectorRanks','Q','Actual correspondence ranks; NOT rational Hodge dimensions'),
 coord('new-character-orbits',[4,6],['rank-two Galois orbits','rank-four Galois orbits'],'geometry','GaloisOrbitProfile','Q','32-character sector after two new elliptic channels'),
 coord('sector-gluing',[343,4,347,4,1663,1660],['plane rank','new sector rank','primitive glued rank','gluing index','primitive det exponent2','hyperplane-added det exponent2'],'planes','IntegralLatticeProfile','Z','Absolute markings and full unimodularity; glued halves not yet native algebraic cycles'),
 coord('glued-witness-gram',[[1408,256],[256,1280]],['even witness','odd witness'],'planes','MarkedGramMatrix','Z','Two explicitly tested integral cohomology witnesses'),
 coord('collision-ranks',[2,1,3],['Jacobian rank','Hessian nullity','variables'],'metric','RigidityProfile','R','R=1/2,rho=1,a=1/2,b=-3/2,s=1; isolated stop'),
 coord('singular-no-lift',['1369/1250',1],['minimum direction squared norm','unit direction norm'],'metric','ExactRealLiftSeparator','Q','Positive circle radii but impossible real unit direction'),
 coord('gauge-strata',[2,1,2],['t=0','t=1/2','t=1'],'rdic','CommutantDimensionProfile','C','Rational Pauli family; smooth frame does not make stabilizer rank constant'),
 coord('static-interface', [['5/8','-5/8'],['-5/8','5/8']],['left','right'],'circulation','AddressedSchurResponse','Q','Heights1/2,3/4; horizontal positions invisible'),
 coord('staircase-faces',[16,65,55,14,1],['0free','1free','2free','3free','4free'],'work2','FacePatternCensus','Z','151 distinct affine face patterns, not cell homology Betti numbers'),
 coord('heisenberg-chain',[1,3,3,1],['degree0','degree1','degree2','degree3'],'coherence','GradedDimension','R','Invariant exterior DGA on actual compact Heisenberg quotient'),
 coord('heisenberg-betti',[1,2,2,1],['degree0','degree1','degree2','degree3'],'coherence','BettiVector','R','DGA quasi-isomorphic to smooth forms, not source native H'),
 coord('heisenberg-massey',[2],['period on addressed xz-torus'],'coherence','HigherProductPeriod','R','Convention <a,b,a>=2[ac]; zero indeterminacy'),
 coord('literal-services',[131,137,54],['rules','interfaces','catalogue objects'],'native','OperationalCensus','Z','Supplied native services, not all-atlas composability')]

MAIN='''# Theory299 — main receiver-local adjudication

Freeze evidence, not ontology. automatic_promotions=0. This document is the
main integration boundary; subagent packets and search output were advisory.

## Decisions and dependencies

The new four-channel Hodge construction is admitted on the specified smooth
root cover using the inherited actual Theta correspondence and resolved
product map. Independent review reconstructs orthogonality, rank32, Galois
orbits, the index-four lattice upper bound, both gluing witnesses, and the
degree-one supplement to Pham periods. The new total10203 and residual4504
are projector ranks, not dimensions of rational Hodge classes. The glued
half-cosets are integral cohomology classes; native integral cycles for them
are not asserted. Absolute numerical graph columns remain unpaid, so this
does not manufacture a calibration from spanning alone.

The marked-ruler manuscript supplies a serious new metric receiver, not a
global theorem admitted by citation. Local elimination and inverse identities,
rank-loss equivalence and quintic lifts were reconstructed. The former
singular example a=0,b=-1 has two real lifts; it is a chart failure, not an
existence obstruction. The positive-radius a=6/25,b=-31/25 example is the
genuine no-real-lift control. Signed scaling and skipping unnecessary normal
form conversion repair two further gaps in naive use. Global quintic/sextic
field claims and AppendixC remain outside authority. The local packet's
deferred gluing and parameter-probe entries are now addressed by separate
transport and conditioning records; the immutable local receipt is preserved.

Metric constraints and native cell geometry now meet concretely: a marked
stop determines a unit-base triangle, its stated finite-element energy glues
on an actual shared interface, and Schur elimination retains an explicit
metric residual. Static response loses horizontal shape; addressed frequency
data recover it in this known one-apex model. This is not an identification
of constraint Hessian, cellular Hodge Laplacian and Ricci curvature. The
positive residual-energy Hessian has an infinitesimal zero mode at an isolated
stop, so the operator cannot certify a finite flex or convergence flow.

Full gauge IMAGE invariance is classified by scalar cross-products of the
isometry blocks. Original conjugation equivariance is strictly stronger.
Moving projection transport is exact; kernel acyclicity and transport of the
chain differential stay separate. The smooth Pauli example crosses gauge
strata. Neither a categorical Kahler conjecture nor arbitrary unitary quotient
equivalence follows from this classification.

The native product lane gains genuinely admissible moved graph products and
an exact obstruction to comparing them by a bare homotopy: their boundaries
differ. The full151-pattern test checks algebraic dimensions, not sampled real
points. The right-K conormal closure strictly enlarges the older localization;
the infinite second-layer family is native through the actual rho_lambda
receivers, not inferred from a finite model. The Heisenberg comparison is a
new continuous real receiver with genuine Massey class, not an illicit cast
to the old simplicial or native-H receivers. Its fixed-length tensor completion
does not authorize arbitrary infinite words or evaluation of formal h at1.

## Review, discovery and authority

See independent Hodge, operators, native and search reviews. The operator
review found a real-input guard gap in triangle(p,h); the implementation now
rejects non-real, non-finite and approximate Float parameters. Independent
tests import neither submitted Hodge arithmetic nor submitted operator code.
Four Lean kernels formalize local algebra only, not the analytic or geometric
arguments. Numerical conditioning is explicitly numerical, not exact proof.

Discovery originated in manual receiver attacks, the supplied metric source,
and read-only corpus mechanisms. Nine frozen search questions and54 addressed
contacts supplied historical interfaces/guards, not autonomous new theorems.
Three new services execute only literal checked inputs. Proof-shape charts
retain missing producers. No source record is silently bound to a port.

Four fresh blind benchmark sentinels preceded corpus exposure. Conditioned
advances leave all15 broad hard gates open. AC receives no-change: no native
move expansion was found. Grouped post-outcome trajectories are exported;
training remains off because holdouts and equal-checker gain are unavailable.
No replay was performed as a trust ritual. Necessary inherited mathematical
premises are named in proofs; no history or old evidence is rewritten.
'''

SEARCH='''# Theory299 — operational search and mathematical feedback

The frozen nine questions in theory299-search-questions.json were run against
Theory298 with metadata and reviewed-role arms, cap3 each:54 source occurrences.
The source-address triage in theory299-search-reviewed.json copies exact records
and checks hashes. Recovered contacts include the marked integral receiver,
non-Tate elliptic lane, native denominator and Schur-response interfaces.
Repeated-root Schubert hits illustrate lexical collision, not metric transport.
No newly instantiated source constructor or autonomous discovery is credited.

Main mathematical work installs three reviewed literal constructors:
marked-ruler-stop-exact, metric-triangle-gluing-exact, full-gauge-image-exact.
Each has an explicit coefficient/receiver contract, bounded rational parser,
exact local checker and no atlas mutation. The stop service intentionally
rejects q=0, including some geometrically valid stops; it reports chart bounds,
not nonexistence. The gauge service distinguishes image invariance from original
equivariance. The triangle service returns retained metric fibre data as well
as a Schur boundary response. Fourteen hostile inputs reject before promotion.

Question → plan → actual probe → feedback is frozen in native-probes. Multi-input
sketch charts express the new producer requirements and negative gates, with
no coefficient casting or full-gauge substitution. They are authored after
proofs, not independent blind discoveries. The current backend adds3 rules
and3 interfaces to reach131/137; catalogue54 unchanged. Current metadata,
grammar, coordinates and candidate mechanisms use the latest append-only data;
279845 historical source-role records do not imply all records are composable.

Reflective/abductive charts, metric/spectral observers and source retrieval are
complementary. We do not activate an untested spectral ranking default or claim
equal-budget learned improvement. Reopen with actual graph calibration,
native boundary correction, full conormal or geometric response producer.
'''

def build():
 install('theory299-publication-spec.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))
 install('theory299-main-integration.md',MAIN.encode())
 install('theory299-search.md',SEARCH.encode())
 install('theory299-conditioned-halo.md',('''# Theory299 conditioned benchmark halo

Fresh blind four-client packet was frozen before corpus exposure. Main integration
then advances the named smooth-octic non-Tate32 receiver and index4 integral gluing;
the conormal/Heisenberg analytical receivers; and gauge-image classification.
Discrete-Lie receives a compact nilmanifold geometric client and metric response
tools, but no new superrigidity/ambient group extension. These are scoped gains,
not discharge of the15 broad v31 hard obligations; their ASTs remain unchanged.
See main integration, source packets and independent reviews for authority.
''').encode())
 install('theory299-policy.md',('''# Theory299 trajectory-policy readiness

Retain four conceptual roles: Hodge (including integral gluing), marked-ruler/
metric transport (including conditioning), gauge/RDIC, and native algebra/
coherence. Export three conservative origin groups: Hodge, metric+gauge,
and native. Shared receipts, numbered works and alternate tests
are not independent training samples. Actions are curated after outcomes,
not represented as a historical execution log. Effective independent sample
size is unknown. Temporal and whole-lineage holdouts, learned hostile abstention
and equal-checker gains are unavailable; training/RL intentionally remain off.
Actual constructor and hostile events remain usable deterministic feedback.
No weights written. The learned layer has no proof or promotion authority.
''').encode())
 install('theory299-ac.md',('''# Theory299 AC disposition

No new ordinary Andrews-Curtis move constructor or within-fibre transport was
found. Metric/Hessian response, native chain gluing and admissible products
do not expand to permitted AC moves. No trust replay or benchmark panel run.
Reopen only with a native legal-move mechanism or predeclared exploration policy.
This bounded no-change does not assert any presentation is unreachable.
''').encode())
 print('PASS campaign specification',len(WORKS),'works',len(SCHEMAS),'schemas',len(COORDS),'coordinates')

if __name__=='__main__':build()

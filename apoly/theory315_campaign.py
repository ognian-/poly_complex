"""Main-owned publication specification. Work addresses are not theorem counts."""
from theory257_adjudication import install,json_data
from theory315_interfaces import SPECS

COMPONENTS=[
 ('Hodge','Supplied degree-three maps and mixed-degree non-Tate cycle transport','theory315-hodge.md','theory315-hodge-v2.json',['Hodge','poly','factorization','Work2','fold'],'Named special fibres and supplied actual maps only; uniform10635/4072 unchanged, no generic Hodge inversion or generator descent.'),
 ('Work2','Coherent integral relative face arithmetic on all native chains','theory315-geometry.md','theory315-geometry.json',['Work2','poly','object-per-dimension','higher-Chow'],'Two face coordinates; third-coordinate coherence not yet supplied; forward algebraic graph realization is not arbitrary PL-to-Chow return.'),
 ('rank','Varying unary Hom maps and complete lower-parameter obstruction analysis','theory315-hom.md','theory315-hom.json',['ETP','object-per-dimension','associahedron','fold'],'Complete recurrence through5 with all lower parameters; all-arity positive dilation family only; constructed analysis can contain an obstruction.'),
 ('transfer','Same-object filtered commutative path transfer and all-arity naturality','theory315-transfer.md','theory315-transfer.json',['categorical-Kahler','object-per-dimension','associahedron'],'Actual filtered truncated polynomial object; not an identified geometric DB or mixed-Hodge receiver, and not the noncommutative S,T model.'),
 ('metric','Saturated arbitrary primitive ports and periodic integral energy','theory315-metric.md','theory315-metric-v4.json',['metrics','factorization','fold','RDIC'],'Theorem all primitive ports on fixed positive lattice; executable finite bit/period/enumeration budget, not a general nonlinear integer optimizer.'),
 ('filtered','Actual Grushin Friedrichs spectral decomposition and norm-resolvent control','theory315-filtered.md','theory315-filtered.json',['circulation','spectral','RDIC','discrete-Lie'],'Zero mode continuous spectrum retained; only mean-zero heat finite; no Ricci convergence or Lie-rigidity theorem.'),
 ('finite','Multiplicity-complete projective census of the actual degree-three map system','theory315-finite.md','theory315-finite.json',['poly','factorization','tropical','Hodge'],'Degree4/3 system with12 total length,6 affine,6 at infinity; no unbounded isogeny/cycle completeness.'),
 ('rdic','Octonionic multiplication, real trace modules and exact law spectrum','theory315-rdic.md','theory315-rdic-v5.json',['RDIC','factorization','object-per-dimension','fold','spectral'],'Actual central finite von Neumann modules; no fractional basis, ordinary associativity, L2 product or nonlinear approximate-G2 theorem; noncentral corner is a correspondence.'),
 ('corpus','Read-only post-blind source mechanisms and corrected receiver transport','theory315-corpus.md','theory315-corpus.json',['literature','historical-reopening','search'],'Selected source hypotheses only; native proofs do not inherit source geometric conclusions automatically.'),
 ('search','Prospective two-stage constructors and literal analysis services','theory315-search.md','theory315-native-probes.json',['search','automata','meta-grammar'],'No new source-record bindings, autonomous discovery or measured ranking improvement; constructed analysis is not a successful comparison.'),
 ('halo','Fresh blind and conditioned four-client benchmark halo','theory315-conditioned-halo.md','theory315-conditioned-halo.json',['benchmarks','literature'],'All15 broad hard gates remain open; exact local Hodge and filtered prerequisites advance.'),
 ('policy','Origin-grouped verifier-constrained trajectory evaluation','theory315-policy.md','theory315-policy.json',['trajectory','search'],'All executions post-proof, two questions pre-proof; no independent learned holdout or training gain.')]
SCHEMAS=[(n,[i],o,s,['exact literal receiver or verified derived packet; no inferred atlas binding'])
 for (n,i,o,_),s in zip(SPECS,['Hodge','Work2','rank','transfer','metric','metric','rdic','rdic','filtered','finite'])]
SCHEMAS += [
 ('MixedDegreeCycleTransport',['ActualEllipticMaps','EiRootNormalizations','BothNativeChannels','Degree64PushPull'],'Gram4096dsdtCyclePair','Hodge',['supplied maps at the named special fibres; beta and channels retained']),
 ('TwoFaceCupOneRepair',['RelativeOrderedSimplicialCarrier','TerminalThomCocycles','CornerSupportedCapHomotopy'],'SquareZeroCoherentTotalization','Work2',['two coordinates only; ordinary chain boundary retained; all coefficient signs integral']),
 ('FullUnaryHomContinuation',['DegreeZeroChainMap','AllLowerThetaAndGauges','ActualSDR'],'HigherHomObstructionFamily','rank',['complete finite recurrence; sparse service caps distinct from full parameter theorem']),
 ('FilteredPathNaturality',['SameFilteredCommutativeObject','EndpointPolynomial','NormalizedContraction'],'AllArityNaturalTransfer','transfer',['rational integration; both filtrations, actual q_phi and inclusion retained']),
 ('PrimitivePortResidueMinima',['PositiveRationalLattice','PrimitiveIntegralCovector','SaturatedKernelBasis'],'ExactPeriodicIntegralEnergy','metric',['minimal period is denominator of normalized real minimizer; exact finite closest-lattice bound']),
 ('GrushinFourierReduction',['FriedrichsForm','CylinderMeasure','MeanZeroReducingProjection'],'DiscreteHermiteHeatTrace','filtered',['full zero mode is continuous; retain it for whole-operator norm-resolvent comparison']),
 ('OctonionicCentralModule',['PositiveFiniteCommutativeTraceAlgebra','ProjectionOfTraceT','SignedMultiplicationTensor'],'TraceRankEightTAlternativeModule','rdic',['commutative M=L-infinity([0,1],C) or explicitly central coefficients; a central projection alone is insufficient in noncommutative M','balanced tensor rank64t not64t²; bounded sections only; complexified algebra not division']),
 ('OctonionicLawProjection',['ActualOctonionicLawMatrix','HilbertSchmidtTrace'],'TraceRankFourteenTDerivationProjection','rdic',['exact spectrum0,8,20,24,36; linear derivation repair not nonlinear multiplicative stability']),
 ('MultiplicativeFoldResidual',['DeclaredMultiplication','LinearFold','FibreTransport'],'MultiplicationDefectTensor','rdic',['coisometry insufficient; retain cross-terms, unit and associator scaling']),
 ('ProjectiveMapBoundaryCensus',['ActualKernelPolynomialSystem','AffineLength','LocalInfinityLength'],'BoundedMultiplicityCompleteness','finite',['specific degree-three parameterization; doubled base label not nonreduced source point'])]
WORKS=[]
def works(path,*titles):WORKS.extend((t,path) for t in titles)
works('theory315-search.md','Frozen baseline and prospective typed questions','Frozen source search and manual contact adjudication')
works('theory315-hodge.md','Degree-three kernel quotient formula','Reduced six-branch parameter locus','Actual Ei normalizations and differential','Mixed-degree native cycle Gram','Channel-preserving literal map receiver')
works('theory315-finite.md','Projective Bezout boundary multiplicity','Independent affine and infinite branch reconstruction')
works('theory315-geometry.md','All-chain relative terminal support','Integral cup-one cap homotopy','Two-coordinate coherent total differential','Hostile simplex and genuine local Chow boundary')
works('theory315-hom.md','Full varying unary chain-map parameters','Complete higher Hom recurrence through five','All-arity dilation comparisons','Product obstruction and retained lower choices')
works('theory315-transfer.md','Same-object filtered path contraction','All-arity transferred operation and inclusion naturality','Nonzero filtered cubic operation')
works('theory315-metric.md','Unimodular primitive-port kernel construction','Exact nearest-lattice and minimal-period theorem','Complete2131-residue independent minimizer reconstruction')
works('theory315-filtered.md','Friedrichs Grushin realization and zero mode','Hermite heat spectrum and norm-resolvent regularization')
works('theory315-rdic.md','Signed octonionic multiplication and associator','Graded pentagon and non-associative guard','Actual central tracial-module realization','Fourteen-trace-rank derivation projector','Exact law spectrum and sharp linear repair','Coisometric fold defect and multiplicative gluing','Noncentral corner correspondence and alternativity separator')
works('theory315-corpus.md','Post-blind source mechanisms and receiver-local guards')
works('theory315-search.md','Ten supplied native primitives and two composed interfaces','Two prospective paths completed without question repair','Receiver hardening and obstruction-analysis authority')
works('theory315-conditioned-halo.md','Fresh four-client blind and conditioned halo')
works('theory315-policy.md','Origin-grouped trajectories and closed learning gate')
works('theory315-main-integration.md','Independent reviews and five selective Lean kernels','Append-only publication and strongest successor')
def coord(slug,values,labels,target,kind,coefficient,scope):
 return [slug,values,labels,target,kind,{'coefficient':coefficient,'scope':scope}]
COORDS=[
 coord('degree3-square-locus',[4096,9828141056,1830438125952,-9305755660768,14143609118401],['v4','v3','v2','v','constant'],'Hodge','AlgebraicParameterPolynomial','Q','quartic v=s² locus; additional labelled value196 retained separately'),
 coord('mixed-native-grams',[12288,24576,36864],['degrees1x3','degrees2x3','degrees3x3'],'Hodge','ScalarGramDiagonal','Q','each multiplies I2 in named rank8 N2222 on supplied map cover'),
 coord('degree3-census',[6,5,12,6],['labelled affine points','distinct square values','projective length','infinity length'],'finite','SchemeMultiplicityProfile','Q','actual reduced affine kernel locus and nonreduced infinity point'),
 coord('relative-coherence',[80644,20228,10116,30336],['cap/support checks','absolute square checks','relative square checks','subcomplex checks'],'Work2','FiniteVerificationCoverage','Z','counts are coverage, not independent theorems or topological invariants'),
 coord('unary-Hom-domains',[51,35,38],['raw degree0 coordinates','cohomology theta domain','redundant unary gauges'],'rank','ParameterDomainProfile','Q','before chain equations and gauge quotient, not chain-map or moduli-space dimension'),
 coord('filtered-cubic',['1/12',4,2],['coefficient of x²u','W level','F level'],'transfer','FilteredOperationCoordinate','Q','b3(xe0,xu,u), degree(x)=2 on Q[x]/x³'),
 coord('primitive-port-periods',[2131,474,5,2171,22],['(2,3,5)','(2,4,3)','(0,2,3)','(-2,3,5)','(0,0,-1)'],'metric','MinimalCorrectionPeriods','Z','one fixed positive integral lattice, distinct primitive ports'),
 coord('primitive-minimizer-ties',[2131,8,2],['complete residue states','tied residues','maximum minimizers'],'metric','ClosestLatticeProfile','Z','(2,3,5), independent full minimizer-set reconstruction'),
 coord('octonionic-tensor',[8,64,512,4096],['module generators','product entries','associator tests','pentagon tests'],'rdic','IncidenceTensorProfile','Z','ordinary finite indexing, not fractional cell dimensions'),
 coord('law-spectrum',[0,8,20,24,36],['lambda0','lambda1','lambda2','lambda3','lambda4'],'rdic','PositiveOperatorSpectrum','Q','unnormalized64-coordinate Hilbert-Schmidt law defect'),
 coord('law-multiplicities',[14,1,7,35,7],['lambda0','lambda8','lambda20','lambda24','lambda36'],'rdic','SpectralMultiplicity','Z','scalar kernel14; tracial fibre multiplies every multiplicity by t'),
 coord('trace-module-ranks',['8t','64t','56t','7t','505t','14t'],['E','balanced square','product kernel','associator image','associator kernel','derivations'],'rdic','TraceDimensionFormula','R','actual M=L∞[0,1], central projection trace t; formulas not bare real labels'),
 coord('fold-defect',['6/25','4/25','-12/25','91/125'],['first unit defect','second unit defect','cross defect','compressed product scale'],'rdic','MultiplicationResidual','Q','coisometry weights3/5,4/5; multiplication is not preserved'),
 coord('law-gap',[8,50,14],['smallest positive eigenvalue','law rank','derivation kernel'],'rdic','LinearRepairProfile','Q','sharp Frobenius repair bound 1/sqrt8; no nonlinear G2 stability'),
 coord('Grushin-levels',[2,2,4,2,4,4,4,2],['lambda1','lambda2','lambda3','lambda4','lambda5','lambda6','lambda7','lambda8'],'filtered','SpectralMultiplicity','Z','mean-zero cylinder only:2 times odd divisor count; zero mode retained outside')]

if __name__=='__main__':
 assert len(WORKS)==40,len(WORKS)
 install('theory315-publication-spec-v2.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))

"""Main-owned publication specification; work addresses are not theorem counts."""
from theory257_adjudication import install,json_data
from theory314_interfaces import SPECS

COMPONENTS=[
 ('Hodge','Actual degree-two isogeny enlargement of a non-Tate cycle receiver','theory314-hodge.md','theory314-hodge.json',['Hodge','poly','factorization','Work2','fold'],'Complete degree-two locus only; no generic all-isogeny or arbitrary Hodge-class producer; uniform10635/4072 unchanged.'),
 ('Work2','Non-product admissible PL ball and mixed integral cap boundary','theory314-geometry.md','theory314-geometry.json',['Work2','poly','object-per-dimension','higher-Chow'],'Actual named subdivided graph carrier; individual simplices remain inadmissible; no algebraic Chow return or arbitrary-chain strict interchange.'),
 ('rank','Full higher Hom moduli and logarithmic linearization through arity five','theory314-hom.md','theory314-hom.json',['object-per-dimension','ETP','associahedron','fold'],'Named strict source has log-linear moduli; transferred source obstructed at3; no universal infinite comparison or omitted lower coordinates.'),
 ('transfer','Independent path-cone transfer and corrected Bernoulli coefficients','theory314-transfer.md','theory314-transfer.json',['categorical-Kahler','associahedron','object-per-dimension','literature'],'Rational interval shadow with explicit signs; not a mixed-Hodge realization of the noncommutative native Hom client.'),
 ('metric','All-integer port energy with exact minimal-period corrections','theory314-metric.md','theory314-metric-v2.json',['metrics','RDIC','fold','factorization'],'Four actual ports on one integral pencil; no generic integer optimizer, CW realization or unchanged response function claim.'),
 ('filtered','Weighted bracket memory and singular homogeneous-space limits','theory314-filtered.md','theory314-filtered.json',['circulation','RDIC','discrete-Lie','object-per-dimension','fold'],'Finite Heisenberg/Grushin model only; singular stabilizers need not be ideals; no full analytic groupoid calculus or trace module.'),
 ('finite','Finite polynomial candidate completeness with escape multiplicities','theory314-finite.md','theory314-finite-v2.json',['poly','factorization','tropical','search'],'Independent finite-family census and S3 trace guard; changing Newton support prevents literal source lemma application; not all-cycle enumeration.'),
 ('quotient','Invariant versus Kahler forms and a positive closedness criterion','theory314-quotient.md','theory314-quotient-v2.json',['Work2','Hodge','differential','fold'],'Weight-two A2/mu2 fixture only; the cotorsion witness is not closed and not a Hodge class.'),
 ('corpus','Corrected wave40 mechanism intake and historical reopening','theory314-corpus.md','theory314-corpus.json',['literature','search','historical-reopening'],'Source-authorized hypotheses stay distinct from native pilots; no blanket Gabber no-go, fake first ingestion or untyped anchor kernel.'),
 ('search','Two-stage integral and three-stage geometric constructor paths','theory314-search.md','theory314-native-probes.json',['search','automata','meta-grammar'],'Manually supplied reviewed mechanisms; no autonomous theorem discovery or new atlas-record bindings; prospective label repair disclosed.'),
 ('halo','Fresh blind four-client halo and conditioned frontier','theory314-conditioned-halo.md','theory314-conditioned-halo.json',['benchmarks','literature'],'All15 broad gates remain open; only scoped Hodge receiver enlarges.'),
 ('policy','Origin-grouped verifier-constrained construction trajectories','theory314-policy.md','theory314-policy.json',['trajectory','search'],'No independent learned holdout or training gain; readiness remains closed.')]

SCHEMAS=[(name,[ins],out,slug,['literal exact receiver; no inferred record binding'])
 for (name,ins,out,_),slug in zip(SPECS,['Hodge','Work2','rank','metric','metric','filtered','finite','quotient'])]
SCHEMAS += [
 ('DegreeTwoNativeCycleTransfer',['NonzeroTwoTorsionQuotientMap','ExplicitEiIdentification','BothCurveChannels','NativeKProjector','Degree64PushPull'],'NewSpecialNonTateCyclePair','Hodge',['explicit root cover and exact maps; pairings prove independence only in named rank8 receiver']),
 ('NonproductThomTotalization',['OrientedDerivedStarBall','TransportedIntegralThomCocycles','AdmissibleFaceCaps'],'IntegralMixedBoundaryComplex','Work2',['ordinary boundary retained; wrong mixed sign fails; not all individual simplices']),
 ('HigherHomLogCoordinates',['NamedStrictSource','IdentityLinearBarComparison','ClosedDegreeZeroCoderivation'],'CompleteFiveJetComparison','rank',['characteristic zero, length filtration2..5, [B,Z]=0; all lower moduli and gauges retained']),
 ('PathConeBernoulliReconstruction',['RationalIntervalContraction','ExplicitShiftConvention'],'CorrectedFiniteTransferOperations','transfer',['independent recurrence; no printed B_(k+1) shortcut or automatic mixed-Hodge realization']),
 ('IntegralBoundaryQuasipolynomial',['PositiveRationalQuadraticForm','PrimitiveIntegralPort','ActualIntegerFibre'],'PeriodicExactBoundaryCorrection','metric',['minimal period denominator of normalized minimizer; finite residue minima require a proved bound']),
 ('FilteredKernelLimit',['FilteredVectorFields','WeightedAnchors','ApproachPath'],'HomogeneousSpaceLimit','filtered',['pointwise kernel and germ filtration differ; quotient group only for ideal stabilizer']),
 ('FiniteEscapeMultiplicityCensus',['ExplicitFinitePolynomialFamily','AllRootBranches','RescaledBoundaryMultiplicity'],'CompleteFiniteCandidateCensus','finite',['no extrapolation to arbitrary cycle parameterizations or changed-support source lemma']),
 ('FullSymmetricMonodromyTrace',['ConnectedFiniteCover','ActualFullSymmetricMonodromy','DegreePreservingTraceCondition'],'FiniteComponentTraceTest','finite',['proper trace failure proved for named cubic; cyclic quartic gives hostile cancellation'])]
SCHEMAS.append(('BoundedModularMapCertification',['MonicRationalGroebnerBasis','ClearedDenominators','ProvedNormalFormHeightBound','AdmissibleDistinctPrimeReductions'],'ExactCoordinateIdentity','corpus',['prime product exceeds numerator bound; identity alone does not establish degree, global extension or cycle realization']))

WORKS=[]
def works(path,*titles): WORKS.extend((t,path) for t in titles)
works('theory314-search.md','Frozen successor baseline and source questions','Prospective constructor deficit with disclosed schema repair')
works('theory314-hodge.md','Nonzero two-torsion quotient maps','Complete degree-two CM locus','Both-channel pullback and native K transfer','New rational non-Tate two-cycle basis')
works('theory314-geometry.md','Non-product derived-star chain','Transported Thom cocycles and literal support','Nonzero boundary and mixed totalization','Admissibility obstruction on a single simplex')
works('theory314-hom.md','Full nonlinear arity-four Hom family','Arity-five moduli with all lower choices','Bar logarithm and linear centralizer','False obstructions from frozen lower components')
works('theory314-transfer.md','Independent interval path-cone contraction','Corrected Bernoulli indexing and shuffle operations')
works('theory314-metric.md','All-boundary integral energy theorem','Complete residue minimizers and port periods')
works('theory314-filtered.md','Heisenberg bracket-preserving deformation','Grushin germ rank and nonnormal kernel limits')
works('theory314-finite.md','Escaping roots and multiplicity-complete census','Full symmetric trace control and cyclic hostile')
works('theory314-quotient.md','Invariant form cotorsion and closedness repair')
works('theory314-corpus.md','Corrected wave40 source and historical ingestion')
works('theory314-search.md','Two-stage exact boundary construction','Three-stage graph-to-nonproduct construction','Frozen source-contact adjudication')
works('theory314-conditioned-halo.md','Fresh blind and conditioned four-client halo')
works('theory314-policy.md','Origin-grouped execution and hostile feedback')
works('theory314-main-integration.md','Independent mathematical review','Selective formal kernels and honest authority','Integrated publication and successor frontier')

def coord(slug,values,labels,target,kind,coefficient,scope):
 return [slug,values,labels,target,kind,{'coefficient':coefficient,'scope':scope}]
COORDS=[
 coord('degree2-locus',[512,2287232,-24910081],['v^2','v','constant'],'Hodge','AlgebraicParameterPolynomial','Q','v=s^2 on new exact degree-two isogeny locus; not a universal Hodge locus'),
 coord('degree2-native-gram',[[16384,0],[0,16384]],['C','g*C'],'Hodge','RationalCycleCupPairing','Q','native rank8 N2222 on labelled isogeny root cover'),
 coord('nonTate-Hodge',[1,2,2,2,1],['h40','h31','h22','h13','h04'],'Hodge','HodgeVector','Q','two rational middle classes spanned on named new special locus'),
 coord('nonproduct-fvector',[433,3168,7344,6912,2304],['vertices','edges','triangles','tetrahedra','four-simplices'],'Work2','FaceVector','Z','closed derived-star PL4-ball, not full ambient triangulation'),
 coord('nonproduct-boundary',[2304,8,8,1],['boundary tetrahedra','first cap boundary edges','second cap boundary edges','corner multiplicity'],'Work2','IncidenceProfile','Z','literal oriented named non-product chain'),
 coord('higher-Hom-arity',[3,4,5],['nonformal first obstruction','quadratic lower-choice defect','cubic lower-choice defect'],'rank','ObstructionArities','Q','named fixed-identity comparison, not absolute geometric dimension'),
 coord('higher-Hom-parameter-domains',[[449,255,538],[3321,1495,5232],[22064,7707,42417],[136096,36459,306900]],{'rows':['arity2','arity3','arity4','arity5'],'columns':['raw degree0 maps','theta coordinates','redundant lambda coordinates']},'rank','GradedHomParameterCounts','Q','full parameter domains BEFORE polynomial equations; not solution dimensions or independent gauge ranks'),
 coord('interval-operations',['1/12','0','-1/720'],['b3(e0,u,u)','b4(e0,u,u,u)','b5(e0,u,u,u,u)'],'transfer','ShiftedTransferCoefficients','Q','independent shifted rational interval convention'),
 coord('boundary-periods',[76,5,59,22],['coupled','e1','e2','e3'],'metric','MinimalCorrectionPeriods','Z','same physical lattice/pencil with four different actual covectors'),
 coord('boundary-energy',['25','50/19','425/19'],['integer E(1)','continuous E(1)','correction'],'metric','ExactBoundaryMinimum','Q','b=(4,-2,1) on physical Z3'),
 coord('Grushin-pointwise-growth',[1,2],['F1 evaluated at0','F2 evaluated at0'],'filtered','PointwiseGrowthVector','Z','cumulative evaluation dimensions; not germ graded ranks'),
 coord('Grushin-graded-ranks',[[2,1],[2,0]],{'rows':['singular germ','regular germ'],'columns':['degree1','degree2']},'filtered','GradedDimension','Z','graded germ-module ranks; not pointwise cumulative growth'),
 coord('finite-census',[3,1,2],['generic count','finite limit','escaping multiplicity'],'finite','RootMultiplicityCensus','Q','explicit factored family; boundary multiplicity must survive fold'),
 coord('quotient-forms',[4,3,1],['invariant weight2 dimension','Kahler image rank','cotorsion dimension'],'quotient','DifferentialImageProfile','Q','A2/mu2; closed subspace equals image only in specified weight')]

if __name__=='__main__':
 assert len(WORKS)==32
 install('theory314-publication-spec.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))

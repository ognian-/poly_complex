"""Main-owned publication specification; forty addresses are not forty theorems."""
from theory257_adjudication import install,json_data

COMPONENTS=[
 ('Hodge','Actual product-root cycle-class descent and minimal fields','theory316-hodge.md','theory316-hodge.json',['Hodge','poly','factorization','fold','Work2'],'Named normalized product fourfold over supplied number fields; not descent of the native quotient channels, arbitrary classes or Chow generators.'),
 ('Work2','Constructive three-face relative totalization and graph-product comparison','theory316-geometry.md','theory316-geometry.json',['Work2','poly','object-per-dimension','associahedron'],'New nested terminal simplex6 chart, not transverse Thom geometry; graph-product chain map separate from simplex receiver; no arbitrary PL-to-Chow return.'),
 ('rank','Actual relative higher Hom comparisons with invertible unary part','theory316-hom.md','theory316-hom.json',['ETP','object-per-dimension','associahedron','fold'],'Conilpotent finite-arity inverse; quasi-isomorphism alone does not give strict inverse; noncommutative S,T distinct from filtered CDGA.'),
 ('transfer','Differential endpoint transfer, filtered formality and geometric companion','theory316-transfer.md','theory316-transfer.json',['categorical-Kahler','object-per-dimension','associahedron'],'Native filtered rational zigzag and separate real unfiltered projective-bundle comparison; not geometric filtered DB or rational de Rham identification.'),
 ('metric','Unimodular port transport and congruence-resolved Schur elimination','theory316-metric.md','theory316-metric.json',['metrics','poly','factorization','fold','RDIC'],'Fixed positive three-state lattice; exact integral correction survives elimination, not generic nonlinear integer optimization.'),
 ('rdic','Multiplicative octonionic folds and guarded nonlinear real repair','theory316-rdic.md','theory316-rdic-v2.json',['RDIC','factorization','fold','object-per-dimension'],'Real octonion fibres and compact G2 neighborhood; central complex modules retain real form; not arbitrary complex or noncentral multiplicative repair.'),
 ('spectral','Diffuse trace law spectrum and guarded Mellin determinant','theory316-rdic.md','theory316-rdic-v2.json',['spectral','RDIC','Fox-H','L2-invariants'],'Weighted law observer, not unbounded rescaled unital product; reduced determinant of Q, full determinant zero; no uniform repair without positive weight lower bound.'),
 ('quotient','Closed invariant polynomial one-forms admit invariant Euler primitives','theory316-quotient.md','theory316-quotient-v2.json',['poly','factorization','Work2','Hodge','historical-reopening'],'Characteristic zero polynomial linear finite-group action; executable diagonal mu_m over Q. Nonclosed does not mean non-descending; no global Hodge inverse.'),
 ('corpus','Selected remaining wave40 mechanisms and post-blind geometric comparison','theory316-corpus.md','theory316-corpus.json',['literature','historical-reopening','search'],'Selected pinned source passages; remaining DB and quotient-module generality explicit, not total ingestion of every source consequence.'),
 ('search','Fixed-budget source review and guarded construction feedback','theory316-search.md','theory316-native-probes.json',['search','automata','meta-grammar','multiscale'],'No new atlas-record-to-port bindings or demonstrated ranking gain. Post-proof sketches separate from pre-frozen questions and mathematical first origin.'),
 ('halo','Fresh blind and conditioned four-client sentinel','theory316-conditioned-halo.md','theory316-conditioned-halo.json',['benchmarks'],'All15 broad obligations open; local descent and filtered prerequisites advance without generic discharge.'),
 ('policy','Origin-grouped deterministic trajectory evaluation','theory316-policy.md','theory316-policy.json',['trajectory','search'],'No independent learned holdouts or training gain; deterministic typed feedback retained without counting receipts as samples.')]

def schemas():
 from theory316_interfaces import SPECS
 groups=['Hodge','Work2','transfer','rank','metric','metric','rdic','rdic','spectral','spectral','quotient']
 # Associate by declared service function, rather than depending on ordering.
 mapping={'hodge':'Hodge','geometry':'Work2','transfer':'transfer','hom':'rank',
  'metric_transport':'metric','metric_schur':'metric','rdic_fold':'rdic','rdic_repair':'rdic',
  'rdic_spectrum':'spectral','rdic_mellin':'spectral','quotient':'quotient'}
 out=[]
 for name,i,o,fn in SPECS:
  group=mapping.get(fn.__name__ if callable(fn) else fn)
  if group is None:raise ValueError(('unmapped service',name,fn))
  out.append((name,[i],o,group,['exact literal receiver or verified derived packet; no inferred atlas binding']))
 out += [
 ('ProductRootClassDescent',['ActualEllipticMaps','FixedCorrespondenceOverK','FiniteGaloisNormalizationCover'],'MinimalClassFieldKProductRoots','Hodge',['cycles on normalized product fourfold; conjugate-class equation and nondegenerate algebraic intersections; rational trace cycle not generator descent']),
 ('SupportedThreeFaceCoherence',['ClosedTerminalCochains','PairCapHomotopies','SupportedTriplePrimitive'],'SquareZeroThreeFaceTotalization','Work2',['cochain-cap class of repairs; preserve actual support, signs and relative chains']),
 ('RelativeCoalgebraComparison',['ActualSTComparisons','InvertibleFirstUnaryPart'],'NativeTargetHigherEndomorphism','rank',['G composed with inverse F; target actual bar differential; finite arity or compatible conilpotent family']),
 ('DifferentialEndpointFormality',['SameFilteredCDGA','EndpointSubalgebra','SignedPolynomialContraction'],'FilteredFormalZigzag','transfer',['specific nonzero-differential A,B; rational integration; geometric real companion not filtered DB']),
 ('IntegralSchurResidual',['PositiveLattice','EliminatedCoordinate','RetainedCongruence'],'CongruenceCorrectedMinimum','metric',['integer nearest point residual; fixed A, no loss of saturation or minimizer branches']),
 ('RealMultiplicativeFoldClassification',['RealOctonionBlocks','LinearUnitalMultiplicativeMap'],'SingleBlockG2Fold','rdic',['finite product of real division algebras; central measurable real-form-preserving analogue only']),
 ('NonlinearG2LocalRepair',['RealOctonionLawDefect','SuppliedNearbyAutomorphism'],'DistanceBoundToG2','rdic',['Frobenius radius at most1/2; compact nearest point and real norm identity; bound not constructed closest automorphism']),
 ('DiffuseLawMellin',['CentralWeightedLawSpectrum','ReducedHeatTrace','ConvergenceStrip'],'GuardedReducedMellinAndDeterminant','spectral',['weight u in(0,t); 0<Re(z)<1/2; determinant of Q reduced off kernel; no generic FoxH packet']),
 ('ClosedInvariantEulerPrimitive',['InvariantPolynomialOneForm','PositiveEulerGrading','Closedness'],'InvariantPolynomialPrimitive','quotient',['characteristic zero and linear action; closed forms subset of Kahler image, not equality']),
 ('UniformWeightedRepairSeparator',['FibrewiseLocalRepair','DegeneratingWeight'],'MissingUniformLowerBound','spectral',['localized scalar perturbations obstruct uniform integrated repair even inside a fixed pointwise neighborhood'])]
 return out

WORKS=[]
def works(path,*titles):WORKS.extend((t,path) for t in titles)
works('theory316-search.md','Frozen frontier, questions and review budgets','Full-current-source equal-budget manual adjudication')
works('theory316-hodge.md','Literal quartic normalization covariance','Fixed correspondence field and product-root character','Minimal field for every nonzero cycle-class combination','Actual trace cycles and independent arithmetic pilots','Positive rebasing and native-channel descent residual')
works('theory316-geometry.md','Three terminal cochains with shared relative support','Pairwise cap homotopies and triple obstruction','Supported primitive and coherent total differential','Hostile pair-only and wrong-sign relative witnesses','Actual three-graph product comparison without carrier conflation')
works('theory316-hom.md','Invertible unary normalization and coalgebra inverse','Relative target comparison retaining lower choices','Singular quasi-isomorphism versus strict inverse')
works('theory316-transfer.md','Active coefficient differential and endpoint subalgebras','Signed filtered contraction and all-arity reparametrization','Nonzero cubic operation with unary cancellation','Endpoint cohomology and explicit filtered formality','Real projective-bundle de Rham companion and remaining DB debt')
works('theory316-metric.md','Unimodular basis covariance of integral minima','Congruence-resolved Schur complement','Index-three zero-correction lattice and minimizer reconstruction')
works('theory316-rdic.md','Complete real multiplicative fold classification','Measurable central real-form-preserving fold','Nonlinear local G2 defect repair','Diffuse weighted law spectral distribution','Reduced heat Mellin strip and determinant','Vanishing-weight obstruction to uniform repair')
works('theory316-quotient.md','All-weight invariant Euler primitive','Polynomial, characteristic and logarithmic hostile separators','Exact mu_m receiver and rational coefficient guard')
works('theory316-corpus.md','Post-blind remaining wave40 mechanisms and orthogonal reopening')
works('theory316-search.md','Four bounded sketch investigations and one separator','Source-selected multiscale neighborhoods without invented adapters','Eleven native receivers and composed spectral Mellin','Maintained current manual and resource-aware operational recipes')
works('theory316-conditioned-halo.md','Four-client blind and conditioned benchmark halo')
works('theory316-policy.md','Origin-grouped trajectory feedback and closed learning gate')
works('theory316-main-integration.md','Independent review, selective Lean and append-only synthesis')

def coord(slug,values,labels,target,kind,coefficient,scope):
 return [slug,values,labels,target,kind,{'coefficient':coefficient,'scope':scope}]
COORDS=[
 coord('minimal-cycle-fields',[1,2,4],['degree1x1','degree1x2','degree3x1'],'Hodge','RelativeFieldDegree','Z','three named supplied Galois packets; minimal field for any nonzero rational class in marked span'),
 coord('normalized-cycle-grams',[4096,8192,12288],['degree1x1','degree1x2','degree3x1'],'Hodge','ScalarGramDiagonal','Q','each times I2 on normalized product receiver; no field or carrier identification from values'),
 coord('three-face-coverage',[127,168,88],['simplices','absolute basis','relative basis'],'Work2','FiniteVerificationCoverage','Z','simplex6 terminal-cochain chart; counts not independent theorems'),
 coord('pair-triple-defects',[-1,0,-2],['pair-only','corrected','wrong-sign'],'Work2','AddressedBoundaryCoefficient','Z','coefficient at vertex6 for hostile simplex[0,1,3,4,5,6]'),
 coord('graph-product',[27,512],['cubical chain generators','top product cells'],'Work2','FiniteChainModelProfile','Z','three actual Mobius graph factors, separate geometric receiver; no product simplicial triangulation asserted'),
 coord('endpoint-Betti',[1,0,2,0,2,0,1],list(range(7)),'transfer','GradedDimension','Q','actual endpoint-constrained P, equivalent cone C; not unrestricted A interval'),
 coord('differential-cubic',['1/6','-1/6','1/6'],['yu coefficient','outer unary xu','input unary xu'],'transfer','HigherOperationCoordinate','Q','b3(yu,e0,u); presentation-dependent, not intrinsic nonformality'),
 coord('Schur-matrix',[['44/3','-14/3'],['-14/3','59/3']],['y0','y1'],'metric','PositiveRationalForm','Q','real Schur part on fixed retained lattice; integral correction separately stored'),
 coord('Schur-residues',['0','16/3','16/3'],['difference mod3=0','difference mod3=1','difference mod3=2'],'metric','IntegralCorrectionProfile','Q','zero-correction sublattice index3, integer eliminated coordinate'),
 coord('local-real-repair',['1/2','1/2'],['neighborhood radius','defect-to-distance bound'],'rdic','GuardedStabilityConstants','R','real Frobenius norm, supplied G2 anchor; distance bound not selected automorphism'),
 coord('diffuse-law-ranks',['64t','14t','50t','0'],['total trace','kernel','support','positive gap'],'spectral','TraceSpectralProfile','R','Q(u)=u²Q on(0,t), Lebesgue trace,0<t<=1'),
 coord('diffuse-near-zero',['1/2','0','1/2'],['density exponent','Mellin strip lower','Mellin strip upper'],'spectral','GuardedSpectralAsymptotic','R','Mellin strip open; kernel removed, bounded weighted law observer'),
 coord('weighted-repair-ratio',['3/(8*(1+a)^2*epsilon^2)'],['distance_squared/weighted_defect_squared'],'spectral','StabilityObstructionFormula','R','0<a<=1/(2sqrt8), perturbation supported(0,epsilon); no uniform integrated bound'),
 coord('invariant-primitive-degree',[1,16,10],['minimum positive Euler weight','executable group order cap','per-variable exponent cap'],'quotient','OperationalReceiverBounds','Z','mathematical Euler theorem all positive weights and finite linear groups over characteristic zero; caps executable only')]

if __name__=='__main__':
 assert len(WORKS)==40,len(WORKS)
 install('theory316-publication-spec-v2.json',json_data({'components':COMPONENTS,'schemas':schemas(),'works':WORKS,'coordinates':COORDS}))

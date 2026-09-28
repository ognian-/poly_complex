"""Main-adjudicated fourth campaign specification; addresses are not theorem counts."""
from theory257_adjudication import install,json_data

COMPONENTS=[
 ('geometry','Factored rational Chow projectors and explicit Gram coordinates','theory303-hodge.md','theory303-hodge.json',['poly','factorization','classical-Hodge'],'Fixed Fermat8; exact pairings required; no arbitrary periods or integral saturation'),
 ('moduli','Orthogonal compact Hilbert components and integral Chow relation','theory303-geometry.md','theory303-geometry.json',['poly','object-per-dimension','classical-Hodge'],'Hilbert components smooth, not all represented cycles; not all Hilbert components classified'),
 ('metric','Optimal separated-pole probe for equal stiffness','theory303-metric.md','theory303-metric.json',['metric','spectral','RDIC'],'Equal stiffness and consecutive codes; not general noise-optimal experimental design'),
 ('circulation','Full negative-axis weak-response conditioning separator','theory303-metric.md','theory303-metric.json',['spectral','fold','poly'],'Not the complete pole-residue or near-positive-pole topology'),
 ('work2','Forbidden denominator distinguishes formal and native correction','theory303-native.md','theory303-native.json',['Work2','factorization'],'Restricted prefix-localized degree-two module, not arbitrary native sections'),
 ('solid','Native coefficient curvature beyond the completed free-word algebra','theory303-native.md','theory303-native.json',['FilteredSPC','condensed-perfectoid','factorization'],'No full-I spanning, right-H closure or solid comparison'),
 ('native','Three exact cycle, projective-family and curvature services','theory303-search.md','theory303-native-probes.json',['search','classical-Hodge','Work2'],'Explicit supplied inputs only; no historical record-to-port binding'),
 ('search','Scoped projectors, compactification and obstruction mechanism charts','theory303-search.md','theory303-search-reviewed.json',['reflective','multiscale','grammar'],'Post-proof charts and source contacts, not automatic discovery or learned gain'),
 ('halo','Fresh blind four-client sentinel and conditioned scope','theory303-conditioned-halo.md','theory303-conditioned-halo.json',['benchmark-halo'],'All15 broad obligations remain open'),
 ('AC','No new permitted AC move expansion','theory303-ac.md','theory303-ac.json',['AC','Work2'],'No replay or connectivity inference')]
SCHEMAS=[
 ('FactoredOcticCoordinates',['FactoredOcticCoordinateInput'],'FactoredOcticCoordinateCertificate','native',['supplied exact rational intrinsic pairings; orbit projection, not arbitrary period conversion']),
 ('NativeProjectiveJoin',['OcticProjectiveFamilyInput'],'NativeOcticProjectiveFamily','native',['two quartic block pairs, chosen field embedding, actual chart equations']),
 ('NativeCoefficientCurvature',['NativeCoefficientCurvatureInput'],'NativeCoefficientCurvatureCertificate','native',['literal permitted prefix denominators only; restricted obstruction']),
 ('FactoredChowProjector',['OcticMiddleUnitOrbit','ActualDiagonalGraphs'],'NativeRationalChowProjector','geometry',['rational coefficients and pullback variance; compact circuit not small expanded cycle']),
 ('BlockGram',['ActualOcticBlockCI','NormalizedJacobianIntersection'],'NondegenerateOrbitGram','geometry',['primitive normalization, all unit conjugates middle']),
 ('ChowRankOne',['NondegenerateOrbitGram','ActualCycleCorrespondences'],'NativeRankOneChowProjector','geometry',['rational dual cycles and exact intersection pairing']),
 ('ResidualNilpotence',['NativeRationalChowProjector','NativeRankOneChowProjector','NativeTwoSidedAbsorption','MatchingBettiSummand','FiniteDimensionalChowMotive'],'EqualChowProjectors','geometry',['e*q=q*e=q in actual Chow; same Betti alone insufficient; specific Fermat motive premise source-authorized']),
 ('OrthogonalCompactification',['NativeQuarticSkewChart','FullFactorCofactorRegularSequence','SaturatedIdealRecovery'],'CompactHilbertComponents','moduli',['properness, tangent calculation and geometric injectivity checked']),
 ('OppositeChowComponents',['CompactHilbertComponents','ActualFactorCofactorSwap'],'IntegralAmbientChowSum','moduli',['Cartier divisor product with multiplicities; no integral Hodge surjectivity']),
 ('OptimalEqualStiffnessProbe',['EqualPositiveStiffness','ConsecutiveMassCodes'],'OptimalMinimumPoleGap','metric',['at least two apices; this objective only']),
 ('WeakAxisSeparator',['PassiveIsoresponsePair','SmallAddressedMassProbe'],'NonuniformNegativeAxisInverse','circulation',['whole negative real frequency axis, not full meromorphic data']),
 ('CoefficientCurvature',['ActualCentralizerAverage','NativeDegreeTwoDetector'],'NonzeroCoefficientCurvature','solid',['linear projection is not algebra homomorphism']),
 ('NativeDiagonalObstruction',['PrefixLocalizedDegreeTwoModule','PermittedDenominatorDiagonal'],'NoRestrictedSecondOrderRepair','work2',['fixed E and specified correction layers; larger native directions undecided']),
 ('SourceScopedTateSplit',['EqualChowProjectors','ActualDualOrbitCycles'],'OrbitTateMotive','geometry',['selected rational middle Hodge orbit only; not whole motive Tate'])]
WORKS=[]
def works(p,*t):WORKS.extend((x,p) for x in t)
works('theory303-hodge.md','Factored actual diagonal Chow projector','Source-normalized CI intersection','Complementary block coefficients and diagonal Gram','Rational orbit cycle coordinates','Actual rank-one Chow correspondence','Source-authorized nilpotence closes the residual','Selected orbit Tate summand and limits')
works('theory303-geometry.md','Maximal-isotropic compactification','All-boundary saturated flat cycle family','Whole open-and-closed Hilbert components','Literal two-chart projective constructor','Rational equivalence inside components','Integral opposite-component Chow sum')
works('theory303-metric.md','Uniform negative-frequency inverse obstruction','Optimal equal-stiffness probe gap','Noise and unequal-stiffness scope boundaries')
works('theory303-native.md','Actual centralizer averaging and curvature','Native prefix diagonal quotient','Uniform restricted second-order obstruction','Fixed-E first-order uniqueness','Averaging multiplicativity defect','Forbidden denominator native-filler separator')
works('theory303-search.md','Three guarded literal services','Multi-input projector and obstruction charts','Receiver-local predecessor source adjudication')
works('theory303-corpus.md','Intersection and finite-dimensional motive source audit')
works('theory303-conditioned-halo.md','Fresh blind and conditioned benchmark halo')
works('theory303-policy.md','Grouped trajectory readiness and no-training boundary')
works('theory303-main-integration.md','Independent review and selective formal kernels')
def coord(slug,v,l,target,kind,field,guard):return [slug,v,l,target,kind,{'coefficient':field,'scope':guard}]
COORDS=[
 coord('seed-complements',[-64,131072,-16777216],['point2','surface4','six6'],'geometry','ComplementaryJacobianProduct','Q','actual unscaled Jacobian determinant coefficients'),
 coord('primitive-Gram',['1/8','1/4','1/2','-16','32'],['point d2','point d4','point d8','surface exceptional','six exceptional'],'geometry','OrbitGramDiagonal','Q','named native block characters; rational translates'),
 coord('small-OG',[1,2,2,2],['k0','k1','k2','k3'],'moduli','HilbertComponentCount','Z','entire native CI locus, not entire Hilbert scheme'),
 coord('OG-dimensions',[0,0,1,3,6],['k0','k1','k2','k3','k4'],'moduli','HilbertComponentDimension','Z','smooth fixed octic and actual full factor/cofactor regular sequence'),
 coord('negative-axis-bound',['199/196','3/7'],['uniform response coefficient','fixed geometry gap'],'circulation','UniformWeakConditioningSeparator','Q','all z=-t with t>=0; finite addressed pair'),
 coord('optimal-gap-m2',['1/sqrt(2)','1/(3+2*sqrt(2))'],['optimal epsilon','gap at stiffness1'],'metric','ExactAlgebraicProbeDesign','Q(sqrt(2))','equal stiffness and codes1,2; not noisy extraction'),
 coord('curvature-residual',['-1/u','-1/u^2'],['commutator quotient','multiplicativity defect coefficient'],'solid','NativeCoefficientObstruction','K','u actual unit; specified degree-two native module'),
 coord('literal-services',[143,149,54],['rules','interfaces','catalogue'],'native','OperationalCensus','Z','supplied instances only')]

MAIN='''# Theory303 — main receiver-local integration

Fourth of four authorized campaigns. Freeze evidence, not ontology;
automatic_promotions=0. Independent reviews check the arguments and sources;
the main agent integrates the results rather than treating agreement as proof.

The actual diagonal automorphism correspondences admit a factored rational
orbit projector. Source-normalized complete-intersection Jacobian products
give an explicit nondegenerate diagonal Gram matrix on rational translates of
the native block cycle. Supplied exact intrinsic pairings therefore produce an
actual rational cycle for the orbit projection of a class. They do not convert
uncalibrated numerical periods or prove integral saturation. A rank-one Chow
projector has the same Betti realization. Their difference is an actual
homologically trivial idempotent. The precise finite-dimensional-motive and
nilpotence theorems in the read primary Guletskii–Pedrini source apply to these
Fermat hypersurfaces and kill that residual. The selected orbit is thus a Tate
summand in rational Chow motives. This is a source-authorized corollary, not a
new general nilpotence theorem or a claim that all Fermat cohomology is Tate.

The quartic skew Hilbert chart compactifies into OG(k,2k). Full parameter
regularity, saturated ideal recovery, tangent dimension and properness show
these are entire open-and-closed Hilbert components. Their points represent
actual flat CI cycles, not necessarily smooth or integral subvarieties.
Actual rational curves prove equality in Chow inside each component. A single
factor/cofactor swap connects the two component classes by the integral
identity [Z+]+[Z-]=(deg Z/4)h^m, with Cartier multiplicities retained.

The metric separator now controls the entire negative frequency axis: response
distance is at most199 epsilon/196 while geometry remains3/7 apart. Hence
exact identifiability does not give a uniform inverse Lipschitz constant in
that norm. For equal stiffness and consecutive mass codes, the minimum pole
gap has a unique exact maximizer epsilon=1/sqrt(m(m-1)). Neither result is a
general noisy-pole extraction theorem or an arbitrary design optimum.

In the actual native algebra, centralizer averaging C=B+u^-1 e yields
[theta,C]=0 but [s,C]=-u^-1 e². Every permitted prefix denominator survives
the diagonal Y1=Y2=b. The resulting quotient K detects a nonzero residual for
every restricted second-order correction, including compatible formal ones.
An apparent rational repair requires inverting Y1-b, which is not a unit in
the native module. This is a positive Work2 separator, not an impossibility
theorem for every coefficient section, changed E lift or full-I correction.

Three literal services, ten multihop charts and six predecessor-data source
questions retain these mechanisms and their precise missing-input boundaries.
Four selected Lean kernels formalize algebraic identities only. The four
standing clients retain all15 broad gates. No AC native move trigger, so no
panel replay. Three conservative post-outcome origin groups do not establish
training readiness, independent holdouts or learned search improvement.
'''
SEARCH='''# Theory303 search — actual projectors, compactification and curvature

Three literal constructors: factored-octic-cycle-coordinates,
native-octic-projective-family, native-coefficient-curvature. They construct
an orbit-cycle recipe from exact pairings, actual projective chart equations,
and a scoped native correction obstruction. Counts143/149/54 describe supplied
rules/interfaces/catalogue, not historical source-record bindings.

Six frozen questions query predecessor302 data at cap3 per arm. Main-reviewed
source contacts are provenance and guarded questions, not executable maps.
Ten authored post-proof mechanism charts preserve actual nilpotence premises,
intrinsic pairings, native chart data and correction-module guards. No
autonomous theorem discovery, ranking gain or model training is claimed.
'''
def build():
 install('theory303-publication-spec.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))
 for p,t in {'theory303-main-integration.md':MAIN,'theory303-search.md':SEARCH,
  'theory303-conditioned-halo.md':'# Theory303 conditioned halo\n\nAll15 general gates remain open. Fixed-Fermat rational Chow orbit projectors and compact native CI families advance the scoped Hodge receiver. They do not settle arbitrary Hodge classes or integral halves. Native coefficient curvature diagnoses a restricted obstruction, not a solid comparison. Metric probe design does not supply Lie ambient extensions or Kahler moment maps. Fresh blind and source packets remain distinct.\n',
  'theory303-policy.md':'# Theory303 trajectory readiness\n\nThree post-outcome origin groups: Hodge (projectors and moduli), metric, native coefficients. Companion data and source consequences are not independent training examples. Effective independent sample size, temporal and whole-lineage holdouts, learned hostile abstention and equal-checker learned benefit are not established. Training/RL remain disabled. Exact supplied services and guarded charts contribute typed feedback.\n',
  'theory303-ac.md':'# Theory303 AC no-change\n\nNo permitted move expansion or native presentation transformation triggered. No replay and no connectivity or nonreachability inference. Reopen on an actual checked legal-move mechanism.\n'}.items():install(p,t.encode())
 print('PASS specification',len(WORKS),'works')
if __name__=='__main__':build()

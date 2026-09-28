"""Main-owned publication specification: records are not theorem counts."""
from theory257_adjudication import install,json_data

COMPONENTS=[
 ('geometry','Primitive octic divisor and relative projected CI cycles','theory304-hodge.md','theory304-source-receivers.json',['poly','classical-Hodge','factorization'],'No full integral saturation, numerical-period conversion or general Hodge theorem'),
 ('lattice','Actual all-line plus complete-intersection integral octic lattice','theory304-integral-lattice.md','theory304-integral-lattice.json',['classical-Hodge','poly','coordinates'],'Order-two discriminant isotropics and short-vector saturation remain open'),
 ('quotient','Residual-supported rational homology refinement','theory304-quotient.md','theory304-quotient.json',['fold','Work2','object-per-dimension'],'Named rational homology degree only; no metric or torsion preservation'),
 ('metric','Exact sample-to-response-to-geometry reconstruction','theory304-metric.md','theory304-metric.json',['metric','spectral','RDIC'],'Known addressed rational model; noisy extraction remains open'),
 ('circulation','Unequal-stiffness compact probe design enclosure','theory304-metric.md','theory304-metric.json',['spectral','poly','circulation'],'No unrestricted or noise-optimal experimental design'),
 ('work2','Quadratic-lift invariant polynomial section obstruction','theory304-native.md','theory304-native.json',['Work2','factorization'],'No exclusion of sections in the rest of A/I^3'),
 ('solid','Faithful polynomial Ore receiver and strict curved completion','theory304-native.md','theory304-native.json',['FilteredSPC','condensed-perfectoid'],'Native polynomial V only; no full-I spanning, H or solid realization'),
 ('massey','Full Heisenberg Massey sets and complex lattice maps','theory304-massey.md','theory304-massey.json',['discrete-lie','higher-operations','object-per-dimension'],'No BG higher-operation transfer or general complex classification'),
 ('Fourier','Support-sensitive relative complex Chow projector contract','theory304-corpus-agent.md','theory304-corpus-agent.json',['classical-Hodge','factorization'],'Good Prym receiver, rational descent and octic comparison not constructed'),
 ('Cartier','Three-condition derived Cartier essential image','theory304-source-receivers.md','theory304-source-receivers.json',['condensed-perfectoid','fold'],'Source characteristic-p receiver; no solid or characteristic-zero transport'),
 ('Fujita','Volume convergence without canonical discrepancy convergence','theory304-source-receivers.md','theory304-source-receivers.json',['categorical-kahler','metric','fold'],'Changing blowups; not a refutation of special Fujita existence'),
 ('profinite','Lost real form in profinite arithmetic geometry','theory304-corpus-agent.md','theory304-corpus-agent.json',['discrete-lie','fold','categorical-kahler'],'Source Spin family only; real-place augmented reconstruction remains open'),
 ('corpus','Eight corrected wave39 mechanism contracts','theory304-corpus-agent.md','theory304-corpus-agent.json',['literature','reflection'],'Statements/mechanisms checked; deep source proofs not all independently reproved'),
 ('native','Four exact supplied constructors','theory304-search.md','theory304-native-probes.json',['search','automata'],'Literal data only; no historical record-to-port binding'),
 ('search','Guarded mechanism charts and full source-contact adjudication','theory304-search.md','theory304-search-reviewed.json',['reflection','multiscale','grammar'],'Post-proof charts are not independent discoveries or performance evidence'),
 ('halo','Fresh blind four-client and conditioned benchmark scope','theory304-conditioned-halo.md','theory304-conditioned-halo.json',['benchmark-halo'],'All15 broad obligations remain open'),
 ('AC','No new legal move expansion','theory304-ac.md','theory304-ac.json',['AC','Work2'],'No new connectivity or nonreachability claim')]

SCHEMAS=[
 ('QuotientRefinement',['QuotientCycleRefinementInput'],'QuotientCycleRefinementCertificate','native',['literal rational chain matrices, subcomplex core, complete quotient kernel and boundaries']),
 ('SampledMetric',['SampledTriangleResponseInput'],'SampledTriangleInverseCertificate','native',['known addressed rational triangle model; exact2m negative samples, full native energy check']),
 ('CurvedOreJet',['NativeCurvedOreInput'],'NativeCurvedOreCertificate','native',['ordered bounded native polynomial words; symbolic Laurent coefficients not an actual-E nonzero oracle']),
 ('HeisenbergMassey',['HeisenbergMasseyInput'],'HeisenbergMasseyCertificate','native',['closed exact rational one-forms; complete defining-system ambiguity']),
 ('PrimitiveDivisor',['ActualOrthogonalOcticDivisorSquareMinus24','SmoothSurfaceNormBound'],'PrimitiveIntegralDivisor','geometry',['NS torsion free; no primitive rank-two span conclusion']),
 ('RelativeGraphProjector',['ActualFlatOrthogonalCycleFamily','ActualRationalGraphProjector'],'RelativeProjectedCycle','geometry',['fixed Fermat X; multiplicities, coefficients and pullback variance retained']),
 ('IntegralDegreeKernel',['ActualIntegralCurveGenerators','IntegralDegreeOneLine'],'IntegralPrimitiveLattice','lattice',['use integral degree subtraction, not rational orthogonal projection']),
 ('DSaturation',['ActualFullRankCurveLattice','AllLines','DSaturation','DegreeOneLine'],'IntegralNSGeneration','lattice',['source smooth degree>=5 surface; every prime-index even overlattice tested']),
 ('QuotientKernelSupport',['ActualChainMatrices','SubcomplexCore','FullQuotientKernel','RetainedIncomingBoundaries'],'NamedRationalHomologyEquivalence','quotient',['not all-degree, integral or spectral equivalence']),
 ('ScalarPoleVisibility',['PositiveNativeStiffness','ExactNegativeMatrixSamples','KnownDegreeBound'],'CompleteResponsePacket','metric',['normalization kills constant term; positive residues prevent cancellation']),
 ('CompactGapCertificate',['PositiveUnequalStiffness','DistinctCodes','CompactPositiveInterval','RationalGrid'],'CertifiedOptimalGapInterval','circulation',['Lipschitz enclosure only; no noise or unbounded-interval optimum']),
 ('StrictOreCompletion',['ActualPolynomialOrePresentation','InjectedLeadingModules'],'StrictCurvedCompletion','solid',['V intersection I^n=(e)^n; polynomial coefficients, not full A']),
 ('QuadraticGaugeObstruction',['StrictCurvedCompletion','QuadraticLiftInnerGauge','FullPolynomialDiagonalResidual'],'NoPolynomialCoefficientSection','work2',['V/(e)^3 only; changed E lift allowed']),
 ('MasseyDetection',['NativeClosedTriple','FullDefiningSystemIndeterminacy','SurvivingPeriod'],'NativeMasseyObstruction','massey',['one nonzero representative alone insufficient']),
 ('HolomorphicLatticeScaling',['NativeHeisenbergCircleLattice','DiagonalGroupMap','FixedComplexCommutation'],'HolomorphicFiniteCover','massey',['fixed integrable J; lattice inclusion not automorphism']),
 ('PrymChow',['GoodIntegralPrymFamily','ActualComplexFourierCorrespondences','SupportVanishing','CorrectToddInertia'],'ComplexRelativeChowProjectors','Fourier',['source2609.31604; no rational descent or nonintegral-fibre extension']),
 ('CartierImage',['DerivedVComplete','PerfectModVAmplitude01','LDivVanishing'],'CartierEssentialImage','Cartier',['source2609.30586; p-nilpotent base and full derived object']),
 ('SpecialFujita',['ActualKahlerApproximations','VolumeLimit','CanonicalCoefficientLimit'],'SpecialFujitaData','Fujita',['source2609.31089; volume alone is insufficient']),
 ('ProfiniteRealFormLoss',['SourceSpinArithmeticLattices','EqualProfiniteCompletions','OppositeKahlerStatus'],'ProfiniteGeometrySeparator','profinite',['n>=2,r>=2 and n odd or r even; no universal two-place impossibility'])]

WORKS=[]
def works(p,*titles):WORKS.extend((t,p) for t in titles)
works('theory304-hodge.md','Primitive divisor from the smooth-surface norm bound','Saturation property versus geometric eligibility','Integral degree-one gluing checksum','Actual relative graph projector on the universal family','Opposite-component projected Chow identity')
works('theory304-integral-lattice.md','Complete octic line incidence carrier','Exact graph and Jacobian line intersections','Forty-eight actual exceptional curve translates','Integral generated lattice and primitive degree kernel','Discriminant forms and unresolved two-primary saturation')
works('theory304-quotient.md','Quotient-kernel refinement theorem','Retain incoming boundaries and lift corrections','Support mode and its larger target','Hostile omitted-cycle and nonmetric controls')
works('theory304-metric.md','Positive scalar contraction exposes every pole','Exact finite sample interpolation and native inverse','Finite intervention sample bound','Unequal-stiffness compact design certificate','Unbounded alias and constant-energy hostiles')
works('theory304-native.md','Faithful skew-word Ore presentation','All-degree strict native polynomial filtration','Closed curved completion','Moving quadratic coefficient lifts by an inner gauge','Whole polynomial two-jet section obstruction')
works('theory304-massey.md','Literal full triple Massey constructor','Circle-product indeterminacy and surviving period','Integrable complex nilmanifold and holomorphic cover guard')
works('theory304-source-receivers.md','Explicit nonspecial volume-convergent Fujita sequence','Finite rank-one saturation controls','Lost alpha-p endomorphism after H1 observation')
works('theory304-corpus-agent.md','Corrected wave39 source contracts','Support-sensitive relative Prym Chow mechanism','Third derived Cartier essential-image guard','Profinite real-form separator and historical reopening')
works('theory304-search.md','Four literal operational constructors','Multi-input guarded mechanism charts','Frozen predecessor contact adjudication')
works('theory304-conditioned-halo.md','Fresh blind halo and conditioned four-client dispositions')
works('theory304-policy.md','Grouped trajectory readiness without training inflation')
works('theory304-main-integration.md','Independent skeptical review and selective formal kernels')

def coord(slug,values,labels,target,kind,field,scope):
    return [slug,values,labels,target,kind,{'coefficient':field,'scope':scope}]
COORDS=[
 coord('octic-ranks',[176,175,128,127],['full actual M','primitive N','full line lattice','primitive line part'],'lattice','GradedIntegralRank','Z','actual generated lattice; not integral saturation'),
 coord('line-profile',[192,30,161,30912],['all lines','meeting neighbors','skew neighbors','ordered skew differences'],'lattice','IncidenceAndShortVectorProfile','Z','n12 uses source equality characterization, not enumeration'),
 coord('discriminant-exponents',[228,420,423],['line lattice','actual M','primitive N'],'lattice','TwoAdicDiscriminantExponent','Z','base2 exponents; HNF of all generators'),
 coord('primitive-divisor',[-24,-12,1],['D square','norm upper bound','divisibility'],'geometry','PrimitiveDivisorCertificate','Z','actual D=Cplus-h on smooth octic; not primitive rank2 span'),
 coord('quotient-middle',[15,3,2],['original middle dimension','retained dimension','preserved Betti'],'quotient','NamedRationalChainReduction','Q','first explicit chain family; no metric/torsion assertion'),
 coord('sample-count',[2,4,24],['m1 separated','m2 separated','m3 full schedule bound'],'metric','ExactSampleSufficiency','Z','2m and2m*(choose(m,2)+1); not optimal sample count'),
 coord('Massey-Betti',[1,3,4,3,1],['degree0','degree1','degree2','degree3','degree4'],'massey','BettiVector','Q','Heisenberg compact quotient times circle'),
 coord('Massey-indeterminacy',[0,2],['Heisenberg','circle product'],'massey','IndeterminacyDimension','Q','triple a,a,b; both exclude zero'),
 coord('Fujita-limits',['1','1','-2','-3'],['volume','relative canonical','canonical pairing','desired canonical'],'Fujita','AsymptoticObserverSeparation','Q','changing collinear-point blowups; not special existence refutation'),
 coord('rank-one-saturation',[0,2,0,0],['norm24 before','norm24 extension','norm56 before','norm56 extension'],'geometry','ShortVectorCountControl','Z','rank-one norm threshold12; not full octic saturation'),
 coord('literal-services',[147,153,54],['rules','interfaces','catalogue'],'native','OperationalCensus','Z','literal supplied objects only')]

def build():
    install('theory304-publication-spec.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))
    print('PASS publication scope',len(WORKS),'works',len(SCHEMAS),'schemas')

if __name__=='__main__':build()

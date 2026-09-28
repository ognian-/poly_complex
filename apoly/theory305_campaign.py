"""Main-owned campaign specification; work addresses are not theorem counts."""
from theory257_adjudication import install,json_data

COMPONENTS=[
 ('lattice','Actual octic finite discriminant quadratic form','theory305-integral.md','theory305-integral.json',['poly','classical-Hodge','factorization'],'No integral NS saturation or native curve realization of formal overlattices'),
 ('quadratic','Complete order-two isotropy through a small quadratic quotient','theory305-quadratic-quotient.md','theory305-quadratic-quotient.json',['fold','factorization','classical-Hodge'],'Complete isotropy count is not short-vector classification or geometric saturation'),
 ('family','Four integral components at a native quartic wall','theory305-family.md','theory305-family.json',['poly','classical-Hodge','object-per-dimension'],'No new lattice rank or one-quarter class equality'),
 ('metric','Certified noisy samples to poles and geometry','theory305-metric.md','theory305-metric.json',['metric','spectral','RDIC'],'Conditional enclosure, not native existence or unrestricted model authentication'),
 ('native','Actual Laurent and univariate coefficient localization','theory305-native.md','theory305-native.json',['factorization','Work2','FilteredSPC','condensed-perfectoid'],'No mixed denominators, full A section obstruction or solid realization'),
 ('refinement','Metric-complete Work2 K7 refinement and residual pencil','theory305-refinement.md','theory305-refinement.json',['Work2','fold','spectral','associahedron'],'Named rational chain; no integral torsion or whole-atlas acceleration'),
 ('massey','Ordered integral Heisenberg Massey receiver','theory305-massey.md','theory305-massey.json',['discrete-lie','object-per-dimension','higher-operations'],'Named triple and full ambiguity; no strict whole-DGA comparison'),
 ('discrepancy','Same-carrier volume and canonical moment separation','theory305-discrepancy.md','theory305-discrepancy.json',['categorical-kahler','fold','metric'],'Bounded collinear blowups, not general special Fujita or moment conjecture'),
 ('Prym','Actual smooth Prym family and nodal inertia warning','theory305-corpus-agent.md','theory305-corpus-agent.json',['classical-Hodge','categorical-kahler','fold'],'Source-authorized complex relative Chow; no octic map, rational descent or nodal good-family proof'),
 ('search','Four literal services and all frozen source contacts reviewed','theory305-search.md','theory305-search-reviewed.json',['reflection','grammar','automata'],'No historical record binding, autonomous construction or measured ranking gain'),
 ('halo','Fresh blind and conditioned four-client dispositions','theory305-conditioned-halo.md','theory305-conditioned-halo.json',['benchmark-halo'],'All15 broad obligations remain open'),
 ('AC','No new native AC move expansion','theory305-ac.md','theory305-ac.json',['AC','Work2'],'No new connectivity or nonreachability assertion')]

SCHEMAS=[
 ('NoisyEnclosure',['NoisyTriangleEnclosureInput'],'NoisyTriangleEnclosureCertificate','metric',['bounded exact measurements; supplied model and error premise; conditional inclusion only']),
 ('LaurentJet',['NativeLaurentOreInput'],'NativeLaurentOreCertificate','native',['actual C inverse; finite symbolic coefficient shadow and bounded precision']),
 ('K7Metric',['Work2K7MetricRefinementInput'],'Work2K7MetricRefinementCertificate','refinement',['actual addressed K7 rational chain and supplied boolean metric/core choices']),
 ('OrderedMassey',['OrderedHeisenbergMasseyInput'],'OrderedHeisenbergMasseyCertificate','massey',['literal integer group elements and diagonal maps; exact cochain correction']),
 ('QuadraticDiscriminant',['EvenIntegralGram','ExactDualPairing'],'FiniteDiscriminantQuadraticForm','lattice',['q modulo2Z and pairing moduloZ retained']),
 ('RadicalQuotient',['IntegerValuedTwoTorsionForm','PolarRadical','QuadraticRadicalVanishing'],'NonsingularF2QuadraticQuotient','quadratic',['not a quotient of lattices preserving short vectors']),
 ('IsotropyCount',['NonsingularF2QuadraticQuotient','RadicalDimension','ExactQuotientZeroCount'],'CompleteOrderTwoIsotropyCount','quadratic',['finite quadratic zero count, not native symmetry or saturation']),
 ('NativeWallComponents',['ActualFlatOcticFamily','QuarticWallFactorization','IntegralComponentProof'],'IntegralChowComponentSum','family',['actual sixfold, multiplicities and coefficient extension; not surface lattice']),
 ('SampleCoefficientBox',['CertifiedSampleErrors','NativeDegreeContract','InterpolationContractionBound'],'CertifiedCoefficientBoxes','metric',['every compatible model, not existence']),
 ('NativeUnit',['ActualAdicCompletion','UnitResidue','ActualElementLift'],'NativeCompletedInverse','native',['two-sided geometric inverse; no coefficient section assumed']),
 ('SeparateDenominator',['ActualPrefixInjection','SeparateUnivariateCoefficientDenominators'],'StrictNativeRationalCoefficientReceiver','native',['mixed difference denominators excluded']),
 ('LocalizedObstruction',['StrictNativeRationalCoefficientReceiver','MovedQuadraticGauge','DefinedNonzeroDiagonalResidual'],'NoScopedCoefficientSection','native',['W_rat three-jet only, not whole A']),
 ('MetricRefinement',['ActualChainRefinement','PositiveChainMetrics','EliminatedPencil'],'MetricAndResponseResidualPacket','refinement',['harmonic isometry plus full frequency residual; no constant reduced isospectrality']),
 ('OrderedCupCorrection',['IntegralHeisenbergNerve','BinomialCupSquarePrimitive','OrderedABCochainPrimitive'],'IntegralMasseyCocycle','massey',['retain sign and complete defining-system ambiguity']),
 ('BoundedMoment',['CollinearPointBlowup','AmpleExceptionalWeights','BoundedExceptionalCount'],'CanonicalDiscrepancyControl','discrepancy',['delta squared <=N epsilon; no arbitrary modifications']),
 ('SmoothPrymClient',['ActualGenusFourDoubleCoverFamily','InjectiveJacobianPullback','AllGoodFamilyGuards'],'GoodRelativePrymReceiver','Prym',['smooth open base only; nonidentity inertia empty']),
 ('PrymBoundary',['NodalDoubleCoverBoundary','TwoTorsionPullbackKernel'],'NewEndoscopicSupportDebt','Prym',['new support is not proof of boundary good-fibration hypotheses'])]

WORKS=[]
def works(path,*titles):WORKS.extend((title,path) for title in titles)
works('theory305-integral.md','Actual finite discriminant quadratic form','Order-two isotropic lifts and exact overlattices','Short-vector geometric exclusion without saturation')
works('theory305-quadratic-quotient.md','Integer-valued two-torsion quadratic module','Rank12 quotient and111-dimensional radical','Complete isotropy count from4096 quotient elements')
works('theory305-family.md','Actual complex quartic-wall equations','Integral reduced components and multiplicity one','Integral Chow sum across the flat family')
works('theory305-native.md','Native unit lifting without a coefficient section','Faithful Laurent Ore presentation','Strict completion with separate univariate denominators','Persistent moved-lift section obstruction')
works('theory305-metric.md','Noisy rational interpolation family enclosure','Certified positive pole brackets and derivative guards','Residue addresses and conditional metric recovery','Remaining-sample consistency and hostile model controls')
works('theory305-refinement.md','Metric harmonic refinement on actual Work2 K7','Eliminated pencil and response reconstruction','Artificial Schur poles and metric-erasure separator')
works('theory305-massey.md','Ordered cup-square binomial correction','Integral primitive period and full Massey ambiguity','Naturality up to explicit integral coboundary')
works('theory305-discrepancy.md','First and second canonical moments on one carrier','Bounded exceptional complexity and discrepancy control')
works('theory305-corpus-agent.md','Native smooth genus-four double-cover Prym family','Good-fibration guards and source relative Chow projectors','Nodal inertia support and normalization obstruction','Cartier and profinite residual controls retained')
works('theory305-search.md','Four guarded literal constructors','Thirty-six source contacts adjudicated','Multi-input sketches with visible missing producers')
works('theory305-conditioned-halo.md','Fresh blind halo and four conditioned client receipts')
works('theory305-policy.md','Grouped trajectory export without training inflation')
works('theory305-main-integration.md','Independent skeptical review and four selective Lean kernels')

def coord(slug,values,labels,target,kind,field,scope):return [slug,values,labels,target,kind,{'coefficient':field,'scope':scope}]
COORDS=[
 coord('two-torsion',[123,12,111],['dimension','polar rank','radical dimension'],'quadratic','QuadraticModuleRank','Z','integer ranks of the actual F2 quadratic module; different from chain degree'),
 coord('Arf',[0,2080,2016,4096],['Arf','quotient zeros','quotient ones','enumerated quotient'],'quadratic','FiniteQuadraticProfile','Z','integer profile; underlying quadratic field F2, Arf in {0,1}; not short vectors'),
 coord('isotropic-count',[str(2**122+2**116-1)],['nonzero isotropic order-two classes'],'quadratic','ExactIsotropicCardinality','Z','2^122+2^116-1; no geometric realization claim'),
 coord('short-overlattice',[175,423,2,421,8],['rank','original2-exponent','index','extension2-exponent','exhibited positive norm'],'lattice','IntegralOverlatticeControl','Z','norm8 contradicts geometric bound12'),
 coord('quartic-wall',[6,3,4,16,64,1],['ambient dimension','cycle dimension','components','component degree','total degree','each multiplicity'],'family','NativeComponentProfile','Z','specific t=i two-surface-block family'),
 coord('K7-metric',[20,1,19,20,400,20,210],['facets','retained','eliminated','Gram','energy','unitmetric eigenvalue','weighted eigenvalue'],'refinement','MetricRefinementProfile','Q','one retained mode is not full spectrum'),
 coord('ordered-period',[-1,0,0,0],['XZ','YZ','XT','YT'],'massey','OrientedIntegralPeriod','Z','ordered torus orientation, full ambiguity rank2'),
 coord('volume-collision',['1/5','3/5','13/25','2/25'],['common deficit','first canonical moment','second canonical moment','difference'],'discrepancy','SameCarrierObserverCollision','Q','actual two-point blowup, both ample'),
 coord('Prym',[2,4,2,16,5],['base curve genus','cover genus','Prym dimension','torsion group order','deleted parameters'],'Prym','SmoothPrymProfile','Z','a^5!=1; boundary changes inertia'),
 coord('services',[151,157,54],['rules','interfaces','catalogue'],'search','OperationalCensus','Z','literal objects only')]

if __name__=='__main__':
    install('theory305-publication-spec-v2.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))

"""Serialize root-adjudicated Theory345 specifications and source passages.

This is a serializer, not a claim promoter. Native proofs and the independent
review must precede the root-authored publication specification.
"""
import json
from copy import deepcopy
from hashlib import sha256
from theory257_adjudication import ROOT,file_sha,install,json_data

TAG='theory345'
TITLE='Integral three-cell arithmetic, retained normalization fibres and lossless metric-aware constructions'
def pin(p):return dict(path=p,sha256=file_sha(ROOT/p))
def read(p):return json.loads((ROOT/p).read_text())
def axis(name,labels):return dict(name=name,labels=labels)
def coord(slug,kind,carrier,coefficient,values,axes,proof,scope):
    return dict(slug=slug,kind=kind,carrier=carrier,coefficient=coefficient,values=values,axes=axes,proof=TAG+'-'+proof+'.md',scope=scope)

SOURCE_READS=[
 ('2609.38992v1','v1.tex',[(308,399),(492,530)],'actual category composition and coefficient image equation;not field-rank over nonfields'),
 ('2609.21384v1','Mitra_Offen_Sayag_Hypotheses.tex',[(720,811)],'free integer-orbit finite-support signed recurrence;no general distinguishedness or finite-field cast'),
 ('2609.39309v1','3general_resolution.tex',[(1,125)],'Cox Jacobian/cone with unramifiedness and coefficient branch'),
 ('2609.39309v1','5jumping_loci.tex',[(45,154)],'actual minors and expected-codimension condition;not automatic Porteous class'),
 ('2609.38801v1','main.tex',[(658,679),(2104,2140),(2350,2438)],'rational correspondence splitting and smooth-proper specialization;no arbitrary Hodge backlift'),
 ('2609.40238v1','main.tex',[(200,272),(3495,3542)],'mixed positivity and distinguished branch;global PDE theorem not finite-slice test'),
 ('2609.23172v1','freeMapsOnTori.tex',[(125,235),(452,566)],'product free-map seeds required;quaternionic mixed-Hessian mechanism separately realized'),
 ('2609.21399v1','main.tex',[(262,326),(2118,2126)],'connected-sum reverse Riesz/Sobolev-Fredholm lane;not same mixed-boundary heat receiver'),
 ('2609.27412v1','Equivariant_boridsm_rigidity_2.tex',[(360,429)],'complete smooth fan from formal equivariant weights;ordinary Betti is lossy'),
 ('2609.39707v1','main.tex',[(296,330),(610,632)],'actual graded ring then equivariant line-bundle lift;not claimed continuous map'),
 ('2609.39721v1','text.tex',[(1160,1200)],'naive categorical duality fails;module-category repair is another construction'),
 ('2609.39079v1','Twistor_Satake.tex',[(2330,2372)],'active Ext-formality proof versus ignored macro;purity/field/source hypotheses retained'),
 ('2609.39293v1','ekedahl-equivalence-paper.tex',[(1480,1595)],'finite interval completeness and two-band Hom comparison;not arbitrary condensed realization'),
]

def sources():
    passages=[];files={};papers=[]
    for paper,rel,ranges,scope in SOURCE_READS:
        base='../poly-assist/sources/arxiv/'+paper
        path=base+'/source/'+rel
        for p in [path,base+'/source.tar',base+'/metadata.json',base+'/source/00README.json']:
            if (ROOT/p).is_file():files[p]=pin(p)
        lines=(ROOT/path).read_bytes().splitlines(keepends=True)
        assert max(b for a,b in ranges)<=len(lines)
        for a,b in ranges:
            raw=b''.join(lines[a-1:b])
            passages.append(dict(paper=paper,path=path,lines=[a,b],raw_text=raw.decode(),
                raw_sha256=sha256(raw).hexdigest(),source_sha256=file_sha(ROOT/path),
                root_genuinely_read=True,authority='passage-scoped mechanism;not whole-paper endorsement',scope=scope))
        if paper not in papers:papers.append(paper)
    reports=[pin('../poly-assist/'+p) for p in ('wave-43.md','wave-43-track3-deep.md','wave-43-track4-band.md')]
    install(TAG+'-source-audit.json',json_data(dict(schema='Theory345RootSourceAudit-v1',
        papers=papers,files=list(files.values()),passages=passages,wave_reports=reports,
        mirror_read_only=True,mirror_modified=False,sources_redownloaded=False,whole_paper_endorsements=0,
        blind_before_source_intake=True,prior_23124_Albanese_recovery_not_new=True,
        optional_39159_comass_PDE_deferred=True,
        corrections=['No Reedy graph-only normalization or nonfield rank cast',
          'Free-to-cyclic folding retains lower-support,parity,wraparound and characteristic debt',
          'Cox-cone unramified branch is not finite-flat Chow transfer guard',
          'Positive top volume alone is not positive Kähler branch or global PDE solution',
          'Toric graded ring map is not a supplied continuous map;source p1 product display has wrong degree',
          'Naive categorical duality failure remains;repair/purity/formality/detection hypotheses are separate',
          'Reverse-Riesz connected sum is not native4D heat/Schur/form receiver'],automatic_promotions=0)))
    clients=deepcopy(read('theory344-conditioned-halo.json')['clients'])
    blind=[pin(TAG+'-blind-hodge-kahler.md'),pin(TAG+'-blind-cm-lie.md')]
    install(TAG+'-blind-halo.json',json_data(dict(schema='Theory345BlindHalo-v1',
        packets=blind,clients=[dict(client_id=c['client_id'],status='unchanged-open',remaining=c['residual_after']) for c in clients],
        four_clients_checked=True,all_fifteen_hard_gates_remain_open=True,
        fresh_roles_before_frontier_or_literature=True,automatic_promotions=0)))
    print('PASS root passage audit',len(papers),len(passages),len(files),flush=True)

def build():
    import theory345_overlap as overlap
    import theory345_normalization as normalization
    import theory345_uniform as uniform
    import theory345_pole as pole
    import theory345_geometric as geometric
    import theory345_cross as cross
    components=[]
    rows=[
      ('overlap','overlap','Actual integral three-cell arithmetic and honest signed fold',overlap,'integral-three-skeleton',overlap.SCHEMA,overlap.OUTPUT_INTERFACE,'Z',
       'ActualAddressedCubicalThreeCellsWithSignedIncidences','Actual4cells/full Poincare receiver,projective cycle-class map and arbitrary-cover actions remain;H3 retains80 ambient-boundary classes.'),
      ('normalization','uniform','Coefficient-aware normalization, off-diagonal laws and signed factorization',normalization,'coefficient-normalization',normalization.INPUT_SORT,normalization.OUTPUT_SORT,'declared mode:Z,F2 or F2[x]/x^2',
       'ActualCategoryCompositionAndCoefficientImageEquations','Larger supplied categories,natural simultaneous choices,free-to-cyclic chain transport and representation-theoretic receivers remain.'),
      ('uniform','overlap','Lossless signed output re-entry with complete dependency closure',uniform,'lossless-hierarchy-reentry',uniform.INPUT_SORT,uniform.OUTPUT_SORT,'Z',
       'CompletePinnedSignedColumnCaptureAndAllFaceGaugeDependencies','New capture families and global mesh exhaustion remain;this5D witness closure is complete and reusable,not arbitrary storage admission.'),
      ('pole','pole','Same-domain nonconstant metric response and uniform quaternionic mixed Hessian',pole,'nonconstant-metric-jet',pole.INPUT_SORT,pole.OUTPUT_SORT,'R/C exact-rational parameter slice',
       'ActualSmoothInteriorConformalFieldAndFixedDegreeCurrentConvention','Analytic port is a conditional written-theorem parameter receipt,not a phi-bound evaluator or numerical operator;new heat parametrix/full Schur,free seed maps and trace realization remain.'),
      ('geometric','exploration','Named Cox,determinantal,Chow and positive-form constructors',geometric,'named-geometric-construction',geometric.INPUT_SORT,geometric.OUTPUT_SORT,'Q or Fp geometric field;rational Chow separately',
       'ActualNamedPolynomialMapOrSmoothProperFamilyAndCycleCorrespondences','Arbitrary Cox families,correct-codimension Porteous,nonconstant smooth-DVR comparison and general Hodge lifting/PDE remain.'),
      ('cross','cross','Marked fan reconstruction and categorical duality separators',cross,'marked-fan-duality',cross.INPUT_SORT,cross.OUTPUT_SORT,'Z character lattice;Q ordinary Betti separately',
       'CompleteSmoothMarkedFanWithFormalIndependentTangentWeights','Unmarked classification,general source categories and actual sheaf/module-category repair remain;finite duality control is not such a category.')]
    for slug,parent,title,mod,exe,ins,outs,coef,missing,debt in rows:
        components.append(dict(slug=slug,parent_slug=parent,title=title,proof=TAG+'-'+slug+'.md',module=TAG+'_'+slug,
            executor=exe,input_sort=ins,output_sort=outs,coefficient=coef,missing_producer=missing,debt=debt,modes=list(mod.MODES)))
    components.append(dict(slug='exploration',parent_slug='exploration',title='Namespace-safe prospective contacts and source-derived chart adjudication',
        proof=TAG+'-exploration-adjudication.md',debt='No declaration-to-object aliases;7 genuine node seeds among28 contacts. Two-hop metadata candidates and incomplete horn need actual compatible producers.'))
    coords=[
      coord('three-cell-face-vector','ActualCWAndSubdivisionFaceVector','addressed coordinate3-skeleton of period3 four-torus','Z',[[81,324,486,324],[81,1134,2916,1944]],
       [axis('carrier',['cubical','native-subdivision']),axis('chain degree',['0','1','2','3'])],'overlap','No4cells;not full Freudenthal3-skeleton'),
      coord('integral-three-skeleton-homology','NativeIntegralHomologyProfile','actual X3','Z',[1,4,6,84],[axis('degree',['0','1','2','3'])],'overlap','Free groups;top80 ambient boundaries not filled'),
      coord('fold-H2','NativeIntegralFoldCokernelInvariantFactors','X3 -> actual deck CW quotient','Z',[9]*6,[axis('plane',['01','02','03','12','13','23'])],'overlap','H2 kernel0,image9Z6;source has no torsion'),
      coord('fold-H3','NativeIntegralFoldCokernelInvariantFactors','X3 -> actual deck CW quotient','Z',[27]*4,[axis('triple',['012','013','023','123'])],'overlap','Kernel rank80;projected transfer3 is not full H3 transfer'),
      coord('ambient-intersection','NativeAmbientIntersectionMatrix','coordinate planes in separately named full oriented T4','Z',[[0,0,0,0,0,1],[0,0,0,0,-1,0],[0,0,0,1,0,0],[0,0,1,0,0,0],[0,-1,0,0,0,0],[1,0,0,0,0,0]],
       [axis('left plane',['01','02','03','12','13','23']),axis('right plane',['01','02','03','12','13','23'])],'overlap','Ambient fundamental4-chain supplied;not native intersection on X3'),
      coord('normalization-choice','NativeNormalizationAndChoiceFibreCardinality','actual two-object simplex category over dual numbers','F2[x]/x^2',[4,1,1,0],
       [axis('fibre',['Reedy-normalization','parallel0','parallelx','simultaneous'])],'normalization','Noncentral right projectors;individual sections do not imply simultaneous section'),
      coord('standard-off-diagonal','NativeCoefficientFreeHomRank','actual Delta1/Delta2 standards','F2[x]/x^2',[1,0],
       [axis('direction',['Delta2->Delta1','Delta1->Delta2'])],'normalization','First is R(i1-i2),reverse0;not orthogonal/groupoid cast'),
      coord('cyclic-IplusT','NativeSignedCyclicKernelAndCokernelProfile','I+T on integer cyclic occurrence carriers N1..8','Z',[[0,1,0,1,0,1,0,1],[0,1,0,1,0,1,0,1],[2,0,2,0,2,0,2,0]],
       [axis('invariant',['kernel rank','cokernel free rank','nontrivial finite cokernel order(0=none)']),axis('N',[str(i) for i in range(1,9)])],'normalization','N1 is[2];F2 is separate;allN written formula'),
      coord('hierarchy-capture','LosslessSignedColumnCaptureProfile','frozen5D Hom witness plus all recursive faces/gauges','Z',[6456,8127,12,8092950],
       [axis('quantity',['old checkpoint addresses','complete columns','chunks','raw bytes'])],'uniform','Full payload re-entry;not digest substitute;global mesh not exhausted'),
      coord('conformal-density','NativeFourDimensionalDegreeDensityExponent','g_e=exp(2e phi)g on same Omega4D','R',[4,2,0,-2,-4],
       [axis('form degree',['0','1','2','3','4'])],'pole','Written form-domain theorem;phi assumptions not runtime evaluated'),
      coord('quaternionic-uniform-bound','NativeMixedHessianUniformUpperBound','fixed lambda1/4,nu1/8 Hopf mixed-Hessian receiver','R',['-9/262144'],
       [axis('bound',['detH upper bound'])],'pole','Written uniform trig proof;not sampled minimum;free seed maps not supplied'),
      coord('conic-E-and-N','NativeCoefficientAwareBundleSplitting','actual Veronese P1->P2','field-characteristic-branch',[[1,1,4],[0,2,4]],
       [axis('characteristic',['not2','2']),axis('bundle degree',['E first','E second','N'])],'geometric','Unramified conic in both;Frobenius precomposition rejected'),
      coord('named-Chow-graded','NativeRationalChowGradedDimension','constant P1xP1 over named equal-characteristic DVR','Q',[1,2,1],
       [axis('codimension',['0','1','2'])],'geometric','Actual relative section cycles and diagonal projectors;not general family lift'),
      coord('degree-two-Chow-transfer','NativeFiniteFlatPushPullMatrix','coordinate square map P1xP1->P1xP1','Q',[[1,2,1,2],[2,1,2,1]],
       [axis('map',['pullback','pushforward']),axis('basis',['1','V','H','VH'])],'geometric','Finite flat even char2 inseparable;pushpull2Id,not unramified'),
      coord('named-positive-cone','NativePositiveProductFormObserver','a2,b3 product FubiniStudy on P1xP1_C','Q',[12,5,3,2],
       [axis('observer',['top square','mixed chi','curve V','curve H'])],'geometric','Actual product form;negative top-positive branch rejected;not global PDE'),
      coord('toric-lossy-Betti','NativeOrdinaryBettiCollision','complete marked Hirzebruch fans a0,a2','Q',[[1,2,1],[1,2,1]],
       [axis('a',['0','2']),axis('degree',['0','2','4'])],'cross','Formal equivariant tangent weights distinguish despite same ordinary Betti')]
    schemas=[dict(name=c['executor'],inputs=[c['input_sort']],output=c['output_sort'],proof=c['proof'],executor=c['executor'],
        guards=['explicit supplied literal only;no source-record binding',c['debt']]) for c in components if 'module' in c]
    written=[
      ('integral-H2-native-filler',['ActualAddressedIntegralTwoCycle','ZeroPrimitivePlaneCoordinates'],'NativeAddressedIntegralThreeFiller','overlap','dK+Kd=1-IP with actual3cells;ambient4-filling forbidden'),
      ('signed-cup-subdivision',['ActualOrderedSeamCochains','SignedNativeCubicalSubdivision'],'NativeSignedCupComparison','overlap','Nonclosed Leibniz,input shifts and Koszul signs;not arbitrary cochain equality'),
      ('top-fold-kernel-residual',['ActualDeckTransfer','ActualCoordinateThreeTorus'],'NativeTopTransferCorrection','overlap','Projected3I not fullH3;retain four81-cell corrections and ambient-only fillers'),
      ('normalization-projector',['ActualFiniteReedyCategory','CoefficientCompatibleNormalizationSolution'],'NativeRightRepresentableIdempotent','normalization','Actual composition/variance;retain choice fibre and offdiagonal Hom'),
      ('parallel-choice-obstruction',['ActualNoninvertibleCoefficientArrows','AllImageSectionFibreOccurrences'],'NativeSimultaneousChoiceObstruction','normalization','Individual choices not simultaneous;fixed coefficient ring'),
      ('free-signed-factorization',['ActualFreeOrbitFiniteMultiplicity','VanishingAlternatingDefects'],'NativeFiniteSignedProducer','normalization','Lower tail0 and all signed tails>=0 for positivity;no cyclic cast'),
      ('cyclic-signed-factorization',['ActualCyclicIplusTMatrix','ExactDeclaredCoefficientAndTarget'],'NativeParityDependentChoiceFibre','normalization','Odd Z cokZ2;even Z free defect;char2 totalsum;N1 multiplicity'),
      ('complete-column-reentry',['BoundedPinnedCompleteSignedCapture','AllRecursiveFaceAndGaugeOccurrences'],'NativeCheckedHigherHomColumns','uniform','Preflight actual totals;check all stored equations;not allglobalcolumns'),
      ('conformal-form-jet',['ActualOmega4DFormDomain','SmoothCompactInteriorPhiAndSupBound','FixedMarkedCurrentFunctionals'],'GuardedNonconstantFormAndCurrentJet','pole','Written analytic theorem;domain unchanged only at form level;include dphi wedge term'),
      ('quaternionic-mixed-Hessian',['PositiveBranchHopfLoops','ActualQuaternionMultiplicationTensor'],'NativeUniformNonzeroMixedHessian','pole','Fixedlambda1/4,nu1/8;universal bound,not samples;free product needs actual f/g'),
      ('Cox-normal-cone',['ActualPolynomialConicMap','EverywhereInjectiveDifferential'],'NativeCoefficientAwareNormalLineBundle','geometric','Actual Euler branch char2;no cone normal-bundle cast for ramified map'),
      ('determinantal-scheme',['ActualPolynomialBundleMap','FullSignedMinorsAndBezoutWitnesses'],'NativeRankDropScheme','geometric','Multiplicity retained;expected codimension alone not Porteous cycle'),
      ('Chow-projector-specialization',['ActualSmoothProperNamedDVRFamily','ActualRelativeCycleProjectorAndSplitting'],'NativeSpecializedSplitChowCorrespondence','geometric','Q coefficients;proper cycle composition;base-change;no general Hodge lift'),
      ('finite-flat-degree-transfer',['ActualNamedFiniteFlatMap','ActualGraphAndTransposeCycles'],'NativeRationalChowRetraction','geometric','Actualdegree2;inseparabilityallowed;not arbitrary sourcemap'),
      ('marked-fan-reconstruction',['CompleteSmoothMarkedFan','FormalIndependentTangentWeightMonomials'],'NativeMarkedMaximalCones','cross','Character lattice retained;ordinary cohomology projection deliberately lossy')]
    schemas.extend(dict(name=a,inputs=b,output=c,proof=TAG+'-'+d+'.md',guards=[e]) for a,b,c,d,e in written)
    topics=[
      ('Actual addressed coordinate3-cell attachment','overlap'),('Signed Freudenthal tetrahedral subdivision','overlap'),
      ('Integral primitive H2 contraction and plane basis','overlap'),('Native2-cycle fillers and independent Smith route','overlap'),
      ('Unfilled H3 and ambient-boundary residual','overlap'),('Signed cup and nonclosed Leibniz geometry','overlap'),
      ('Native seam cochain subdivision comparison','overlap'),('Guarded ambient intersection fundamental chain','overlap'),
      ('Honest deck H2 image and cokernel','overlap'),('Top transfer corrections lost by a scalar fold','overlap'),
      ('Actual Reedy composition and normalization equation','normalization'),('Four noncentral representable projectors','normalization'),
      ('Off-diagonal standard-module law','normalization'),('Parallel section fibres and coefficient obstruction','normalization'),
      ('AllN integer cyclic parity and cokernel','normalization'),('Characteristic-two and N1 multiplicity','normalization'),
      ('Free-orbit lower-support factorization','normalization'),('Positive signed producer versus cyclic fold','normalization'),
      ('Complete8127-column dependency capture','uniform'),('Bounded chunk re-entry and storage guards','uniform'),
      ('Stored Hom equations and prescribed gauge recovery','uniform'),('Same4D nonconstant closed-form comparison','pole'),
      ('Degree-aware Riesz and gradient correction','pole'),('Uniform first-jet remainder and operator nonclaim','pole'),
      ('Quaternionic multiplication determinant identity','pole'),('Uniform global mixed-Hessian bound','pole'),
      ('Conditional free-map product seed boundary','pole'),('Actual Cox conic coefficient branch','geometric'),
      ('Determinantal scheme with multiplicity and excess','geometric'),('Named relative Chow cycles and split projector','geometric'),
      ('Smooth proper specialization of actual correspondences','geometric'),('Finite-flat graph-cycle degree-two transfer','geometric'),
      ('Product Kahler cone and negative-volume branch','geometric'),('Marked fan equivariant reconstruction','cross'),
      ('Categorical duality and strictification separators','cross'),('Prospective namespace-safe cross-lineage contacts','exploration'),
      ('Source-derived two-hop chart and missing-face adjudication','exploration'),('Primary source corrections and independent review','main-integration'),
      ('Selective Lean and grouped recurring lane receipts','main-integration'),('Validated synthesis and strongest successor','main-integration')]
    old=read('theory344-publication-spec.json')['benchmark_deltas']
    deltas={'classical-hodge':'Native integral H2/cup/fillings plus actual rational Chow graph/projector/specialization enrich compiler. No arbitrary projective cycle producer or filtered-period comparison.',
      'categorical-kahler':'Actual product positive branch and conditional nonconstant-form/quaternionic estimates strengthen metric tools. No conjecture-specific categorical/PDE solution.',
      'condensed-perfectoid':'Coefficient-aware category standards,offdiagonal and choice fibres sharpen algebra. Ordinary finite normalization is not continuous/solid unbounded realization.',
      'discrete-lie':'Actual deck CW fold preserves integer9/27 image defects and top80-dimensional residual. No arbitrary group/building/global ambient extension supplied.'}
    dispositions={
      'Q1':'CoefficientAddressedFold is relevant but supplies no actual cube producer;period/cup receipts remain different receivers.',
      'Q2':'Choice-fibre contact retains history;no supplied category composition or coefficient normalization equation.',
      'Q3':'Occurrence orbit/sign contacts motivate parity;actual I+T and free lower-support producers constructed manually.',
      'Q4':'HistoricalS4 octic schema does not bind signedHom column capture;new full dependency storage locally constructed.',
      'Q5':'Exact-form/contact square lacks same4D variable metric/form producer;new analytic port is a written theorem parameter receipt.',
      'Q6':'Metric/Morita/Tor/cycle contacts are different clients;actual Cox,DVR cycle and quaternionic recipes supplied separately.',
      'Q7':'Conditionalproducer/completion contacts retain holes;incomplete cdr-h017 face cdr-e035 does not supply a native filler.'}
    spec=dict(title=TITLE,main_review=pin(TAG+'-main-integration.md'),active_search=TAG+'_live_search_current',
        blind_packet=TAG+'-blind-halo.json',automatic_promotions=0,
        guards=['automatic_promotions=0;root receiver-local adjudication',
          'Coefficient,domain,branch,orientation,grading,variance,effectivity and native realization retained',
          'Written,computational,independent,source-scoped and Lean kernel authorities distinct'],
        components=components,coordinates=coords,schemas=schemas,first_work=41087,
        works=[dict(title=t,proof=TAG+'-'+s+'.md' if s!='exploration' else TAG+'-exploration-adjudication.md') for t,s in topics],
        source_dispositions=dispositions,
        benchmark_deltas={k:dict(**{'class':'unchanged'},delta=deltas[k],remaining=v['remaining']) for k,v in old.items()},
        corpus_packets=[TAG+'-source-audit.json',TAG+'-normalization.md',TAG+'-geometric.md',TAG+'-cross.md'],
        role_disclosures=['Two fresh blind roles freeze allfour clients before native/source roles;same-agent later authorship is one origin,not independent votes',
          'Thread spawn cap reached;completed prior agents reused for separately bounded geometric and independent reviewer roles;prior wave43 knowledge disclosed',
          'Independent second reviewer checks root metric/storage/fan lanes;root corrects storage preflight gap and performs sole integration'],
        links=[['overlap','uniform','Actual signed higher columns and all face/gauge dependencies become admitted bounded re-entry;not a digest cast'],
          ['normalization','overlap','Actual coefficient/occurrence laws distinguish boundary factorization and cup/chain operations;not a common receiver identification'],
          ['geometric','pole','Actual product positive-form slice and quaternionic/form estimates retain distinct global analytic and family obligations'],
          ['cross','exploration','Lossy ordinary Betti and declaration namespaces require retained equivariant/typed data;no lexical native binding']],
        coherences=[dict(incidence=['t345-overlap','t345-normalization','t345-uniform'],meaning='Retained integral degree/coefficient/occurrence comparisons;not global across-category commuting square'),
          dict(incidence=['t345-geometric','t345-pole','t345-cross','t345-exploration'],meaning='Positive/negative receiver comparison with exact remaining maps;not universal Hodge or categorical realization')])
    install(TAG+'-publication-spec.json',json_data(spec))
    for slug,_,_,mod,*rest in rows:
        install(TAG+'-'+slug+'-evidence.json',json_data(mod.certificate()))
    cfg=deepcopy(read('search-current.json'));cfg.update(backend=TAG+'_live_search_current',entrypoint='apoly/'+TAG+'_search.py',
        data={**cfg['data'],'atlas':'atlas-deltas/'+TAG+'/atlas/manifest.json','grammar':'atlas-deltas/'+TAG+'/grammar-manifest.json','coordinates':TAG+'-coordinate-delta.json'},
        status='Actual integral3cells/cups/top-transfer residual;coefficient normalization;complete signed re-entry;conditional nonconstant form jets;named Cox/Chow/positive forms;namespace-safe prospective exploration')
    install(TAG+'-current-config.json',json_data(cfg))
    print('PASS root specification',len(schemas),'schemas',len(coords),'coordinates',len(topics),'works',flush=True)

if __name__=='__main__':
    import sys
    sources() if len(sys.argv)>1 and sys.argv[1]=='sources' else build()

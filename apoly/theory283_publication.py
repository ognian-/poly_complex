"""Main-only append-only publication after independent receiver reviews."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory282_live_search_current import CURRENT as PARENT
from theory283_live_search_current import CURRENT

MAIN='theory283-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'retain coefficient, carrier, domain, action, orientation, grading and native realization',
 'source similarity and matching sorts do not bind records to native inputs',
 'finite checks, written proofs, source authority and formal kernels remain distinct']
COMP=[["hodge","Same-cycle projective Chow quotient and six-curve infinity","theory283-hodge.md","theory283-hodge-review.json",["Hodge","fold","Work2"],"Full infinity kernel, Chow projector eigenrelation, integral saturation and global Hodge target remain."],["solid","Canonical native commutator lifts on the scalar-difference module","theory283-solid.md","theory283-solid-review.json",["condensed","factorization","p-adic"],"Full multiplication, all units and geometric perfectoid realization remain."],["spectral","Noncommuting matrix moments and framed trace spectral transport","theory283-spectral.md","theory283-spectral-review.json",["discrete-Lie","spectral","RDIC","Fox-H","fold"],"Higher-rank building realization, exact edge behavior and finite gamma-ratio representation remain."],["AC","Paid deeper all-helper paths and exact all-n family","theory283-ac-proof.md","theory283-ac-review.json",["Andrews-Curtis","automata","Work2"],"No prospective success-rate gain; hard presentations, global shortest paths and general AC remain."],["mellin","Two-parameter opposed pole continuation and exceptional cancellation","theory283-mellin.md","theory283-mellin-review.json",["Fox-H","EML","factorization","fold"],"No native contour at pinch or general collision classification."],["corpus","Read-only equivariant completion and modulus receiver obstruction","theory283-corpus.md","theory283-corpus.json",["literature"],"Source authority does not compute global infinity cohomology."],["search","Fixed source reservations and supplied exact pole feedback","theory283-search.md","theory283-search-review.json",["reflection","mechanism-search"],"No blind discovery, ranking comparison or source-to-input binding."],["native","Supplied rational unit-slope pole separation certificate","theory283-native.md","theory283-native-review.json",["Fox-H","search"],"No analytic convergence, curved-contour decision or parameter singularity order."],["formal","Reusable commutator and pole algebra kernels","theory283-formal.md","theory283-formal.json",["formalization"],"Deep analytic, geometric and native claims remain written mathematics."],["halo","Fresh blind and conditioned four-client halo","theory283-conditioned-halo.md","theory283-conditioned-halo.json",["benchmarks"],"All fifteen hard benchmark ASTs remain open."],["policy","Grouped trajectories and guarded readiness","theory283-policy.md","theory283-policy.json",["trajectory-policy"],"No training or independent holdout gain."]]
WORKS=[["Pinned successor and inherited obligations","theory283-plan.md"],["Fresh blind four-client baseline","theory283-blind-halo.md"],["Actual weighted projective receiver","theory283-hodge.md"],["Six-curve reduced infinity and normalization arcs","theory283-hodge.md"],["Same-Chow rank-two quotient section","theory283-hodge.md"],["Projected cohomology and retained infinity kernel","theory283-hodge.md"],["Naive modulus obstruction","theory283-hodge.md"],["Lift-independent native commutators","theory283-solid.md"],["Canonical all-scalar partial section","theory283-solid.md"],["Transcendental scalar rigidity and normalizer","theory283-solid.md"],["Matched multiplication hostile receivers","theory283-solid.md"],["Noncommuting matrix gap and determinant","theory283-spectral.md"],["Third-moment word-correlation separator","theory283-spectral.md"],["Full framed matrix spectral measure","theory283-spectral.md"],["Native noncommutative resolvent and heat Mellin","theory283-spectral.md"],["All-helper streaming and paid depth-four transport","theory283-ac-proof.md"],["Frozen equal-budget producer comparison","theory283-ac.md"],["All-n literal AC certificate family","theory283-ac-family.md"],["Two-parameter contour continuation","theory283-mellin.md"],["Confluence and exceptional anti-diagonal cancellation","theory283-mellin.md"],["Read-only sources and historical reopening","theory283-corpus.md"],["Independent main mathematical admission","theory283-main-integration.md"],["Selective reusable Lean kernels","theory283-formal.md"],["Fixed three-question source adjudication","theory283-search.md"],["Supplied exact pole geometry","theory283-native.md"],["Actual supplied probes and feedback","theory283-search.md"],["Conditioned halo and unchanged global gates","theory283-conditioned-halo.md"],["Grouped policy and readiness","theory283-policy.md"],["Append-only typed atlas and grammar","theory283-main-integration.md"],["Guarded numerical coordinates","theory283-main-integration.md"],["Current endpoint and manual validation","theory283-current-validation.md"],["Synthesis and successor","theory283.md"]]
SCHEMAS=[["SameChowBoundarySection",["ActualAffineCyclePair","NondegenerateCompactPairing","SameCycleProjectiveClosures","OrdinaryChowLocalization"],"RankTwoChowQuotientSection","hodge"],["ProjectedProjectiveSection",["EquivariantLogResolution","NativeAlgebraicCycleLifts","RationalProjector"],"TateSectionWithInfinityKernel","hodge"],["NaiveModulusObstruction",["PositiveDimensionalCycle","ProjectiveCompletion","AffineComplement","DegreeZeroModulusCondition"],"EmptyNaiveModulusGeneratorSpace","hodge"],["CanonicalNativeCommutator",["ActualNativeBimoduleExtension","ScalarDifferenceSubmodule"],"CanonicalPartialNativeLift","solid"],["FramedTraceSpectralMeasure",["BoundedSelfadjointMatrixOperator","NamedMatrixUnits","FiniteTracialConditionalExpectation"],"FramedMatrixSpectralMeasure","spectral"],["NoncommutingHeatMellin",["FreeGroupUnitaryCoupling","UniformGapProof","NormalizedMatrixTrace"],"MomentSensitiveHeatMellinReceiver","spectral"],["AllHelperPaidTransport",["LiteralUnimodularSource","WitnessedBasisChange","UniqueOccurrenceHelper","PaidNativeReplay"],"FiniteNativeProducerFamily","AC"],["AllNACCertificate",["NonnegativeIntegerParameter","ExactLiteralFourteenMoveReceiver"],"QuadraticWorkNativePathFamily","AC"],["TwoParameterOpposedPinch",["OrderedGammaOccurrences","FixedContourContinuation","NamedLogBranch"],"MeromorphicGermWithDirectionalCancellation","mellin"],["ScopedSourceFeedback",["FrozenReceiverQuestion","PinnedReservedSource","ReceiverLocalAdjudication"],"GuardedMechanismFeedback","search"],["UnitPoleSeparationExact",["UnitPoleSeparationInput"],"UnitPoleSeparationCertificate","native"],["NativeScalarNormalizer",["ActualNativeBimoduleExtension","TranscendentalScalar","NativeUnitNormalizingScalarField"],"ScalarUnitConclusion","solid"]]
SCOPED_GUARDS={"SameChowBoundarySection":["same X and cycle K; characteristic zero log resolution unchanged over X","ordinary Chow only; full boundary image retained; rational rank two"],"ProjectedProjectiveSection":["finite equivariant resolution and inherited e; selected algebraic lifts restrict to basis of SAME A, e fixes affine cohomology not Chow","I_e uncomputed; no Chow eigenrelation or full-projective-target equality"],"NaiveModulusObstruction":["naive global degree-zero modulus complex only","effective Cartier modulus with full boundary support; not motivic hypercohomology"],"CanonicalNativeCommutator":["native Theory282 E, L and Q, ordinary bimodule extension","canonical on J=ker(mu:P tensor_k L -> P); not whole Q, subalgebra or ideal"],"FramedTraceSpectralMeasure":["bounded selfadjoint matrix in M2 of finite tracial von Neumann algebra; actual id tensor tau expectation and fixed matrix units","unitary-covariant frame; not full ambient joint distribution"],"NoncommutingHeatMellin":["F2, L=4-S, unitary U, real c>0; normalized half trace","lower spectral bound not edge asymptotic; no finite Fox-H packet"],"AllHelperPaidTransport":["depth <=4, all unique-occurrence helpers, exact same literal14 receiver","reserve-limited inclusions do not imply success gain; full paid endpoints"],"AllNACCertificate":["S_n=(yxyx^-1y^-1,y^(n+1)xy^-n), n>=0","path 13^n,2,8,3,0,2,5; not shortest-path claim; post-panel theorem"],"TwoParameterOpposedPinch":["Gamma(s)^2 Gamma(a-s) Gamma(b-s) exp(-sL), |a|,|b|<1/4, |Im L|<2pi","opposed multiplicity is not parameter pole order; no native separating contour at collision"],"ScopedSourceFeedback":["one fixed portfolio and no reselection","known partial reuse/false contact distinguished; no ranking or blind discovery claim"],"UnitPoleSeparationExact":["literal rational pairs, unit slopes, 1..8 factors, coefficient Q and branch -4..4","vertical strip and opposed collisions only; no convergence or cancellation theorem"],"NativeScalarNormalizer":["tau transcendental over k and native scalar embedding","normalizer of L^x only; no classification of all E units"]}

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,_,_,_ in COMP}|{r for _,_,_,r,_,_ in COMP}
    paths|={MAIN,'theory283-current-config.json','theory283-search-manual-snapshot.md','theory283-search-probes.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    outputs={};works=[]
    for n,(title,p) in enumerate(WORKS,39217):
        ep=f'evidence/Theory283-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory283WorkEvidence-v1','work':n,'title':title,'source':pin(p),
          'main_adjudication':pin(MAIN),'authority':'fine-grained recovery address; not an additional theorem','automatic_promotions':0})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{p}]({p}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate derivations.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    new={c:[] for c in COLS}
    def node(slug,title,p,**kw):
        rid='t283-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory283',
          'carrier':p,'receiver':title,'evidence':pin(p),'status':'main-adjudicated scoped record',
          'fiber':{'carrier':p,'grading':'address rank, not chain degree or trace dimension'},
          'semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,p,extra_guards=None):
        new['edges'].append({'id':'t283-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(p),'guards':GUARDS+(extra_guards or []),'automatic_promotions':0})
    center=node('theory','Canonical partial lifts and explicit boundary information',MAIN)
    for slug,title,p,r,lines,debt in COMP:
        rid=node(slug,title,p,scoped_receipt=pin(r),mathematical_lineages=lines);edge(slug,rid,center,p)
        new['proof_routes'].append({'id':'T283-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':p,'receiver':title,'evidence':pin(p),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T283-RESIDUAL-'+slug,'carrier':rid,'observer':'named receiver-local residual',
          'kernel':debt,'zero_means':'named native obligation actually proved','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,p in json.loads(r'''[["t282-hodge","t283-hodge","projective-same-cycle-boundary-quotient","theory283-hodge.md"],["t282-solid","t283-solid","canonical-commutator-partial-lift","theory283-solid.md"],["t282-spectral","t283-spectral","noncommuting-framed-measure","theory283-spectral.md"],["t282-AC","t283-AC","all-helper-paid-family","theory283-ac-proof.md"],["t282-mellin","t283-mellin","two-parameter-pinch","theory283-mellin.md"],["t283-spectral","t283-mellin","shared-Mellin-interface-with-retained-finite-packet-gap","theory283-spectral.md"],["t283-native","t283-mellin","pole-geometry-does-not-determine-parameter-order","theory283-mellin.md"],["t282-search","t283-search","fixed-source-to-supplied-mechanism","theory283-search.md"]]'''):
        extra=['No finite gamma-ratio packet for the free matrix heat law; no identification with the separate opposed-pole germ.'] if slug=='shared-Mellin-interface-with-retained-finite-packet-gap' else []
        edge(slug,a,b,p,extra)
    for slug,inc,p in [('canonical-scalar-choice',['solid','formal'],'theory283-solid.md'),
      ('paid-path-family',['AC','policy'],'theory283-ac-family.md'),
      ('projective-modulus',['hodge','corpus','halo'],MAIN),
      ('opposed-cancellation',['mellin','native','formal'],'theory283-mellin.md')]:
        new['higher_cells'].append({'id':'t283-cell-'+slug,'rank':2,'incidence':['t283-e-'+s for s in inc],
          'evidence':pin(p),'guards':GUARDS,'status':'guarded evidence diagram; not cross-receiver equality or a claimed commuting square'})
    comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    grammar=[]
    for name,ins,out,target in SCHEMAS:
        p=comp[target][0];exe=name=='UnitPoleSeparationExact'
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory283['+name+']','arity':len(ins),
          'input_sorts':ins,'output_sort':out,'guards':GUARDS+SCOPED_GUARDS[name],'status':'reviewed supplied instance' if exe else ('reviewed procedural schema' if name=='ScopedSourceFeedback' else 'main-reviewed mathematical schema'),
          'semantic_executable':exe,'executor':'unit-pole-separation-exact' if exe else None,'evidence':p,'receipt':pin(p),
          'native_binding':'explicit literal bounded input only; no source casting','automatic_promotions':0})
    specs=json.loads(r'''[["hodge-boundary",[2,4,4,3],["rational curves","genus-three curves","Y singular points","genus of each C"],"hodge","ReducedProjectiveBoundaryProfile",{"coefficient":"Q","carrier":"same reduced Kbar0 in weighted Y","scheme_multiplicities":false,"full_boundary_kernel":false}],["free-third-moments",["58949/2","58547/2","58535/2"],["U=1","U=x","U=x^m, m>=2"],"spectral","NoncommutingMatrixMoment",{"coefficient":"Q","group":"F2","c":1,"moment":3,"normalization":"half matrix trace","equal_values_not_full_spectral_equality":true}],["frame-off-diagonal",[4,-1,0],["U=1","U=x","U=x^m,m>=2"],"spectral","FramedFirstMomentOffDiagonal",{"coefficient":"Z","c":1,"frame":"ordered e12","sign_flip_changes_frame_observer":true}],["AC-calls",[1996,8732,8848,464,532,500],["wide depth2","wide depth4","wide allhelper","tight depth2","tight depth4","tight allhelper"],"AC","FrozenProducerPaidCalls",{"coefficient":"Z","cases":48,"success_gain":false,"budget_per_case_arm":4096}],["AC-successes",[11,11,11,7,7,7],["wide depth2","wide depth4","wide allhelper","tight depth2","tight depth4","tight allhelper"],"AC","FrozenProducerSuccessCounts",{"coefficient":"Z","cases":48,"not_general_reachability":true}],["AC-family",[8,11,48],["native atoms","peak length","cumulative length"],"AC","LiteralACFamilyResource",{"coefficient":"Z","n":2,"formula":["n+6","2n+7","n^2+8n+28"],"not_global_optimality":true}],["mellin-direction",[3,2,0],["generic blowup order","anti-diagonal L nonzero order","anti-diagonal L=0 value"],"mellin","DirectionalMeromorphicPinchProfile",{"coefficient":"Z","third_entry":"identically zero value, not generic pole order","native_contour_at_pinch":false}],["unit-poles",[1,4],["opposed collision positions","total occurrence multiplicity at zero"],"native","ExactOpposedPoleGeometry",{"coefficient":"Q","left":[0,0,0],"right":[0],"contour":"1/10","strict_vertical_separator":false,"parameter_pole_order_not_inferred":true}]]''')
    coords=[]
    for slug,values,labels,target,kind,scope in specs:
        p,r=comp[target];shape=[len(values)]
        typed={'carrier':'Theory283/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope}
        row={'schema':'Theory283Coordinate-v1','id':'coord-t283-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named guarded quantities, not value-only equivalence','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity or symbolic formula','provenance':{**pin(r),'argument':pin(p),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,r,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t283-'+target,r)
    pc=read(PARENT['coordinates']);cp='theory283-coordinate-delta.jsonl';raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory283CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory283/grammar.jsonl';raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']};assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory283-native-extension/v1',parent=PARENT['atlas'],work=39216+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory283/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory283_live_search_current.py',
        'immutable_configuration':pin('theory283-current-config.json'),'manual_snapshot':pin('theory283-search-manual-snapshot.md'),
        'native_objects':pin('theory269-native-objects.json'),'reading_contracts':pin('theory273-reading-library-v1.json'),
        'default_review_registry':CURRENT['registry'],'supplied_native_rules':86,'supplied_native_interfaces':92,
        'literal_catalogue_objects':54,'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39217,'last':39216+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory283-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory283-corpus.json'),'authority':'selected source scope, not whole-paper certification'})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory283/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),
      'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory283-publication.json']=json_data({'schema':'Theory283Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'new_counts':overlay['new_counts'],'work_count':len(WORKS),'coordinate_count':cm['target_count']},flush=True)

if __name__=='__main__':build()

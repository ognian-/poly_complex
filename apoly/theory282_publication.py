"""Main-only append-only publication after independent receiver reviews."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory281_live_search_current import CURRENT as PARENT
from theory282_live_search_current import CURRENT

MAIN='theory282-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'retain coefficient, carrier, domain, action, orientation, grading and native realization',
 'source similarity and matching sorts do not bind records to native inputs',
 'finite checks, written proofs, source authority and formal kernels remain distinct']
COMP=[["hodge","Actual oriented compact-cycle intersection","theory282-hodge.md","theory282-hodge-review.json",["Hodge","fold","Work2"],"Exact scope subject to admitted local intersection proof; projective and full Chow transport remain."],["solid","Native nonscalar maps and maximal commutative scalar field","theory282-solid.md","theory282-solid-review.json",["condensed","factorization","p-adic"],"Composition law, canonical nonscalar lifts, units and geometric realization remain."],["spectral","Nonamenable matrix trace and addressed spectral fold","theory282-spectral.md","theory282-spectral-review.json",["discrete-Lie","spectral","RDIC","Fox-H","fold"],"General matrix determinant approximation, building realization and finite Fox-H packet remain."],["AC","Certified resource bounds and paid Pareto pruning","theory282-ac-proof.md","theory282-ac-review.json",["Andrews-Curtis","automata","Work2"],"No success-rate improvement or new schedule family; difficult AC cases remain."],["mellin","Actual opposed-pole pinch and residue continuation","theory282-mellin.md","theory282-mellin-review.json",["Fox-H","EML","factorization","fold"],"No native separating contour at pinch; global continuation and general collision classification remain."],["corpus","Scoped source mechanisms and historical reopening","theory282-corpus.md","theory282-corpus.json",["literature"],"Source matching alone gives no transported theorem."],["search","Receiver-scoped reading and actual pole-registry feedback","theory282-search.md","theory282-search-review.json",["reflection","mechanism-search"],"No ranking improvement or atlas-record-to-port binding."],["native","Supplied exact free-group matrix moments","theory282-native.md","theory282-native-review.json",["spectral","search"],"Bounded literal family; no analytic-limit execution."],["formal","Reusable resource matrix and residue kernels","theory282-formal.md","theory282-formal.json",["formalization"],"Deep analytic and geometric results remain independently reviewed written mathematics."],["halo","Fresh blind and conditioned four-client halo","theory282-conditioned-halo.md","theory282-conditioned-halo.json",["benchmarks"],"Standing fifteen global obligations remain open."],["policy","Grouped trajectories and readiness","theory282-policy.md","theory282-policy.json",["trajectory-policy"],"No trained-policy or independent holdout gain."]]
WORKS=[["Pinned successor and inherited obligations","theory282-plan.md"],["Fresh blind four-client baseline","theory282-blind-halo.md"],["Actual compact chamber perturbation","theory282-hodge.md"],["Local corner and endpoint accounting","theory282-hodge.md"],["Same-cycle intersection and retained geometric debt","theory282-hodge.md"],["Guarded native dual models","theory282-solid.md"],["Prequotient scalar mapping algebra","theory282-solid.md"],["Actual relative dual and counit extension","theory282-solid.md"],["Maximal commutative field and nonscalar maps","theory282-solid.md"],["Finite separability and the actual relative end algebra","theory282-solid.md"],["Free-group matrix boundary and trace law","theory282-spectral.md"],["Determinant and finite graph identities","theory282-spectral.md"],["Gapped heat and entire spectral zeta","theory282-spectral.md"],["Addressed slots beyond scalar spectral measure","theory282-spectral.md"],["Guarded finite-cover convergence","theory282-spectral.md"],["Sound abstract native word resources","theory282-ac-proof.md"],["Certified dominance and cap pruning","theory282-ac-proof.md"],["Frozen unimodular panel and paid savings","theory282-ac.md"],["Actual opposed-pole pinch","theory282-mellin.md"],["Confluent parameter poles and principal part","theory282-mellin.md"],["Alternate contour proof and inhomogeneous residual","theory282-mellin.md"],["Independent main admission","theory282-main-integration.md"],["Read-only source and surprise intake","theory282-corpus.md"],["Selective reusable Lean kernels","theory282-formal.md"],["Matched scoped search and fixed source review","theory282-search.md"],["Actual pole-registry and supplied native feedback","theory282-native.md"],["Conditioned halo and unchanged hard gates","theory282-conditioned-halo.md"],["Grouped policy readiness","theory282-policy.md"],["Append-only publication","theory282-main-integration.md"],["Current endpoint and manual validation","theory282-native.md"],["Synthesis and successor","theory282.md"]]
SCHEMAS=[["ActualCornerIntersection",["SameNormalizedAlgebraicCycle","ClosedCompactChamberCycle","GlobalTransversePerturbation","OrientedLocalIntersectionCertificate"],"ActualSameCycleTrace","hodge"],["NativeRelativeDual",["GuardedSyntheticDuality","ActualCellularCounit","CompactNativeMappingSource"],"NativeEndBimoduleExtension","solid"],["NativeCentralizer",["NativeEndBimoduleExtension","TranscendentalScalar","FiniteSeparableCoefficientAction"],"MaximalCommutativeNativeField","solid"],["FreeMatrixHeatMellin",["ActualFreeGroupMatrixBoundary","CanonicalPositiveMatrixTrace","ProvedSpectralGap"],"EntireZetaHeatMellinReceiver","spectral"],["AddressedSpectralFold",["ActualMatrixOperator","NamedCornerProjections","ScalarSpectralObserver"],"RetainedCornerTraceResidual","spectral"],["CertifiedPaidPruning",["LiteralNativePathFamily","SoundResourceLowerBounds","PaidVerifiedArchive"],"BoundedParetoPreservingPruning","AC"],["OpposedPolePinch",["OrderedGammaOccurrences","OpposedPoleCollision","ActualFixedContourContinuation"],"MeromorphicPinchPrincipalPart","mellin"],["PoleSideSeparation",["RationalSlopePolePacket","NamedLogBranch","AddressedPoleSides"],"ExactPoleSideSeparationFeedback","search"],["ScopedReadingRoles",["FrozenSourceQuestion","ReceiverScopedRoleAnnotations","MatchedBoundedPortfolio"],"RoleScopedReadingFeedback","search"],["FreeMatrixTraceExact",["FreeMatrixTraceInput"],"FreeMatrixTraceCertificate","native"]]

SCOPED_GUARDS={"ActualCornerIntersection":["same actual affine X,K+ and compact integral Gamma; projector e retained","global homology-preserving perturbation, all endpoints and normalization sheets required","not projective Hodge or arbitrary Chow-class identification"],"NativeRelativeDual":["actual B,E,U,V,W,Q and source-scoped synthetic duality on bounded projective complexes","compactness justifies mapping through target localization; source and target actions distinct","exact bimodule extension not a multiplication presentation"],"NativeCentralizer":["tau transcendental over K0, not arbitrary algebraic scalar","actual quadratic F-linear separability retract","nonscalar lift exists in specified fiber; no canonical formula or H action"],"FreeMatrixHeatMellin":["F2, L=4-S, Bc=[[L,c],[0,L]], real c>0","normalized half matrix trace; gapped positive operator","no supplied general finite gamma-ratio representation or general determinant approximation"],"AddressedSpectralFold":["same fixed two-slot module and named projections","unitary conjugacy preserved as unlabelled; only addressed distinction claimed"],"CertifiedPaidPruning":["same literal fourteen-move receiver and paid full replays","strict dominance by verified same-source certificate only","finite-family preservation requires no insufficient-reserve skips; no global CPU or success gain"],"OpposedPolePinch":["Gamma(s)^3 Gamma(a-s) exp(-sL), abs(a)<1/4","abs(Im L)<2pi, actual upward fixed-contour continuation","renormalized value not native separating contour at a=0"],"PoleSideSeparation":["actual rational-slope occurrence registry and separation inequalities","integrand collision multiplicity not parameter pole order","local four-packet feedback only"],"ScopedReadingRoles":["three frozen questions, source-scoped annotation library, no ranking gain","unknown roles retained; no record-to-port binding"],"FreeMatrixTraceExact":["integer c=1..4, moment_order=0..4, coefficient Z","no booleans/extras, exact bounded moment only"]}

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,_,_,_ in COMP}|{r for _,_,_,r,_,_ in COMP}
    paths|={MAIN,'theory282-current-config.json','theory282-search-manual-snapshot.md','theory282-search-probes.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    outputs={};works=[]
    for n,(title,p) in enumerate(WORKS,39186):
        ep=f'evidence/Theory282-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory282WorkEvidence-v1','work':n,'title':title,'source':pin(p),
          'main_adjudication':pin(MAIN),'authority':'fine-grained recovery address; not an additional theorem','automatic_promotions':0})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{p}]({p}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate derivations.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    new={c:[] for c in COLS}
    def node(slug,title,p,**kw):
        rid='t282-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory282',
          'carrier':p,'receiver':title,'evidence':pin(p),'status':'main-adjudicated scoped record',
          'fiber':{'carrier':p,'grading':'address rank, not chain degree or trace dimension'},
          'semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,p,extra_guards=None):
        new['edges'].append({'id':'t282-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(p),'guards':GUARDS+(extra_guards or []),'automatic_promotions':0})
    center=node('theory','Native endomorphisms, oriented intersections and addressed spectral shape',MAIN)
    for slug,title,p,r,lines,debt in COMP:
        rid=node(slug,title,p,scoped_receipt=pin(r),mathematical_lineages=lines);edge(slug,rid,center,p)
        new['proof_routes'].append({'id':'T282-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':p,'receiver':title,'evidence':pin(p),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T282-RESIDUAL-'+slug,'carrier':rid,'observer':'named receiver-local residual',
          'kernel':debt,'zero_means':'named native obligation actually proved','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,p in json.loads(r'''[["t281-hodge","t282-hodge","actual-local-intersections","theory282-hodge.md"],["t281-solid","t282-solid","native-relative-dual-and-centralizer","theory282-solid.md"],["t281-spectral","t282-spectral","actual-free-group-matrix-receiver","theory282-spectral.md"],["t281-AC","t282-AC","certified-paid-pruning","theory282-ac-proof.md"],["t281-mellin","t282-mellin","opposed-pole-pinching","theory282-mellin.md"],["t282-spectral","t282-mellin","shared-Mellin-interface-with-retained-finite-packet-gap","theory282-spectral.md"],["t282-native","t282-spectral","supplied-exact-free-moment","theory282-native.md"],["t281-search","t282-search","scoped-source-kind-reading","theory282-search.md"]]'''):
        extra=['No finite gamma-ratio packet for the free matrix heat law; no identification with the separate opposed-pole germ.'] if slug=='shared-Mellin-interface-with-retained-finite-packet-gap' else []
        edge(slug,a,b,p,extra)
    for slug,inc,p in [('component-residual',['spectral','native','formal'],'theory282-spectral.md'),
      ('paid-coordinates',['AC','formal'],'theory282-ac-proof.md'),
      ('actual-cycle-source',['hodge','corpus','halo'],MAIN),
      ('confluent-extension',['mellin','formal'],'theory282-mellin.md')]:
        new['higher_cells'].append({'id':'t282-cell-'+slug,'rank':2,'incidence':['t282-e-'+s for s in inc],
          'evidence':pin(p),'guards':GUARDS,'status':'guarded relation diagram, not cross-receiver equality'})
    comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    grammar=[]
    for name,ins,out,target in SCHEMAS:
        p=comp[target][0];exe=name=='FreeMatrixTraceExact'
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory282['+name+']','arity':len(ins),
          'input_sorts':ins,'output_sort':out,'guards':GUARDS+SCOPED_GUARDS[name],'status':'reviewed supplied instance' if exe else 'main-reviewed mathematical schema',
          'semantic_executable':exe,'executor':'free-matrix-trace-exact' if exe else None,'evidence':p,'receipt':pin(p),
          'native_binding':'explicit literal bounded input only; no source casting','automatic_promotions':0})
    specs=[["free-invariants",["0","729/64"],["kernel mass","normalized determinant"],"spectral","NativeFreeMatrixInvariantPair",{"coefficient":"R","group":"F2","c":"real>0","not_group_betti":True}],["free-corners",[20,24],["slot1 before swap","slot1 after swap"],"spectral","AddressedCornerTrace",{"coefficient":"Z","c":2,"scalar_spectral_law":"identical"}],["free-moments",["41/2",22,"49/2"],["first moment c1","first moment c2","first moment c3"],"spectral","MatrixParameterTraceMoment",{"coefficient":"Q","group":"F2","moment":1}],["AC-pruning",[14750,4036,5546,542],["wide baseline calls","wide pruned calls","tight baseline calls","tight pruned calls"],"AC","ProspectivePaidPruningOutcome",{"coefficient":"Z","prospective_cases":48,"success_rate_gain":False}],["pinch",[3,1,4],["triple parameter pole order","erased parameter pole order","pinched integrand multiplicity"],"mellin","GuardedPinchMultiplicity",{"coefficient":"Z","parameter":"a=0","integrand":"Gamma(s)^3 Gamma(a-s)"}],["native-free-matrix",[836],["second normalized moment"],"native","FreeMatrixExactFingerprint",{"coefficient":"Z","c":2,"moment_order":2}]]
    specs.append(["hodge-intersection",[-1,-1,2],["K pairing with Gamma0","K pairing with Gamma1","two-cycle pairing determinant"],"hodge","OrientedAffineCyclePairing",{"coefficient":"Q","k":"1+i","carrier":"same actual affine X, K, normalization nu and projector e","orientation":"printed closed chamber dB dD dQ dH and complex local cycle orientation","raw_pairings_integral":True,"rational_span_only":True,"integral_saturation_established":False,"projective_transport_established":False}])
    coords=[]
    for slug,values,labels,target,kind,scope in specs:
        p,r=comp[target];shape=[len(values)]
        typed={'carrier':'Theory282/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope}
        row={'schema':'Theory282Coordinate-v1','id':'coord-t282-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named guarded quantities, not value-only equivalence','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity or symbolic formula','provenance':{**pin(r),'argument':pin(p),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,r,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t282-'+target,r)
    pc=read(PARENT['coordinates']);cp='theory282-coordinate-delta.jsonl';raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory282CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory282/grammar.jsonl';raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']};assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory282-native-extension/v1',parent=PARENT['atlas'],work=39185+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory282/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory282_live_search_current.py',
        'immutable_configuration':pin('theory282-current-config.json'),'manual_snapshot':pin('theory282-search-manual-snapshot.md'),
        'native_objects':pin('theory269-native-objects.json'),'reading_contracts':pin('theory273-reading-library-v1.json'),
        'default_review_registry':CURRENT['registry'],'supplied_native_rules':85,'supplied_native_interfaces':91,
        'literal_catalogue_objects':54,'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39186,'last':39185+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory282-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory282-corpus.json'),'authority':'selected source scope, not whole-paper certification'})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory282/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),
      'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory282-publication.json']=json_data({'schema':'Theory282Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'new_counts':overlay['new_counts'],'work_count':len(WORKS),'coordinate_count':cm['target_count']},flush=True)

if __name__=='__main__':build()

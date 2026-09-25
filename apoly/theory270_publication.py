"""Main-adjudicated append-only atlas, grammar, coordinates and work recovery."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory269_live_search import CURRENT as PARENT
from theory270_live_search import CURRENT
from theory270_search import RULES

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory270-main-integration.md'
GUARDS=['automatic_promotions=0; main receiver-local admission',
 'source visibility and historical authority do not bind actual mathematical inputs',
 'retain carrier, coefficients, degree, domain, branch, orientation, variance and realization',
 'bounded refusal is not nonexistence; retain controls and alternative arguments']
COMPONENTS=[
  [
    "hodge",
    "Actual named odd octic coarse boundary cancellation",
    "theory270-hodge.md",
    "theory270-hodge-v2.json",
    "This named cycle has zero coarse push; no general Hodge solution."
  ],
  [
    "support",
    "Nonzero exceptional-support class on the smooth octic model",
    "theory270-hodge.md",
    "theory270-hodge-independent-review.json",
    "Enumerate an exceptional representative and its compatible motivic total cocycle."
  ],
  [
    "ordinary",
    "Product exchange for unrestricted ordinary derived inputs",
    "theory270-solid.md",
    "theory270-solid.json",
    "No all-solid tensor amplitude or completion-is-smashing theorem."
  ],
  [
    "envelope",
    "Uniform finite solid-envelope closure and actual tower bonds",
    "theory270-solid.md",
    "theory270-solid-independent-review.json",
    "Outside supplied uniform finite envelopes: construct defect or broaden theorem; growing presentation depth alone is inconclusive."
  ],
  [
    "AC",
    "Literal-target stabilizer quotient with native continuation transport",
    "theory270-ac.md",
    "theory270-ac.json",
    "Fresh savings modest; no wall-clock gain or general AC solution."
  ],
  [
    "formal",
    "Equivariant-image annihilation and exact fixedness guard",
    "env-lean/EnvLean/Theory270Core.lean",
    "theory270-lean.json",
    "Formal additive/linear kernel, not formal Chow objects or geometric hypotheses."
  ],
  [
    "mellin",
    "Actual shared triple-Gamma family and contour-transfer residual",
    "theory270-mellin.md",
    "theory270-search.json",
    "Only the supplied family; arbitrary atlas common-family coinputs remain."
  ],
  [
    "native",
    "Three guarded supplied-input constructors",
    "theory270-search.md",
    "theory270-search.json",
    "Finite receivers, no generic record-to-object cast."
  ],
  [
    "lazy",
    "Lazy pinned native planning and explicit source materialization",
    "theory270-search.md",
    "theory270-search-performance.json",
    "Lifecycle saving is not better retrieval or lower query memory."
  ],
  [
    "retrieval",
    "Independent receiver questions and source-local adjudication",
    "theory270-retrieval-review.md",
    "theory270-retrieval-independent-review.json",
    "Recent exact anchors missed; ranker remains lexical, bounded displayed set only."
  ],
  [
    "corpus",
    "Fresh exact-source reading and orthogonal mathematical challenge",
    "theory270-hodge-source-review.md",
    "theory270-corpus.json",
    "Sources supply foundations, local proof remains separately admitted."
  ],
  [
    "policy",
    "Canonical action trajectories with a closed learning gate",
    "theory270-policy.md",
    "theory270-policy.json",
    "No independent temporal/whole-lineage holdout or learned improvement."
  ],
  [
    "halo",
    "Fresh blind four-client tests and conditioned no-change gates",
    "theory270-conditioned-halo.md",
    "theory270-conditioned-halo.json",
    "All fifteen hard benchmark gates remain open."
  ]
]
WORKS=[
  [
    "Baseline and image-survival frontier",
    "theory270-plan.md"
  ],
  [
    "Fresh blind four-client sentinel",
    "theory270-blind-halo.md"
  ],
  [
    "Exact elevator source and dimensional guard",
    "theory270-hodge-source-review.md"
  ],
  [
    "Finite-flat graph closure and degree accounting",
    "theory270-hodge.md"
  ],
  [
    "Literal coarse odd-boundary cancellation",
    "theory270-hodge-v2.json"
  ],
  [
    "Actual join and common-open zero image",
    "theory270-hodge.md"
  ],
  [
    "Nonzero exceptional-support class",
    "theory270-hodge.md"
  ],
  [
    "Independent geometric source and cycle reconstruction",
    "theory270-hodge-independent-review.md"
  ],
  [
    "Ordinary module global-dimension kernel",
    "theory270-solid.md"
  ],
  [
    "Degreewise finite-overlap exchange",
    "theory270-solid.md"
  ],
  [
    "Unbounded ordinary two-step projective resolution",
    "theory270-solid.md"
  ],
  [
    "Uniform finite solid envelope and nested limits",
    "theory270-solid.md"
  ],
  [
    "Nonformal Koszul and completion controls",
    "theory270-solid.json"
  ],
  [
    "Independent ordinary-input exchange review",
    "theory270-solid-independent-review.md"
  ],
  [
    "Generic equivariant-image Lean kernel",
    "theory270-lean.md"
  ],
  [
    "Target-fixed AC involution and nonfree orbits",
    "theory270-ac.md"
  ],
  [
    "Continuation dominance under fixed resource caps",
    "theory270-ac.md"
  ],
  [
    "Frozen fresh AC deck and instrumented comparison",
    "theory270-ac.json"
  ],
  [
    "Independent native path-tree and sibling verification",
    "theory270-ac-independent-review.md"
  ],
  [
    "Main mathematical admission",
    "theory270-mathematical-admission.md"
  ],
  [
    "Actual shared Mellin family and oriented contour transfer",
    "theory270-mellin.md"
  ],
  [
    "Three supplied native constructor interfaces",
    "theory270-search.md"
  ],
  [
    "Guarded native controls and independent rejection review",
    "theory270-search-independent-review.json"
  ],
  [
    "Lazy source lifecycle and measured semantic preservation",
    "theory270-search-performance.json"
  ],
  [
    "Prospectively frozen independent receiver questions",
    "theory270-independent-questions.json"
  ],
  [
    "Main source-card adjudication and missed anchors",
    "theory270-retrieval-review.md"
  ],
  [
    "Independent source-local retrieval review",
    "theory270-retrieval-independent-review.md"
  ],
  [
    "Maintained search operator and frozen configuration",
    "theory270-search-manual-snapshot.md"
  ],
  [
    "Read-only corpus synthesis",
    "theory270-corpus.json"
  ],
  [
    "Canonical trajectories and unchanged learning readiness",
    "theory270-policy.md"
  ],
  [
    "Conditioned halo and unresolved hard gates",
    "theory270-conditioned-halo.md"
  ],
  [
    "Atlas grammar coordinates and successor integration",
    "theory270-main-integration.md"
  ]
]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    # Validate every source before installing any append-only work receipts.
    required={MAIN,'theory270-search-config.json','theory270-search-manual-snapshot.md','theory269-native-objects.json'}
    required.update(p for _,p in WORKS)
    required.update(p for _,_,a,b,_ in COMPONENTS for p in(a,b))
    assert all((ROOT/p).is_file()for p in required),sorted(p for p in required if not(ROOT/p).is_file())
    works=[]
    for n,(title,path) in enumerate(WORKS,38828):
        ep=f'evidence/Theory270-work-{n}-v1.json';wp=f'work-{n}.md'
        install(ep,json_data({'schema':'Theory270WorkEvidence-v1','work':n,'title':title,
          'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
          'authority':'recovery unit inherits source scope, not an additional theorem'}))
        install(wp,(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Pinned evidence]({ep}).\n\n'
          'Preserve receiver guards, authority distinctions and alternate paths.\n').encode())
        works.append({'work':n,**pin(wp),'evidence':pin(ep)})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS};outputs={}
    def node(slug,title,path,**extra):
        rid='t270-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory270',
          'carrier':path,'receiver':title,'evidence':pin(path),
          'fiber':{'carrier':path,'grading':'address rank, not chain or real rank'},
          'status':'main-adjudicated scoped record','automatic_promotions':0,**extra});return rid
    def edge(slug,a,b,path,kind='scoped-component'):
        rid='t270-e-'+slug;new['edges'].append({'id':rid,'source':a,'target':b,'kind':kind,
          'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0});return rid
    center=node('theory','Exceptional image loss, ordinary-input exchange and target-fixed native discovery',MAIN)
    for slug,title,path,receipt,debt in COMPONENTS:
        rid=node(slug,title,path,native_receipt=pin(receipt),semantic_executable=False)
        edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T270-ROUTE-'+slug,'role':'full-argument-or-scoped-review',
          'carrier':path,'receiver':title,'evidence':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T270-RESIDUAL-'+slug,'carrier':rid,'observer':'receiver-local boundary',
          'kernel':debt,'zero_means':'verify missing native data, not observer resemblance','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,name,path in [["t269-endpoints","t270-hodge","actual-named-coarse-boundary","theory270-hodge.md"],["t269-support","t270-support","nonzero-exceptional-class","theory270-hodge.md"],["t270-support","t270-hodge","lossy-proper-contraction","theory270-hodge.md"],["t269-escape","t270-ordinary","remove-ordinary-amplitude-guard","theory270-solid.md"],["t270-ordinary","t270-envelope","uniform-finite-solid-closure","theory270-solid.md"],["t269-orientation","t270-AC","target-fixed-genuine-quotient","theory270-ac.md"],["t270-formal","t270-hodge","conditional-additive-kernel-instance","theory270-lean.md"],["t269-Mellin-family-question","t270-mellin","one-actual-supplied-common-family","theory270-mellin.md"],["t270-mellin","t270-native","guarded-finite-residue-interface","theory270-search.md"],["t270-AC","t270-native","target-fixed-search-interface","theory270-search.md"],["t270-lazy","t270-native","native-without-advisory-index","theory270-search.md"],["t270-retrieval","t270-mellin","source-obligation-manual-construction","theory270-retrieval-review.md"]]:edge(name,a,b,path,name)
    for slug,parts,path in [('lossy-image',['hodge','support','formal'],'theory270-hodge.md'),('unbounded-ordinary',['ordinary','envelope'],'theory270-solid.md'),('actual-coinputs',['mellin','native','retrieval'],'theory270-search.md')]:
        new['higher_cells'].append({'id':'t270-cell-'+slug,'rank':2,'incidence':['t270-e-'+p for p in parts],
          'evidence':pin(path),'guards':GUARDS,'status':'guarded mechanism diagram, not equality or a chain boundary'})
    grammar=[]
    for rule in RULES:
        api={'path':'apoly/theory270_search.py','kind':'native-constructor-rule','rule':rule.name,
          'input_sorts':list(rule.inputs),'output_sort':rule.output,
          'requires':'actual named operands, independent goal and exact checks'}
        rid=node('native-'+rule.name,rule.name,'theory270-search.md',manual_native_api=api,semantic_executable=False)
        edge('native-'+rule.name,rid,'t270-native','theory270-search.md','explicit-native-interface')
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory270['+rule.name+']','arity':len(rule.inputs),
          'input_sorts':list(rule.inputs),'output_sort':rule.output,'guards':GUARDS,
          'status':'guarded native API','semantic_executable':False,'executor':None,'manual_native_api':api,
          'evidence':'theory270-search.md','receipt':pin('theory270-search.json'),'automatic_promotions':0})
    specs=[["coarse",[16,32,0,64],["unsigned_cones","coefficient_sum","odd_residual_terms","finite_flat_degree"],"hodge","AddressedCoarseBoundaryProfile"],["ordinary",[2,-1,1,3],["global_dimension_upper_bound","E_lower_bound","E_upper_bound","max_degree_overlap"],"ordinary","OrdinaryExchangeProofBounds"],["AC-orbits",[865,17,441],["states","fixed_states","orbits"],"AC","FixedCapGoalStabilizerOrbitCount"],["AC-fresh",[16,3,32494,32326,6049,5881],["fresh_inputs","found_each_arm","literal_exhaustive_calls","folded_exhaustive_calls","literal_keys","folded_keys"],"AC","FrozenTargetStabilizerComparison"],["formal",[8],["general_variable_Lean_theorems"],"formal","FormalKernelCount"],["native",[3],["new_supplied_input_receivers"],"native","NativeInterfaceExtensionCount"]]
    scopes={
      'coarse':{'cycle_coefficient':'Q','carrier':'fixed signed octic named odd graph-unit','quantities':'integer cycle-label counts and multiplicities; not CH-group dimensions'},
      'ordinary':{'ring':'Z[t,(1+t)^-1]','coefficient_object':'fixed E=Rlim iota(B/t^n)','inputs':'ordinary derived B-complexes in fixed solid receiver','bounds_not_equalities':True},
      'AC-orbits':{'receiver':'ordinary rank-two freely reduced ordered relators','total_length_cap':4,'action':'simultaneous row and generator swap','target':'literal (x,y)'},
      'AC-fresh':{'receiver':'ordinary rank-two AC','atoms_cap':4,'peak_cap':8,'work_cap':32,'online_quota':None,'mode':'exhaustive finite resource-capped search','panel':'frozen 16 fresh cases','aggregation':'native calls and retained keys summed over the 16 cases'},
      'formal':{'authority':'Lean additive/linear general-variable kernels, not geometric hypotheses'},
      'native':{'authority':'explicit new supplied-input interfaces, not atlas-record bindings'}}
    comp={s:(p,r) for s,_,p,r,_ in COMPONENTS};coords=[]
    for slug,values,labels,target,kind in specs:
        path,receipt=comp[target];typed={'carrier':'Theory270/'+slug,'coefficient':'Z','coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],
          'receiver_scope':scopes[slug]};shape=[len(values)]
        row={'schema':'Theory270Coordinate-v1','id':'coord-t270-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named receiver and exact ordered quantities; no value-only equivalence','exact':True,
          'guards':GUARDS,'authority':'main-adjudicated exact scoped quantity',
          'provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},'automatic_promotions':0,
          'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t270-'+target,receipt,'typed-coordinate-address')
    pc=read(PARENT['coordinates']);cp='theory270-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory270CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory270/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source']in ids and e['target']in ids for e in new['edges'])
    for c in COLS:assert len({r['id']for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay']);overlay.update(
      identifier='Coh_poly/Theory270-fibre-aware-native-discovery/v1',parent=PARENT['atlas'],work=38827+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory270/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory270_live_search.py',
        'immutable_configuration':pin('theory270-search-config.json'),'manual_snapshot':pin('theory270-search-manual-snapshot.md'),
        'implementation_freeze':pin('theory270-search.json'),'native_objects':pin('theory269-native-objects.json'),
        'default_review_registry':CURRENT['registry'],'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':38828,'last':38827+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id']for r in new['residual_signatures']],
      new_counts={c:len(new[c])for c in COLS},global_counts={c:len(old[c])+len(new[c])for c in COLS},
      final_validation={'path':'theory270-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory270-corpus.json'),'authority':'source foundations; local proof separately main-admitted'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
      {'id':'T269-RESIDUAL-endpoints','scope':'Actual named boundary computed; coarse image zero, resolved exceptional class nonzero',
       'remaining':'explicit exceptional representative or different cycle with nonzero coarse image','evidence':'theory270-hodge.md'},
      {'id':'T269-RESIDUAL-support','scope':'Actual common-open value zero with nonzero support kernel class',
       'remaining':'exceptional motivic total cocycle and realization','evidence':'theory270-hodge.md'},
      {'id':'T269-RESIDUAL-escape','scope':'all ordinary derived inputs and uniform finite solid envelopes',
       'remaining':'arbitrary solid stages or exact nonzero outer defect','evidence':'theory270-solid.md'},
      {'id':'T269-RESIDUAL-orientation','scope':'actual target-fixed state compression preserving capped feasibility',
       'remaining':'fresh efficient larger proved stabilizer; no runtime gain claimed','evidence':'theory270-ac.md'},
      {'id':'T269-RESIDUAL-Mellin-family','scope':'one actual triple-Gamma family, contour and nonzero transfer residual',
       'remaining':'general common-family adapters remain input-dependent','evidence':'theory270-mellin.md'}]
    target={**overlay,**{c:old[c]+new[c]for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n'for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory270/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory270-publication.json']=json_data({'schema':'Theory270Publication-v1','parent':{k:pin(v)for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists()or(ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'grammar':len(grammar),'coordinates':len(coords),'new':overlay['new_counts']})

if __name__=='__main__':build()

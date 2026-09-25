"""Main-adjudicated append-only atlas, grammar, coordinates and work recovery."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory268_live_search import CURRENT as PARENT
from theory269_live_search import CURRENT
from theory269_search import RULES

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory269-main-integration.md'
GUARDS=['automatic_promotions=0; main receiver-local admission',
 'source visibility and historical authority do not bind actual mathematical inputs',
 'retain carrier, coefficients, degree, domain, branch, orientation, variance and realization',
 'bounded refusal is not nonexistence; retain controls and alternative arguments']
COMPONENTS=[
  [
    "endpoints",
    "Global endpoint completion on the fixed ramified octic",
    "theory269-hodge.md",
    "theory269-hodge.json",
    "Joined boundary and actual common-open survival remain."
  ],
  [
    "support",
    "Integral exceptional-support Chow quotient",
    "theory269-hodge.md",
    "theory269-hodge-independent-review.json",
    "No named joined boundary or nonzero coarse class has been computed."
  ],
  [
    "Roos",
    "All-object shift criterion for outer exchange",
    "theory269-solid.md",
    "theory269-solid-independent-review.json",
    "Nonzero product defect alone does not imply nonzero outer defect."
  ],
  [
    "escape",
    "Two-sided lower-escape and upper-unbounded exchange",
    "theory269-solid.md",
    "theory269-solid.json",
    "Guard on both input and tensor output; no unrestricted tensor theorem."
  ],
  [
    "nilpotent",
    "Growing nilpotent stage defects with nonzero limit",
    "theory269-solid.md",
    "theory269-solid.json",
    "Persistent block separates outer exchange from completion; no nonzero outer O constructed."
  ],
  [
    "orientation",
    "Orientation-faithful capped AC feasibility",
    "theory269-ac.md",
    "theory269-ac-independent-review.json",
    "No literal-state compression, optimality, fresh-panel gain or general AC result."
  ],
  [
    "formal",
    "Noncommutative nilpotent geometric inverse",
    "env-lean/EnvLean/Theory269Core.lean",
    "theory269-lean.json",
    "Kernel checked; not formal solid categories or infinite products."
  ],
  [
    "native",
    "Three guarded actual constructors",
    "theory269-search.md",
    "theory269-search.json",
    "Actual supplied inputs and independent goals; no record-to-payload casting."
  ],
  [
    "interfaces",
    "Output-sort and supplied-coinput interface discovery",
    "theory269-search.md",
    "theory269-search-independent-review.json",
    "Sort-bound requests do not establish payload guards or mathematical applicability."
  ],
  [
    "manual",
    "Maintained seven-command search operator",
    "theory269-search-manual-snapshot.md",
    "theory269-search-config.json",
    "Versioned snapshots, not a permanently frozen operator taxonomy."
  ],
  [
    "retrieval",
    "Receiver polarity and obligation source proposals",
    "theory269-retrieval-review.md",
    "theory269-retrieval-independent-review.json",
    "Small explicitly annotated slice, no full-atlas semantic classifier or native bindings."
  ],
  [
    "corpus",
    "Read-only source foundations and orthogonal review",
    "theory269-hodge-source-review.md",
    "theory269-corpus.json",
    "Source hypotheses remain separate from local constructed theorems."
  ],
  [
    "policy",
    "Canonical three-family trajectories and closed learning gate",
    "theory269-policy.md",
    "theory269-policy.json",
    "No independent temporal/whole-lineage holdout, learned performance or training."
  ],
  [
    "halo",
    "Fresh blind and conditioned four-client halo",
    "theory269-conditioned-halo.md",
    "theory269-conditioned-halo.json",
    "All fifteen hard benchmark gates remain open."
  ]
]
WORKS=[
  [
    "Baseline and fibre-aware frontier",
    "theory269-plan.md"
  ],
  [
    "Fresh blind four-client sentinel",
    "theory269-blind-halo.md"
  ],
  [
    "Semistable source and exact receiver hypotheses",
    "theory269-hodge-source-review.md"
  ],
  [
    "First weighted endpoint modification",
    "theory269-hodge.md"
  ],
  [
    "Retained original central parameter",
    "theory269-hodge.json"
  ],
  [
    "Global weighted-ideal and projective fan gluing",
    "theory269-hodge.md"
  ],
  [
    "Actual exceptional-support Chow quotient",
    "theory269-hodge.md"
  ],
  [
    "Independent endpoint and support review",
    "theory269-hodge-independent-review.md"
  ],
  [
    "Solid complete t-structure source guards",
    "theory269-solid-source-review.md"
  ],
  [
    "All-object Roos shift criterion",
    "theory269-solid.md"
  ],
  [
    "Two-sided lower-escape product theorem",
    "theory269-solid.md"
  ],
  [
    "Positive-shift upper-unbounded comparison",
    "theory269-solid.md"
  ],
  [
    "Growing nilpotent defect tower",
    "theory269-solid.md"
  ],
  [
    "Persistent-block separation of alpha and theta",
    "theory269-solid.json"
  ],
  [
    "Independent solid object-level reconstruction",
    "theory269-solid-independent-review.md"
  ],
  [
    "Noncommutative Lean inverse kernel",
    "env-lean/EnvLean/Theory269Core.lean"
  ],
  [
    "Orientation-faithful state encoding",
    "theory269-ac.md"
  ],
  [
    "Continuation-safe capped dominance",
    "theory269-ac.md"
  ],
  [
    "Frozen new AC reservoir and comparisons",
    "theory269-ac-freeze.json"
  ],
  [
    "Independent literal path-tree reconstruction",
    "theory269-ac-independent-review.md"
  ],
  [
    "Main mathematical admission",
    "theory269-mathematical-admission.md"
  ],
  [
    "Three actual native constructor interfaces",
    "theory269-search.md"
  ],
  [
    "Output-sort and coinput request discovery",
    "theory269-search.md"
  ],
  [
    "Frozen native control and feedback deck",
    "theory269-search.json"
  ],
  [
    "Independent interface and malformed-payload attacks",
    "theory269-search-independent-review.md"
  ],
  [
    "Maintained seven-command manual snapshot",
    "theory269-search-manual-snapshot.md"
  ],
  [
    "Receiver polarity and obligation annotation",
    "theory269-retrieval.md"
  ],
  [
    "Main source-proposal adjudication",
    "theory269-retrieval-review.md"
  ],
  [
    "Independent retrieval authority review",
    "theory269-retrieval-independent-review.md"
  ],
  [
    "Read-only corpus synthesis",
    "theory269-corpus.json"
  ],
  [
    "Verifier-constrained canonical trajectories",
    "theory269-policy.md"
  ],
  [
    "Conditioned halo and unchanged hard gates",
    "theory269-conditioned-halo.md"
  ],
  [
    "Atlas grammar coordinates main integration",
    "theory269-main-integration.md"
  ]
]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    works=[]
    for n,(title,path) in enumerate(WORKS,38795):
        ep=f'evidence/Theory269-work-{n}-v1.json';wp=f'work-{n}.md'
        install(ep,json_data({'schema':'Theory269WorkEvidence-v1','work':n,'title':title,
          'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
          'authority':'recovery unit inherits source scope, not an additional theorem'}))
        install(wp,(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Pinned evidence]({ep}).\n\n'
          'Preserve receiver guards, authority distinctions and alternate paths.\n').encode())
        works.append({'work':n,**pin(wp),'evidence':pin(ep)})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS};outputs={}
    def node(slug,title,path,**extra):
        rid='t269-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory269',
          'carrier':path,'receiver':title,'evidence':pin(path),
          'fiber':{'carrier':path,'grading':'address rank, not chain or real rank'},
          'status':'main-adjudicated scoped record','automatic_promotions':0,**extra});return rid
    def edge(slug,a,b,path,kind='scoped-component'):
        rid='t269-e-'+slug;new['edges'].append({'id':rid,'source':a,'target':b,'kind':kind,
          'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0});return rid
    center=node('theory','Endpoint support, upper-unbounded exchange and orientation-faithful discovery',MAIN)
    for slug,title,path,receipt,debt in COMPONENTS:
        rid=node(slug,title,path,native_receipt=pin(receipt),semantic_executable=False)
        edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T269-ROUTE-'+slug,'role':'full-argument-or-scoped-review',
          'carrier':path,'receiver':title,'evidence':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T269-RESIDUAL-'+slug,'carrier':rid,'observer':'receiver-local boundary',
          'kernel':debt,'zero_means':'verify missing native data, not observer resemblance','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,name,path in [["t268-interior","t269-endpoints","endpoint-global-completion","theory269-hodge.md"],["t268-fan","t269-endpoints","compatible-integral-fan-gluing","theory269-hodge.md"],["t267-support-loss","t269-support","actual-support-quotient","theory269-hodge.md"],["t269-endpoints","t269-support","proper-common-open","theory269-hodge.md"],["t268-outer","t269-Roos","induced-defect-shift","theory269-solid.md"],["t269-Roos","t269-escape","new-sufficient-exchange-guard","theory269-solid.md"],["t269-escape","t269-nilpotent","nonzero-upper-unbounded-limit","theory269-solid.md"],["t269-formal","t269-nilpotent","formal-finite-inverse-kernel","theory269-lean.md"],["t268-orientation","t269-orientation","capped-dominance-repair","theory269-ac.md"],["t268-native","t269-native","three-new-receivers","theory269-search.md"],["t269-interfaces","t269-native","supplied-coinput-planning","theory269-search.md"],["t269-retrieval","t269-interfaces","explicit-missing-operand-boundary","theory269-retrieval-review.md"]]:edge(name,a,b,path,name)
    for slug,parts,path in [["global-support",["endpoints","support"],"theory269-hodge.md"],["outer-stage-separation",["Roos","escape","nilpotent","formal"],"theory269-solid.md"],["operational-interface",["interfaces","native","retrieval"],"theory269-search.md"]]:
        new['higher_cells'].append({'id':'t269-cell-'+slug,'rank':2,'incidence':['t269-e-'+p for p in parts],
          'evidence':pin(path),'guards':GUARDS,'status':'guarded mechanism diagram, not equality or a chain boundary'})
    question=node('Mellin-family-question','Shared Mellin parameter-family and pole-chamber coinputs',
      'theory269-retrieval-review.md',source_record='T219-A11',
      status_detail='conditional source-supported question; no supplied family or native binding',
      missing_input_sorts=['shared parameter family','pole-separation chamber','oriented contour','Log branch'])
    edge('Mellin-family-question',question,'t269-retrieval','theory269-retrieval-review.md','retained-adjudicated-question')
    new['residual_signatures'].append({'id':'T269-RESIDUAL-Mellin-family','carrier':question,
      'observer':'local residue jet versus actual common-family contour',
      'kernel':'Pointwise jet agreement does not construct a shared family map or contour chamber.',
      'status':'open','evidence':pin('theory269-retrieval-review.md'),'automatic_promotions':0})
    grammar=[]
    for rule in RULES:
        api={'path':'apoly/theory269_search.py','kind':'native-constructor-rule','rule':rule.name,
          'input_sorts':list(rule.inputs),'output_sort':rule.output,
          'requires':'actual named operands, independent goal and exact checks'}
        rid=node('native-'+rule.name,rule.name,'theory269-search.md',manual_native_api=api,semantic_executable=False)
        edge('native-'+rule.name,rid,'t269-native','theory269-search.md','explicit-native-interface')
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory269['+rule.name+']','arity':len(rule.inputs),
          'input_sorts':list(rule.inputs),'output_sort':rule.output,'guards':GUARDS,
          'status':'guarded native API','semantic_executable':False,'executor':None,'manual_native_api':api,
          'evidence':'theory269-search.md','receipt':pin('theory269-search.json'),'automatic_promotions':0})
    specs=[["endpoint-model",[8,16,32,3],["point_centers","strict_lines","quotient_sections","new_fan_rays_per_section"],"endpoints","FixedOcticResolutionAddressCounts"],["support",[1,2,0],["singular_center_dimension","cycle_dimension","CH2_center_zero"],"support","SupportDimensionSeparation"],["AC-fresh",[16,6,4078,17,64],["fresh_inputs","found_per_arm","calls_per_arm","returned_atoms_per_arm","returned_work_per_arm"],"orientation","FrozenOrientationComparison"],["AC-review",[34,97,27594],["replayed_certificates","replayed_atoms","independent_path_tree_calls"],"orientation","IndependentNativeReplayCounts"],["native-interfaces",[3],["new_receiver_constructors"],"native","NativeInterfaceExtensionCount"]]
    comp={s:(p,r) for s,_,p,r,_ in COMPONENTS};coords=[]
    for slug,values,labels,target,kind in specs:
        path,receipt=comp[target];typed={'carrier':'Theory269/'+slug,'coefficient':'Z','coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}]};shape=[len(values)]
        row={'schema':'Theory269Coordinate-v1','id':'coord-t269-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named receiver and exact ordered quantities; no value-only equivalence','exact':True,
          'guards':GUARDS,'authority':'main-adjudicated exact scoped quantity',
          'provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},'automatic_promotions':0,
          'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t269-'+target,receipt,'typed-coordinate-address')
    pc=read(PARENT['coordinates']);cp='theory269-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory269CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory269/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source']in ids and e['target']in ids for e in new['edges'])
    for c in COLS:assert len({r['id']for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay']);overlay.update(
      identifier='Coh_poly/Theory269-fibre-aware-native-discovery/v1',parent=PARENT['atlas'],work=38794+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory269/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory269_live_search.py',
        'immutable_configuration':pin('theory269-search-config.json'),'manual_snapshot':pin('theory269-search-manual-snapshot.md'),
        'implementation_freeze':pin('theory269-search.json'),'native_objects':pin('theory269-native-objects.json'),
        'default_review_registry':CURRENT['registry'],'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':38795,'last':38794+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id']for r in new['residual_signatures']],
      new_counts={c:len(new[c])for c in COLS},global_counts={c:len(old[c])+len(new[c])for c in COLS},
      final_validation={'path':'theory269-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory269-corpus.json'),'authority':'source foundations; local proof separately main-admitted'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
      {'id':'T268-RESIDUAL-interior','scope':'eight endpoints and projective global semistable model on fixed base',
       'remaining':'named joined higher-Chow boundary and its survival in actual support quotient','evidence':'theory269-hodge.md'},
      {'id':'T268-RESIDUAL-outer','scope':'all-object shift criterion and genuinely upper-unbounded lower-escape families',
       'remaining':'explicit nonzero outer defect in fixed B/E receiver or stronger exchange theorem','evidence':'theory269-solid.md'},
      {'id':'T268-RESIDUAL-orientation','scope':'literal-orientation capped-feasibility theorem and native search implementation',
       'remaining':'compression preserving capped feasibility or demonstrated all-in efficiency gains','evidence':'theory269-ac.md'}]
    target={**overlay,**{c:old[c]+new[c]for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n'for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory269/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory269-publication.json']=json_data({'schema':'Theory269Publication-v1','parent':{k:pin(v)for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists()or(ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'grammar':len(grammar),'coordinates':len(coords),'new':overlay['new_counts']})

if __name__=='__main__':build()

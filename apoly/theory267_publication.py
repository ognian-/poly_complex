"""Main-integrator publication of guarded Theory267 records, append-only."""
from copy import deepcopy
from hashlib import sha256
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory266_live_search import CURRENT as PARENT
from theory267_live_search import CURRENT as LIVE_CURRENT
CURRENT={**LIVE_CURRENT,'atlas':'atlas-deltas/theory267/atlas/manifest.json'}
from theory267_search import RULES
import json

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory267-main-integration.md'
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'source-role coverage is not theorem verification or executable binding',
 'retain actual ordered inputs, coefficients, degree, domain, branch, variance and realization',
 'bounded refusal is not nonexistence; preserve alternate arguments and controls']
COMPONENTS=[
 ('support-loss','Nearby nonvanishing versus contracted central support','theory267-hodge.md','theory267-hodge.json',
  'Quadric and P2 product witness, not the actual octic; resolved nonzero support may contract to zero.'),
 ('octic-strata','Actual ramified split-octic singular strata','theory267-hodge.md','theory267-hodge.json',
  'Sixteen lines, eight endpoints and128 interior coefficient-zero points; no ambient semistable model or octic central Chow decision.'),
 ('support-descent','Detector descent exactly through the image','theory267-hodge.md','theory267-hodge.json',
  'Supplied maps only; general modules give image descent, arbitrary target extension is separately rational here.'),
 ('solid','All-object derived completion and invisible defect','theory267-solid.md','theory267-solid.json',
  'Source-scoped solid foundations; E-local and t-invertible defect need not vanish; no Gamma conservativity.'),
 ('coefficients','Sharp polynomial coefficient criterion','theory267-solid.md','theory267-solid.json',
  'Nonzero integral q over the specified base only; iff constant is +/-1, not arbitrary coefficient or perfectoid comparison.'),
 ('ac','Paid native witness exposure','theory267-ac.md','theory267-ac-v3.json',
  'Stable empty-target certificate for bounded exposed unique-occurrence class; no general AC or ordinary-rank-two conclusion.'),
 ('masks','Exact native legal-action masks','theory267-ac.md','theory267-ac-v3.json',
  'Fixed ac-r2-v1 and sac-r8-v1 semantics; legality is not cost feasibility or a shortening action.'),
 ('coherence','AC squares and critical-overlap repair','theory267-ac.md','theory267-ac-v3.json',
  'Fixed-row independence squares and named overlap; unequal path costs and no complete presentation of all coherences.'),
 ('spectral','Finite weighted equitable spectral fold','theory267-ac.md','theory267-ac-v3.json',
  'Finite induced move graph and row-swap symmetry; functions lift, native paths need paid fibre transport; no search acceleration proved.'),
 ('formal','Four formal support-descent kernels','env-lean/EnvLean/Theory267Support.lean','theory267-hodge.json',
  'General linear module statements only, not formal geometry, solid foundations or Python correctness.'),
 ('search','Native two-hop witness construction','theory267-search.md','theory267-search-v3.json',
  'Actual supplied operands and exact guards; manual canonical questions, no whole-lineage holdout.'),
 ('retrieval','Prospective receiver-cue filter rejection','theory267-retrieval-review.md','theory267-retrieval-independent-review.json',
  'Frozen predecessor memory; anchors not types; failed filter not deployed, only deterministic summation adopted.'),
 ('bulk','Complete historical source-role census','theory267-bulk-adjudication.md','adjudication/theory267/coverage-v1.json',
  '279845 historical roles, not all later atlas records, mathematical reproofs or generic bindings.'),
 ('corpus','Read-only exact-source intake','theory267-hodge-source-review.md','theory267-corpus.json',
  'Four pinned prerequisite sources; no corpus mirroring or automatic source promotion.'),
 ('policy','Canonical trajectories and closed training gate','theory267-policy.md','theory267-policy.json',
  '26 episodes in three correlated receiver families; no independent sample-size or learned superiority claim.'),
 ('mechanisms','Receiver-specific invisible-obstruction mechanisms','theory267-mechanisms.md','theory267-search-v3.json',
  'Questions for reuse require native maps; stable cofiber, rational kernel and lost word history are not identified.'),
 ('halo','Blind and conditioned four-client halo','theory267-conditioned-halo.md','theory267-conditioned-halo.json',
  'All fifteen hard obligations remain open.')]

WORKS=[
 ('Baseline and extended successor','theory267-plan.md'),
 ('Fresh blind four-client sentinel','theory267-blind-halo.md'),
 ('Exact Hodge source hypotheses','theory267-hodge-source-review.md'),
 ('Quadric central-support counterexample','theory267-hodge.md'),
 ('Projective small-resolution repair','theory267-hodge.md'),
 ('Bidegree-matched product witness','theory267-hodge.md'),
 ('Actual octic singular strata','theory267-hodge.json'),
 ('Ramified local interior equation','theory267-hodge.md'),
 ('Support detector descent criterion','theory267-hodge.md'),
 ('Four formal image-descent kernels','env-lean/EnvLean/Theory267Support.lean'),
 ('Independent Hodge reconstruction','theory267-hodge-independent-review.md'),
 ('All-object solid completion','theory267-solid.md'),
 ('Nilpotent derived Koszul tail','theory267-solid.json'),
 ('E-local t-invertible defect','theory267-solid.md'),
 ('Polynomial localization classification','theory267-solid.md'),
 ('Superlinear coefficient falsifier','theory267-solid.json'),
 ('Infinite coefficient localization','theory267-solid.md'),
 ('Noncompact positive comparison','theory267-solid.md'),
 ('Independent solid reconstruction','theory267-ac-solid-independent-review.md'),
 ('Frozen raw AC request panel','theory267-ac-freeze.json'),
 ('Exact native legal masks','theory267-ac.md'),
 ('Paid witness-exposing prefixes','theory267-ac-v3.json'),
 ('Native concatenation cost law','theory267-ac.md'),
 ('Independent-move coherence squares','theory267-ac-v3.json'),
 ('Critical-overlap repair and unequal cost','theory267-ac.md'),
 ('Finite move-graph chain ranks','theory267-ac-v3.json'),
 ('Weighted equitable spectral fold','theory267-ac.md'),
 ('Interrupted evidence preservation','theory267-search-independent-review-v2.md'),
 ('Frozen native interface requests','theory267-native-freeze.json'),
 ('Actual two-hop construction','theory267-search-v3.json'),
 ('Budget feedback and hostile inputs','theory267-search.md'),
 ('Trajectory readiness and leakage','theory267-policy.md'),
 ('Prospective retrieval intervention','theory267-retrieval-review.md'),
 ('Independent determinism and failure audit','theory267-retrieval-independent-review.md'),
 ('Final disjoint historical role frame','adjudication/theory267/selection-frame-v1.json'),
 ('Main source-role family adjudication','theory267-bulk-adjudication.md'),
 ('Individual exceptional source interpretations','theory267-bulk-exception-review-v2.json'),
 ('Coordinate authority and axis refinements','theory267-bulk-coordinate-review.md'),
 ('Residual and calibration reading','theory267-bulk-source-review.md'),
 ('Independent full-census integration','theory267-bulk-independent-review.md'),
 ('Conditioned benchmark and corpus','theory267-conditioned-halo.md'),
 ('Mechanisms and actual live bindings','theory267-mechanisms.md'),
 ('Atlas grammar and coordinate publication',MAIN),
 ('Synthesis and successor','theory267.md')]

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    halo=deepcopy(load('theory266-conditioned-halo.json'))
    halo.update(schema='Theory267ConditionedHalo-v1',source=pin('theory267-conditioned-halo.md'),
                blind_packet_sha256=file_sha(ROOT/'theory267-blind-halo.json'))
    for c in halo['clients']:
        c['delta']={'classical-hodge':'Contracted-support obstruction and actual octic strata; ambient resolution and central comparison remain.',
          'condensed-perfectoid':'All-object completion defect and sharp coefficient comparison; actual perfectoid gate remains.',
          'categorical-kahler':'No new named geometric receiver; no change.',
          'discrete-lie':'No new global extension; no change.'}[c['client_id']]
        assert all(o['status']=='open' for o in c['obligations'])
    install('theory267-conditioned-halo.json',json_data(halo))
    hp='halo-deltas/theory266/manifest.json'
    install('halo-deltas/theory267/manifest.json',json_data({'schema':'Theory267HaloManifest-v1',
      'parent_manifest':hp,'parent_manifest_sha256':file_sha(ROOT/hp),'automatic_promotions':0,
      'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,
      'packets':[pin(p) for p in ('theory267-blind-halo.json','theory267-conditioned-halo.json','theory267-corpus.json','theory267-policy.json')]}))
    workrefs=[]
    for n,(title,path) in enumerate(WORKS,38720):
        ep=f'evidence/Theory267-work-{n}-v1.json';wp=f'work-{n}.md'
        install(ep,json_data({'schema':'Theory267WorkEvidence-v1','work':n,'title':title,
          'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
          'authority':'recovery unit inherits exact source scope; not an additional theorem'}))
        install(wp,(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Pinned evidence]({ep}).\n\n'
          'Retain receiver guards and all alternate arguments. No automatic promotion.\n').encode())
        workrefs.append({'work':n,**pin(wp),'evidence':pin(ep)})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar']);new={c:[] for c in COLS};outputs={}
    def node(slug,title,path,**extra):
        rid='t267-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory267',
          'carrier':path,'receiver':title,'evidence':pin(path),'fiber':{'carrier':path,'grading':'address rank, not chain degree'},
          'status':'main-adjudicated scoped record','automatic_promotions':0,**extra});return rid
    def edge(slug,a,b,path,kind='scoped-component'):
        rid='t267-e-'+slug;new['edges'].append({'id':rid,'source':a,'target':b,'kind':kind,
          'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0});return rid
    center=node('theory','Expose witnesses and retain discarded support',MAIN)
    for slug,title,path,receipt,debt in COMPONENTS:
        rid=node(slug,title,path,native_receipt=pin(receipt),semantic_executable=False)
        edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T267-ROUTE-'+slug,'role':'retained-full-argument-or-scoped-review',
          'carrier':path,'evidence':pin(path),'receiver':title,'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T267-RESIDUAL-'+slug,'carrier':rid,'observer':'receiver-local boundary',
          'kernel':debt,'zero_means':'supply and verify the missing native data','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,name,path in (
      ('t266-join','t267-support-loss','central-contraction-obstruction','theory267-hodge.md'),
      ('t266-join','t267-octic-strata','actual-ambient-chart-question','theory267-hodge.md'),
      ('t267-support-loss','t267-support-descent','supplied-map-descent-criterion','theory267-hodge.md'),
      ('t266-solid','t267-solid','all-object-completion','theory267-solid.md'),
      ('t267-solid','t267-coefficients','coefficient-classification','theory267-solid.md'),
      ('t266-ac','t267-ac','paid-native-witness-exposure','theory267-ac.md'),
      ('t267-masks','t267-ac','exact-legal-proposals','theory267-ac.md'),
      ('t267-coherence','t267-spectral','finite-path-and-observer-geometry','theory267-ac.md')):
        edge(name,a,b,path,name)
    for name,parts,path in [('central-support',['support-loss','octic-strata','support-descent'],'theory267-hodge.md'),
      ('completion-defect',['solid','coefficients'],'theory267-solid.md'),
      ('native-geometry',['ac','masks','coherence','spectral'],'theory267-ac.md')]:
        new['higher_cells'].append({'id':'t267-cell-'+name,'rank':2,'incidence':['t267-e-'+s for s in parts],
          'evidence':pin(path),'status':'guarded mechanism diagram, not automatic equivalence','guards':GUARDS})
    grammar=[]
    for r in RULES:
        api={'path':'apoly/theory267_search.py','kind':'native-constructor-rule','rule':r.name,
          'input_sorts':list(r.inputs),'output_sort':r.output,'requires':'actual named operands and requested goal; exact guard checks'}
        rid=node('native-'+r.name,r.name,'theory267-search.md',manual_native_api=api,semantic_executable=False)
        edge('native-'+r.name,rid,'t267-search','theory267-search.md','explicit-native-interface')
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory267['+r.name+']','arity':len(r.inputs),
          'input_sorts':list(r.inputs),'output_sort':r.output,'guards':GUARDS,'status':'guarded native API',
          'semantic_executable':False,'executor':None,'manual_native_api':api,'evidence':'theory267-search.md',
          'receipt':pin('theory267-search-v3.json'),'automatic_promotions':0})
    specs=[
      ('quadric-support',[-2,-2,0],['primitive_square','exceptional_square','coarse_boundary'],'support-loss','NamedIntersectionAndBoundaryProfile'),
      ('octic-strata',[16,8,128],['singular_lines','endpoints','interior_original_total_singularities'],'octic-strata','SameFamilySingularStratumCounts'),
      ('support-kernel',[3,2,1],['source_dimension','contraction_rank','kernel_dimension'],'support-descent','SuppliedRationalLinearRanks'),
      ('coefficient-witness',[1,7,9,16,81],['valuation_a','denominator_e','degree_j','allowed_p_denominator','witness_p_denominator'],'coefficients','ExactCoefficientObstruction'),
      ('AC-panel',[7,11,11,12],['raw_success','masked_success','exposing_success','frozen_inputs'],'ac','FrozenBoundedSuccessCounts'),
      ('move-graph',[217,348,28,189],['vertices','simple_edges','components','boundary_rank'],'spectral','FiniteMoveGraphRanks'),
      ('weighted-fold',[111,696,3312],['orbit_count','laplacian_trace','laplacian_square_trace'],'spectral','FiniteWeightedFoldProfile'),
      ('native-requests',[12,9,3,24],['constructed','refused','budget_stop','primary_requests'],'search','FrozenNativeEvaluationCounts'),
      ('historical-review',[251907,27938,279845,6],['prior','new','fixed_total','new_rejected_bindings'],'bulk','SourceRoleCoverageCounts')]
    coordinates=[];comp={s:(p,r) for s,_,p,r,_ in COMPONENTS}
    for slug,values,labels,target,kind in specs:
        path,receipt=comp[target];shape=[len(values)]+([len(values[0])] if isinstance(values[0],list) else [])
        typed={'carrier':'Theory267/'+slug,'coefficient':'Q' if slug=='support-kernel' else 'Z',
          'coordinate_type':kind,'values':values,'axes':[{'name':'named quantity','labels':labels}]}
        if len(shape)==2:typed['axes'].append({'name':'degree','labels':['codimension','higher_index']})
        row={'schema':'Theory267Coordinate-v1','id':'coord-t267-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named receiver and exact ordered axes','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity','provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coordinates.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t267-'+target,receipt,'typed-coordinate-address')
    pc=load(PARENT['coordinates']);cp='theory267-coordinate-delta.jsonl';raw=''.join(canonical(r)+'\n' for r in coordinates).encode();outputs[cp]=raw
    cm={'schema':'Theory267CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coordinates),
      'target_count':pc['target_count']+len(coordinates),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coordinates,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory267/grammar.jsonl';raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    coverage=load('adjudication/theory267/coverage-v1.json');ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(load(PARENT['atlas'])['top_level_overlay']);overlay.update(
      identifier='Coh_poly/Theory267-exposure-and-retained-support/v1',parent=PARENT['atlas'],work=38719+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory267/manifest.json',main_mathematics=pin(MAIN),
      review_registry={**pin(CURRENT['registry']),'count':coverage['combined_reviewed'],'authority':'source-role-only'},coverage_funnel=coverage,
      active_search={'entrypoint':'apoly/theory267_live_search.py','class':'AtlasObjectBoundSearch',
        'implementation_freeze':pin('theory267-search-v3.json'),'native_objects':pin('theory267-native-objects.json'),
        'default_review_registry':CURRENT['registry'],'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':38720,'last':38719+len(WORKS),'count':len(WORKS),'records':workrefs,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory267-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory267-corpus.json'),'authority':'source foundations, main proof separate'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
      {'id':'T266-RESIDUAL-join','scope':'actual octic stratum equations plus rigorous contraction counterexample in a separate family',
       'remaining':'actual ambient resolution and central support kernel','evidence':'theory267-hodge.md'},
      {'id':'T266-RESIDUAL-solid','scope':'all-object completion and E-local invertible defect',
       'remaining':'perfectoid comparison and outer-limit coefficient hypotheses','evidence':'theory267-solid.md'},
      {'id':'T266-RESIDUAL-ac','scope':'checked paid exposure, exact legal masks and finite coherence/spectral pilots',
       'remaining':'general witness acquisition and paid quotient representative transport','evidence':'theory267-ac.md'}]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory267/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory267-publication.json']=json_data({'schema':'Theory267Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coordinates),'work_addresses':len(WORKS),'source_role_coverage':coverage['combined_reviewed'],
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not (ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'grammar':len(grammar),'coordinates':len(coordinates),'new':overlay['new_counts']})

if __name__=='__main__':build()

"""Main-integrator publication of guarded Theory266 records, append-only."""
from copy import deepcopy
from hashlib import sha256
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory265_live_search import CURRENT as PARENT
from theory266_live_search import CURRENT
from theory266_search import RULES
import json

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory266-main-mathematics.md'
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'source-role coverage is not theorem verification or executable binding',
 'retain actual ordered inputs, coefficients, degree, domain, branch, variance and realization',
 'bounded refusal is not nonexistence; preserve alternate arguments and controls']
COMPONENTS=[
 ('join','Resolved projective join and nonzero nearby image','theory266-hodge.md','theory266-hodge.json',
  'Named split family over the selected cover only; ambient semistable resolution and central support comparison remain open.'),
 ('split-transport','Equivariant retraction and transported detector','theory266-hodge.md','theory266-hodge.json',
  'Nondegenerate restricted pairing and equivariance required; finite matrices do not construct a VHS or prove admissibility.'),
 ('kummer','Decomposable higher-normal-function singularity','theory266-hodge-source-review.md','theory266-hodge.json',
  'Actual global higher cycle, rational coefficients and positive loop normalization; no general residue comparison or indecomposability.'),
 ('solid','Compact completion and growing coherent tower','theory266-solid.md','theory266-solid.json',
  'Uniformly bounded finite-free towers and source-scoped solid foundations; arbitrary amplitude and perfectoid comparisons remain open.'),
 ('denominators','Nonstationary localization-limit obstruction','theory266-solid.md','theory266-solid.json',
  'All-index symbolic denominator family; no arbitrary infinite-array decision procedure or Gamma conservativity assumed.'),
 ('ac','Raw-word normal-closure witness acquisition','theory266-ac.md','theory266-ac-v2.json',
  'Rank-two unique-occurrence class with unimodular abelianization and sufficient budgets; no general AC theorem.'),
 ('ac-control','Exact nontrivial finite-image obstruction','theory266-ac.md','theory266-ac-v2.json',
  'Named tuple and explicitly checked degree-five permutation image only; bounded failures elsewhere are not obstructions.'),
 ('formal','Selective linear transport formal kernels','env-lean/EnvLean/Theory266Transport.lean','theory266-hodge.json',
  'Three linear-map statements only; not formal verification of geometry, solid categories or Python.'),
 ('search','Typed acquisition and split-transport construction','theory266-search.md','theory266-search-v2.json',
  'Explicit supplied objects and exact guards; manually canonicalized questions are not general language understanding.'),
 ('retrieval','Prospective source-memory portfolio intervention','theory266-retrieval-review.md','theory266-retrieval-evaluation.json',
  'Fixed capped experiment, source-family surrogates not mathematical lineages; contacts require main adjudication.'),
 ('bulk','Ninth disjoint historical role review','theory266-bulk-adjudication.md','adjudication/theory266/coverage-v1.json',
  'Source-role coverage only, no bulk theorem reproof or generic executable binding.'),
 ('coordinate-erratum','Census is not a modular-power profile','theory266-coordinate-erratum.md','theory266-coordinate-erratum.json',
  'Historical coord-t235-transient-cycle interpretation rejected; corrected finite census is a different carrier.'),
 ('corpus','Exact source scopes and skeptical reconstruction','theory266-hodge-source-review.md','theory266-corpus.json',
  'Read-only pinned intake; source admissibility and dimension-restricted residue theorems remain distinct.'),
 ('policy','Verifier-constrained trajectory readiness','theory266-policy.md','theory266-policy-v2.json',
  'Correlated construction families and disclosed exposure; no unsupported learned superiority or training readiness.'),
 ('mechanisms','Four guarded reusable construction mechanisms','theory266-mechanisms.md','theory266-hodge.json',
  'A proposed reuse needs native inputs and new receiver-local adjudication.'),
 ('halo','Blind and conditioned four-client halo','theory266-conditioned-halo.md','theory266-conditioned-halo.json',
  'All fifteen standing hard obligations remain open.')]

WORKS=[
 ('Baseline and successor scope','theory266-plan.md'),
 ('Fresh blind four-client sentinel','theory266-blind-halo.md'),
 ('Exact mirrored source contracts','theory266-hodge-source-review.md'),
 ('Projective join resolution','theory266-hodge.md'),
 ('Proper higher-Chow boundary transport','theory266-hodge.md'),
 ('Coinvariant split-injection criterion','theory266-hodge.md'),
 ('Restricted pairing retraction producer','theory266-hodge.json'),
 ('Nonzero octic nearby image','theory266-hodge.md'),
 ('Dimension guard and Kummer regulator','theory266-hodge-source-review.md'),
 ('Independent Hodge reconstruction','theory266-hodge-independent-review.md'),
 ('Three formal linear kernels','env-lean/EnvLean/Theory266Transport.lean'),
 ('Bounded-amplitude compactness','theory266-solid.md'),
 ('Intrinsic completion reduction and idempotence','theory266-solid.md'),
 ('Growing-rank nonstationary tower','theory266-solid.md'),
 ('Nonzero transfer defect and triple pasting','theory266-solid.json'),
 ('Actual Roos comparison and derived tail','theory266-solid.md'),
 ('Uniform versus diagonal filtration','theory266-solid.md'),
 ('All-index denominator obstruction','theory266-solid.md'),
 ('Independent solid reconstruction','theory266-solid-independent-review.md'),
 ('Prospective raw AC input panel','theory266-ac-freeze.json'),
 ('Unique-occurrence witness acquisition','theory266-ac.md'),
 ('Native acquisition costs and growth','theory266-ac-v2.json'),
 ('Complementary acquisition and atomic paths','theory266-ac.md'),
 ('Unimodular nontrivial finite-image control','theory266-ac-v2.json'),
 ('Independent AC review','theory266-ac-independent-review.md'),
 ('Frozen independent native requests','theory266-independent-native-freeze.json'),
 ('Two-hop typed constructor integration','theory266-search.md'),
 ('Explicit construction feedback and bounds','theory266-search-v2.json'),
 ('Trajectory policy readiness','theory266-policy.md'),
 ('Prospective retrieval intervention','theory266-retrieval-review.md'),
 ('Ninth disjoint role frame','adjudication/theory266/selection-frame-v1.json'),
 ('Main source-role contract adjudication','theory266-bulk-adjudication.md'),
 ('Individual exception meanings','theory266-bulk-exception-review.json'),
 ('Typed coordinate and residual meaning','theory266-bulk-source-review.md'),
 ('Census-coordinate interpretation correction','theory266-coordinate-erratum.md'),
 ('Disjoint registry integration','adjudication/theory266/coverage-v1.json'),
 ('Conditioned benchmark obligations','theory266-conditioned-halo.md'),
 ('Reusable mechanisms and live catalogue','theory266-mechanisms.md'),
 ('Global atlas and coordinate publication',MAIN),
 ('Synthesis and successor','theory266.md')]

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    halo=deepcopy(load('theory265-conditioned-halo.json'))
    halo.update(schema='Theory266ConditionedHalo-v1',source=pin('theory266-conditioned-halo.md'),
                blind_packet_sha256=file_sha(ROOT/'theory266-blind-halo.json'))
    for c in halo['clients']:
        c['delta']={'classical-hodge':'Resolved join and nonzero nearby image; central support comparison remains.',
          'condensed-perfectoid':'Compact idempotent completion and actual growing coherent tower; unbounded/perfectoid gates remain.',
          'categorical-kahler':'No new named geometric receiver; no change.',
          'discrete-lie':'No new global extension; no change.'}[c['client_id']]
        assert all(o['status']=='open' for o in c['obligations'])
    install('theory266-conditioned-halo.json',json_data(halo))
    hp='halo-deltas/theory265/manifest.json'
    install('halo-deltas/theory266/manifest.json',json_data({'schema':'Theory266HaloManifest-v1',
      'parent_manifest':hp,'parent_manifest_sha256':file_sha(ROOT/hp),'automatic_promotions':0,
      'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,
      'packets':[pin(p) for p in ('theory266-blind-halo.json','theory266-conditioned-halo.json','theory266-corpus.json','theory266-policy-v2.json')]}))
    workrefs=[]
    for n,(title,path) in enumerate(WORKS,38680):
        ep=f'evidence/Theory266-work-{n}-v1.json';wp=f'work-{n}.md'
        install(ep,json_data({'schema':'Theory266WorkEvidence-v1','work':n,'title':title,
          'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
          'authority':'recovery unit inherits exact source scope; not an additional theorem'}))
        install(wp,(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Pinned evidence]({ep}).\n\n'
          'Retain receiver guards and all alternate arguments. No automatic promotion.\n').encode())
        workrefs.append({'work':n,**pin(wp),'evidence':pin(ep)})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar']);new={c:[] for c in COLS};outputs={}
    def node(slug,title,path,**extra):
        rid='t266-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory266',
          'carrier':path,'receiver':title,'evidence':pin(path),'fiber':{'carrier':path,'grading':'address rank, not chain degree'},
          'status':'main-adjudicated scoped record','automatic_promotions':0,**extra});return rid
    def edge(slug,a,b,path,kind='scoped-component'):
        rid='t266-e-'+slug;new['edges'].append({'id':rid,'source':a,'target':b,'kind':kind,
          'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0});return rid
    center=node('theory','Acquire witnesses and preserve their image',MAIN)
    for slug,title,path,receipt,debt in COMPONENTS:
        rid=node(slug,title,path,native_receipt=pin(receipt),semantic_executable=False)
        edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T266-ROUTE-'+slug,'role':'retained-full-argument-or-scoped-review',
          'carrier':path,'evidence':pin(path),'receiver':title,'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T266-RESIDUAL-'+slug,'carrier':rid,'observer':'receiver-local boundary',
          'kernel':debt,'zero_means':'supply and verify the missing native data','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,name,path in (
      ('t265-semistable-surface','t266-join','actual-projective-join','theory266-hodge.md'),
      ('t265-monodromy-detector','t266-split-transport','equivariant-image-detection','theory266-hodge.md'),
      ('t266-split-transport','t266-join','polarized-VHS-supplies-retraction','theory266-hodge.md'),
      ('t266-join','t266-kummer','proper-decomposable-regulator','theory266-hodge.md'),
      ('t265-solid','t266-solid','nonstationary-completed-realization','theory266-solid.md'),
      ('t266-solid','t266-denominators','actual-limit-separator','theory266-solid.md'),
      ('t265-ac-witness-introduction','t266-ac','acquire-missing-witness','theory266-ac.md'),
      ('t266-ac-control','t266-ac','determinant-one-not-triviality','theory266-ac.md')):
        edge(name,a,b,path,name)
    for name,parts,path in [('join-image',['join','split-transport','kummer'],'theory266-hodge.md'),
      ('solid-comparison',['solid','denominators'],'theory266-solid.md'),('ac-acquisition',['ac','ac-control'],'theory266-ac.md')]:
        new['higher_cells'].append({'id':'t266-cell-'+name,'rank':2,'incidence':['t266-e-'+s for s in parts],
          'evidence':pin(path),'status':'guarded mechanism diagram, not automatic equivalence','guards':GUARDS})
    grammar=[]
    for r in RULES:
        api={'path':'apoly/theory266_search.py','kind':'native-constructor-rule','rule':r.name,
          'input_sorts':list(r.inputs),'output_sort':r.output,'requires':'actual named operands and requested goal; exact guard checks'}
        rid=node('native-'+r.name,r.name,'theory266-search.md',manual_native_api=api,semantic_executable=False)
        edge('native-'+r.name,rid,'t266-search','theory266-search.md','explicit-native-interface')
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory266['+r.name+']','arity':len(r.inputs),
          'input_sorts':list(r.inputs),'output_sort':r.output,'guards':GUARDS,'status':'guarded native API',
          'semantic_executable':False,'executor':None,'manual_native_api':api,'evidence':'theory266-search.md',
          'receipt':pin('theory266-search-v2.json'),'automatic_promotions':0})
    specs=[('join-dimensions',[2,3,4],['surface','join','octic'],'join','GeometricFibreDimensions'),
      ('VHS-dimensions',[1764,14707],['source_H1_tensor','target_primitive_H4'],'join','RationalVHSRanks'),
      ('higher-chow-shift',[[2,1],[3,1]],['source','target'],'join','HigherChowBidegrees'),
      ('ac-panel',[11,12,13,16],['acquired','atomic','union','panel'],'ac','FrozenBoundedSuccessCounts'),
      ('ac-growth',[5,8,1],['initial','intermediate','projected'],'ac','AcquisitionWordLengths'),
      ('finite-image',[5,60],['permutation_degree','image_order'],'ac-control','NamedFiniteImageProfile'),
      ('corrected-t235-census',[869,11,79],['clients','bases','moduli'],'coordinate-erratum','CartesianClientCensus')]
    coordinates=[];comp={s:(p,r) for s,_,p,r,_ in COMPONENTS}
    for slug,values,labels,target,kind in specs:
        path,receipt=comp[target];shape=[len(values)]+([len(values[0])] if isinstance(values[0],list) else [])
        typed={'carrier':'Theory266/'+slug,'coefficient':'Q' if slug=='VHS-dimensions' else 'Z',
          'coordinate_type':kind,'values':values,'axes':[{'name':'named quantity','labels':labels}]}
        if len(shape)==2:typed['axes'].append({'name':'degree','labels':['codimension','higher_index']})
        row={'schema':'Theory266Coordinate-v1','id':'coord-t266-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named receiver and exact ordered axes','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity','provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coordinates.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t266-'+target,receipt,'typed-coordinate-address')
    pc=load(PARENT['coordinates']);cp='theory266-coordinate-delta.jsonl';raw=''.join(canonical(r)+'\n' for r in coordinates).encode();outputs[cp]=raw
    cm={'schema':'Theory266CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coordinates),
      'target_count':pc['target_count']+len(coordinates),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coordinates,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory266/grammar.jsonl';raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    coverage=load('adjudication/theory266/coverage-v1.json');ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(load(PARENT['atlas'])['top_level_overlay']);overlay.update(
      identifier='Coh_poly/Theory266-acquisition-and-image/v1',parent=PARENT['atlas'],work=38679+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory266/manifest.json',main_mathematics=pin(MAIN),
      review_registry={**pin(CURRENT['registry']),'count':coverage['combined_reviewed'],'authority':'source-role-only'},coverage_funnel=coverage,
      active_search={'entrypoint':'apoly/theory266_live_search.py','class':'AtlasObjectBoundSearch',
        'implementation_freeze':pin('theory266-search-v2.json'),'native_objects':pin('theory266-native-objects.json'),
        'default_review_registry':CURRENT['registry'],'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':38680,'last':38679+len(WORKS),'count':len(WORKS),'records':workrefs,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory266-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory266-corpus.json'),'authority':'source foundations, main proof separate'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
      {'id':'T265-RESIDUAL-semistable-surface','scope':'actual resolved join and nonzero nearby coinvariant image',
       'remaining':'ambient semistability and central support comparison','evidence':'theory266-hodge.md'},
      {'id':'T265-RESIDUAL-solid','scope':'growing-rank bounded-amplitude completed tower realized',
       'remaining':'arbitrary amplitude and perfectoid realization','evidence':'theory266-solid.md'},
      {'id':'T265-RESIDUAL-ac-witness-introduction','scope':'witness acquired from raw unique-occurrence class',
       'remaining':'general acquisition or checked exposure transformations','evidence':'theory266-ac.md'}]
    overlay['rejected_coordinate_interpretations']=list(overlay.get('rejected_coordinate_interpretations',[]))+[
      {'id':'coord-t235-transient-cycle','decision':'rejected-source-interpretation',
       'evidence':pin('theory266-coordinate-erratum.json'),
       'replacement_coordinate':'coord-t266-corrected-t235-census',
       'same_mathematical_carrier':False,'historical_value_and_provenance_preserved':True}]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory266/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory266-publication.json']=json_data({'schema':'Theory266Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coordinates),'work_addresses':len(WORKS),'source_role_coverage':coverage['combined_reviewed'],
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not (ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'grammar':len(grammar),'coordinates':len(coordinates),'new':overlay['new_counts']})

if __name__=='__main__':build()

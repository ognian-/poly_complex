"""Main-owned append-only campaign publication, with checked parent prefixes."""
import json
from copy import deepcopy
from hashlib import sha256
from atlas_delta_adapter import canonical,digest_value
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory295_live_search_current import CURRENT as PARENT
from theory296_live_search_current import CURRENT

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory296-main-integration.md'
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'coefficient, carrier, branch, orientation, grading and native realization retained',
 'source similarity and sort agreement are not record-to-port bindings',
 'written proof, source premises, computation and selective formal kernel remain distinct']
EXE={'MarkedOcticLatticeExact':'marked-octic-lattice-exact','IntegralUnitCancellationExact':'integral-unit-cancellation-exact'}
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    spec=read('theory296-publication-spec.json');comp=spec['components'];works=spec['works']
    allpaths={MAIN,'theory296-current-config.json','theory296-search-manual-snapshot.md','theory296-native-probes-v2.json'}
    allpaths|={p for _,p in works}|{p for _,_,p,r,_,_ in comp}|{r for _,_,p,r,_,_ in comp}
    assert all((ROOT/p).is_file() for p in allpaths),[p for p in allpaths if not(ROOT/p).is_file()]
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    outputs={};wr=[];new={c:[] for c in COLS}
    for n,(title,p) in enumerate(works,39716):
        ep=f'evidence/Theory296-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory296WorkEvidence-v1','work':n,'title':title,
          'source':pin(p),'main_adjudication':pin(MAIN),'authority':'fine-grained recovery address, not independent theorem','automatic_promotions':0})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{p}]({p}). [Evidence]({ep}).\n\n'
          'Keep scoped hypotheses, residuals, alternate derivations and authority boundaries.\n').encode()
        wr.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    def node(slug,title,p,**kw):
        rid='t296-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,
          'lineage':'theory296','carrier':p,'receiver':title,'evidence':pin(p),
          'fiber':{'carrier':p,'grading':'address rank, not chain degree or real trace rank'},
          'status':'main-adjudicated scoped record','semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,p,guard=''):
        new['edges'].append({'id':'t296-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(p),'guards':GUARDS+([guard] if guard else []),'automatic_promotions':0})
    center=node('theory','Relative cycle producers and controlled completions',MAIN)
    for slug,title,p,r,lines,debt in comp:
        rid=node(slug,title,p,mathematical_lineages=lines,scoped_receipt=pin(r));edge(slug,rid,center,p)
        new['proof_routes'].append({'id':'T296-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':p,'receiver':title,'evidence':pin(p),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T296-RESIDUAL-'+slug,'carrier':rid,
          'observer':'named receiver-local residual','kernel':debt,'status':'open',
          'zero_means':'named native obligation actually proved','guards':GUARDS,'automatic_promotions':0})
    inherited={'relative':'correspondence','integral':'periods','solid':'solid','work2':'work2',
      'circulation':'circulation','coherence':'coherence','AC':'AC','search':'search'}
    for newslug,oldslug in inherited.items():edge('inherited-'+newslug,'t295-'+oldslug,'t296-'+newslug,MAIN)
    for slug,a,b,guard in [
      ('relative-integral','relative','integral','Relative rational cycles and integral Betti classes have different denominator obligations.'),
      ('native-torsion','integral','work2','Both retain integral residuals; no identification of integral Hodge quotient with field cycle T.'),
      ('completed-comparison','solid','coherence','I-adic native algebra and h-adic restricted bar are distinct compatible completion mechanisms.'),
      ('spectral-history','circulation','coherence','An integral SDR retains histories and metric residual; not a directed realization.'),
      ('geometric-sketch','relative','search','Reviewed multi-input theorem can remove a named hole, not create unverified premises.'),
      ('exact-input','native','search','Literal bounded inputs only; no historical source casts.'),
      ('native-AC-boundary','circulation','AC','Z-chain cancellation is not a legal AC move sequence.')]:
        edge(slug,'t296-'+a,'t296-'+b,MAIN,guard)
    for slug,inc in [('integral-cycle-obligation',['relative','integral','work2']),
      ('compatible-completion',['solid','coherence','circulation']),('authority',['native','search','halo'])]:
        new['higher_cells'].append({'id':'t296-cell-'+slug,'rank':2,'incidence':['t296-e-'+s for s in inc],
          'status':'guarded relationship diagram, not receiver equality','evidence':pin(MAIN),'guards':GUARDS})
    grammar=[];bycomp={c[0]:c for c in comp}
    for name,ins,out,slug,guards in spec['schemas']:
        p=bycomp[slug][2];exe=name in EXE
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory296['+name+']',
          'arity':len(ins),'input_sorts':ins,'output_sort':out,'guards':GUARDS+guards,
          'semantic_executable':exe,'executor':EXE.get(name),'evidence':p,'receipt':pin(p),
          'status':'reviewed supplied instance' if exe else 'reviewed mathematical schema with explicit premises',
          'native_binding':'explicit literal input only' if exe else 'none; proof schema, not executable binding','automatic_promotions':0})
    coords=[]
    for slug,values,labels,target,kind,scope in spec['coordinates']:
        p,r=bycomp[target][2:4]
        if slug=='tate-hodge-profile':p,r='theory296-review-relative.md','theory296-review-relative.json'
        shape=[len(values),len(values[0])] if values and isinstance(values[0],list) else [len(values)]
        axes=([{'name':'row basis','labels':labels},{'name':'column basis','labels':labels}]
              if len(shape)==2 else [{'name':'named quantity','labels':labels}])
        typed={'carrier':'Theory296/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':axes,'receiver_scope':scope}
        row={'schema':'Theory296Coordinate-v1','id':'coord-t296-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named marked carrier; no value-only identification','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity; target model distinguished from native cycle',
          'provenance':{**pin(r),'argument':pin(p),'adjudication':pin(MAIN)},'automatic_promotions':0,
          'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,r,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t296-'+target,r)
    pc=read(PARENT['coordinates']);cp='theory296-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory296CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
      'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
      'parent_count':pc['target_count'],'new_count':len(coords),'target_count':pc['target_count']+len(coords),
      'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,'main_adjudicated':True,'automatic_promotions':0}
    cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory296/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory296-relative-cycle-completion/v1',parent=PARENT['atlas'],
      work=39715+len(works),grammar=CURRENT['grammar'],halo='halo-deltas/theory296/manifest.json',
      main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory296_live_search_current.py',
        'immutable_configuration':pin('theory296-current-config.json'),'manual_snapshot':pin('theory296-search-manual-snapshot.md'),
        'native_objects':pin('theory269-native-objects.json'),'reading_contracts':pin('theory273-reading-library-v1.json'),
        'default_review_registry':CURRENT['registry'],'supplied_native_rules':122,'supplied_native_interfaces':128,
        'literal_catalogue_objects':54,'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39716,'last':39715+len(works),'count':len(works),'records':wr,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory296-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory296-corpus.json'),'authority':'selected source passages only'})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory296/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory296-publication.json']=json_data({'schema':'Theory296Publication-v1',
      'parent':{k:pin(v) for k,v in PARENT.items()},'current':CURRENT,'new_counts':overlay['new_counts'],
      'global_counts':overlay['global_counts'],'grammar_added':len(grammar),'grammar_total':len(og)+len(grammar),
      'coordinates_added':len(coords),'coordinate_total':cm['target_count'],'work_addresses':len(works),
      'historical_source_role_coverage':279845,'automatic_promotions':0})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print('PASS append-only publication',overlay['new_counts'],len(works),flush=True)
if __name__=='__main__':build()

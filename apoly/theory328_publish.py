"""Main-owned append-only campaign publication, with checked parent prefixes."""
import json
from copy import deepcopy
from hashlib import sha256
from atlas_delta_adapter import canonical,digest_value
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from theory257_adjudication import ROOT,install,json_data,file_sha
PARENT=json.loads((ROOT/'theory328-baseline.json').read_text())['data']
CURRENT={'atlas':'atlas-deltas/theory328/atlas/manifest.json','grammar':'atlas-deltas/theory328/grammar-manifest.json','coordinates':'theory328-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory328-main-integration.md'
SPEC='theory328-publication-spec.json'
FIRST_WORK=40753
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'coefficient, carrier, branch, orientation, grading and native realization retained',
 'source similarity and sort agreement are not record-to-port bindings',
 'written proof, source premises, computation and selective formal kernel remain distinct']
from theory328_interfaces import SPECS
EXE={name:name for name,_,_,_ in SPECS}
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    baseline=read('theory328-baseline.json')
    for row in baseline['pins']:
        if row['path'] in baseline['data'].values():
            assert file_sha(ROOT/row['path'])==row['sha256'],row['path']
    spec=read(SPEC);comp=spec['components'];works=spec['works']
    allpaths={MAIN,'theory328-current-config.json','theory328-search-manual-snapshot.md','theory328-native-probes.json'}
    allpaths|={p for _,p in works}|{p for _,_,p,r,_,_ in comp}|{r for _,_,p,r,_,_ in comp}
    assert all((ROOT/p).is_file() for p in allpaths),[p for p in allpaths if not(ROOT/p).is_file()]
    frozen={p:file_sha(ROOT/p) for p in allpaths|{SPEC}}
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    outputs={};wr=[];new={c:[] for c in COLS}
    for n,(title,p) in enumerate(works,FIRST_WORK):
        ep=f'evidence/Theory328-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory328WorkEvidence-v1','work':n,'title':title,
          'source':pin(p),'main_adjudication':pin(MAIN),'authority':'fine-grained recovery address, not independent theorem','automatic_promotions':0})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{p}]({p}). [Evidence]({ep}).\n\n'
          'Keep scoped hypotheses, residuals, alternate derivations and authority boundaries.\n').encode()
        wr.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    def node(slug,title,p,**kw):
        rid='t328-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,
          'lineage':'theory328','carrier':p,'receiver':title,'evidence':pin(p),
          'fiber':{'carrier':p,'grading':'address rank, not chain degree or real trace rank'},
          'status':'main-adjudicated scoped record','semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,p,guard=''):
        new['edges'].append({'id':'t328-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(p),'guards':GUARDS+([guard] if guard else []),'automatic_promotions':0})
    center=node('theory',spec.get('title','Cohomological incidence and reconstructible metric certificates'),MAIN)
    for slug,title,p,r,lines,debt in comp:
        rid=node(slug,title,p,mathematical_lineages=lines,scoped_receipt=pin(r));edge(slug,rid,center,p)
        new['proof_routes'].append({'id':'T328-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':p,'receiver':title,'evidence':pin(p),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T328-RESIDUAL-'+slug,'carrier':rid,
          'observer':'named receiver-local residual','kernel':debt,'status':'open',
          'zero_means':'named native obligation actually proved','guards':GUARDS,'automatic_promotions':0})
    component_ids={c[0] for c in comp}
    old_ids={r['id'] for r in old['nodes']}
    for slug in sorted(component_ids):
        predecessor='t327-'+slug
        if predecessor in old_ids:
            edge('inherited-'+slug,predecessor,'t328-'+slug,MAIN)
    # These links compare proved mechanisms and preserve different receivers.
    links=(
      ('compiler-marked','compiler','marked','Two complete class comparisons with different carriers; no generic cycle map inferred.'),
      ('rank-incidence','compiler','incident','Full coordinate rank can certify reconstruction or minimum; cycle comparison and edge geometry remain separate.'),
      ('membrane-filling','Hodge','compiler','Ambient ruled-strip membrane supplies a native geometric input; class equality alone does not emit singular chains.'),
      ('relative-Hodge','relative','Hodge','Native anchored Cech action does not normalize the global regulator.'),
      ('spectral-log','rdic','specialization','Nearzero operator gaps and logarithmic integrability are different guards.'),
      ('Artin-kernel','artin','relative','Koszul can annihilate a raw completion defect; native sites and coefficient rings remain separate.'),
      ('metric-fold','wave41','marked','Both retain fibre/patch geometry; there is no identification of these metric and algebraic graph receivers.'),
      ('search-compiler','search','compiler','Literal constructor binding and full marked target authority are required.'))
    edge('relative-parent','t327-relative','t328-relative',MAIN,'Native infinite Cech transfer retains the J anchor and old-W obstruction; strict singular integration remains false.')
    for slug,a,b,guard in links:edge(slug,'t328-'+a,'t328-'+b,MAIN,guard)
    new['higher_cells'].append({'id':'t328-cell-complete-comparison','rank':2,
      'incidence':['t328-e-compiler','t328-e-marked','t328-e-compiler-marked'],
      'status':'reviewed completeness/fibre mechanism comparison; not a receiver equality',
      'evidence':pin(MAIN),'guards':GUARDS})
    grammar=[];bycomp={c[0]:c for c in comp}
    for name,ins,out,slug,guards in spec['schemas']:
        p=bycomp[slug][2];exe=name in EXE
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory328['+name+']',
          'arity':len(ins),'input_sorts':ins,'output_sort':out,'guards':GUARDS+guards,
          'semantic_executable':exe,'executor':EXE.get(name),'evidence':p,'receipt':pin(p),
          'status':'reviewed supplied instance' if exe else 'reviewed mathematical schema with explicit premises',
          'native_binding':'explicit literal input only' if exe else 'none; proof schema, not executable binding','automatic_promotions':0})
    coords=[]
    for slug,values,labels,target,kind,scope in spec['coordinates']:
        p,r=bycomp[target][2:4]
        shape=[len(values),len(values[0])] if values and isinstance(values[0],list) else [len(values)]
        axes=([{'name':'row basis','labels':labels['rows'] if isinstance(labels,dict) else labels},{'name':'column basis','labels':labels['columns'] if isinstance(labels,dict) else labels}]
              if len(shape)==2 else [{'name':'named quantity','labels':labels}])
        assert all(len(axis['labels'])==size for axis,size in zip(axes,shape)),slug
        assert len(shape)==1 or all(len(row)==shape[1] for row in values),slug
        typed={'carrier':'Theory328/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':axes,'receiver_scope':scope}
        row={'schema':'Theory328Coordinate-v1','id':'coord-t328-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named marked carrier; no value-only identification','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity; target model distinguished from native cycle',
          'provenance':{**pin(r),'argument':pin(p),'adjudication':pin(MAIN)},'automatic_promotions':0,
          'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,r,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t328-'+target,r)
    pc=read(PARENT['coordinates']);cp='theory328-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory328CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
      'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
      'parent_count':pc['target_count'],'new_count':len(coords),'target_count':pc['target_count']+len(coords),
      'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,'main_adjudicated':True,'automatic_promotions':0}
    cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory328/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory328-geometric-compiler-native-global-continuation/v1',parent=PARENT['atlas'],
      work=FIRST_WORK+len(works)-1,grammar=CURRENT['grammar'],halo='halo-deltas/theory328/manifest.json',
      main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/theory328_search.py','backend':'apoly/theory328_live_search_current.py',
        'immutable_configuration':pin('theory328-current-config.json'),'manual_snapshot':pin('theory328-search-manual-snapshot.md'),
        'native_objects':pin('theory269-native-objects.json'),'reading_contracts':pin('theory273-reading-library-v1.json'),
        'default_review_registry':CURRENT['registry'],'supplied_native_rules':289,'supplied_native_interfaces':301,
        'literal_catalogue_objects':54,'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':FIRST_WORK,'last':FIRST_WORK+len(works)-1,'count':len(works),'records':wr,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      residual_transitions=list(old.get('residual_transitions',[]))+[
        {'id':'T328-transition-'+slug,'previous':'T327-RESIDUAL-'+slug,'kind':'scoped-construction-or-actual-producer-separator',
         'evidence':pin(p),'remaining':debt} for slug,title,p,r,lines,debt in comp
         if 'T327-RESIDUAL-'+slug in {x['id'] for x in old['residual_signatures']}],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory328-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory328-corpus.json'),'authority':'selected source passages only'})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory328/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory328-publication-v1.json']=json_data({'schema':'Theory328Publication-v1',
      'specification':pin(SPEC),'publisher':pin('apoly/theory328_publish.py'),
      'parent':{k:pin(v) for k,v in PARENT.items()},'current':CURRENT,'new_counts':overlay['new_counts'],
      'global_counts':overlay['global_counts'],'grammar_added':len(grammar),'grammar_total':len(og)+len(grammar),
      'coordinates_added':len(coords),'coordinate_total':cm['target_count'],'work_addresses':len(works),
      'historical_source_role_coverage':spec.get('historical_source_role_coverage',279845),'automatic_promotions':0})
    assert all(file_sha(ROOT/p)==h for p,h in frozen.items()),'input changed during publication'
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print('PASS append-only publication',overlay['new_counts'],len(works),flush=True)
if __name__=='__main__':build()

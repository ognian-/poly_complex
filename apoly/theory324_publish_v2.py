"""Main-owned append-only campaign publication, with checked parent prefixes."""
import json
from copy import deepcopy
from hashlib import sha256
from atlas_delta_adapter import canonical,digest_value
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory323_live_search_current import CURRENT as PARENT
CURRENT={'atlas':'atlas-deltas/theory324/atlas-v2/manifest.json','grammar':'atlas-deltas/theory324/grammar-manifest-v2.json','coordinates':'theory324-coordinate-delta-v2.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory324-main-integration.md'
SPEC='theory324-publication-spec-v2.json'
FIRST_WORK=40620
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'coefficient, carrier, branch, orientation, grading and native realization retained',
 'source similarity and sort agreement are not record-to-port bindings',
 'written proof, source premises, computation and selective formal kernel remain distinct']
from theory324_interfaces import SPECS
EXE={name:name for name,_,_,_ in SPECS}
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    spec=read(SPEC);comp=spec['components'];works=spec['works']
    allpaths={MAIN,'theory324-current-config-v2.json','theory324-search-manual-snapshot-v2.md','theory324-native-probes.json'}
    allpaths|={p for _,p in works}|{p for _,_,p,r,_,_ in comp}|{r for _,_,p,r,_,_ in comp}
    assert all((ROOT/p).is_file() for p in allpaths),[p for p in allpaths if not(ROOT/p).is_file()]
    frozen={p:file_sha(ROOT/p) for p in allpaths|{SPEC}}
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    outputs={};wr=[];new={c:[] for c in COLS}
    for n,(title,p) in enumerate(works,FIRST_WORK):
        ep=f'evidence/Theory324-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory324WorkEvidence-v1','work':n,'title':title,
          'source':pin(p),'main_adjudication':pin(MAIN),'authority':'fine-grained recovery address, not independent theorem','automatic_promotions':0})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{p}]({p}). [Evidence]({ep}).\n\n'
          'Keep scoped hypotheses, residuals, alternate derivations and authority boundaries.\n').encode()
        wr.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    def node(slug,title,p,**kw):
        rid='t324-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,
          'lineage':'theory324','carrier':p,'receiver':title,'evidence':pin(p),
          'fiber':{'carrier':p,'grading':'address rank, not chain degree or real trace rank'},
          'status':'main-adjudicated scoped record','semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,p,guard=''):
        new['edges'].append({'id':'t324-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(p),'guards':GUARDS+([guard] if guard else []),'automatic_promotions':0})
    center=node('theory',spec.get('title','Cohomological incidence and reconstructible metric certificates'),MAIN)
    for slug,title,p,r,lines,debt in comp:
        rid=node(slug,title,p,mathematical_lineages=lines,scoped_receipt=pin(r));edge(slug,rid,center,p)
        new['proof_routes'].append({'id':'T324-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':p,'receiver':title,'evidence':pin(p),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T324-RESIDUAL-'+slug,'carrier':rid,
          'observer':'named receiver-local residual','kernel':debt,'status':'open',
          'zero_means':'named native obligation actually proved','guards':GUARDS,'automatic_promotions':0})
    component_ids={c[0] for c in comp}
    old_ids={r['id'] for r in old['nodes']}
    for slug in sorted(component_ids):
        predecessor='t323-'+slug
        if predecessor in old_ids:
            edge('inherited-'+slug,predecessor,'t324-'+slug,MAIN)
    # These links compare proved mechanisms and preserve different receivers.
    links=(
      ('spectral-analytic','specialization','rdic','Actual trace measures and actual-domain differential spectra share controlled spectral comparison but retain different trace conventions.'),
      ('relative-Hodge','fold','Hodge','Relative flux and K3 localization retain boundary classes; neither is an evaluated regulator inverse.'),
      ('cycle-spectrum','Hodge','specialization','Local geometric collision now has an actual algebra representation; this does not infer a Hodge correspondence.'),
      ('search-Hodge','search','Hodge','Literal checked input only; source theorem hypotheses stay source-scoped.'),
      ('corpus-Hodge','corpus','Hodge','Source normal-function and cone filtrations corrected by actual local computations; numeric regulator nontriviality remains non-executable.'),
    )
    edge('specialization-geometric-parent','t323-specialization','t324-specialization',MAIN,
         'All-rank new star geometry generalizes the local algebra mechanism, not the entire old elliptic family.')
    for slug,a,b,guard in links:edge(slug,'t324-'+a,'t324-'+b,MAIN,guard)
    new['higher_cells'].append({'id':'t324-cell-specialization-spectrum-separator','rank':2,
      'incidence':['t324-e-specialization','t324-e-rdic','t324-e-spectral-analytic'],
      'status':'specialization/spectral comparison with retained metric and domain choices; not an equality of cohomology theories',
      'evidence':pin(MAIN),'guards':GUARDS})
    grammar=[];bycomp={c[0]:c for c in comp}
    for name,ins,out,slug,guards in spec['schemas']:
        p=bycomp[slug][2];exe=name in EXE
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory324['+name+']',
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
        typed={'carrier':'Theory324/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':axes,'receiver_scope':scope}
        row={'schema':'Theory324Coordinate-v1','id':'coord-t324-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named marked carrier; no value-only identification','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity; target model distinguished from native cycle',
          'provenance':{**pin(r),'argument':pin(p),'adjudication':pin(MAIN)},'automatic_promotions':0,
          'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,r,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t324-'+target,r)
    pc=read(PARENT['coordinates']);cp='theory324-coordinate-delta-v2.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory324CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
      'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
      'parent_count':pc['target_count'],'new_count':len(coords),'target_count':pc['target_count']+len(coords),
      'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,'main_adjudicated':True,'automatic_promotions':0}
    cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory324/grammar-v2.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory324-projected-degeneration-native-relative-metric/v2',parent=PARENT['atlas'],
      work=FIRST_WORK+len(works)-1,grammar=CURRENT['grammar'],halo='halo-deltas/theory324/manifest.json',
      main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/theory324_search.py','backend':'apoly/theory324_live_search_current.py',
        'immutable_configuration':pin('theory324-current-config-v2.json'),'manual_snapshot':pin('theory324-search-manual-snapshot-v2.md'),
        'native_objects':pin('theory269-native-objects.json'),'reading_contracts':pin('theory273-reading-library-v1.json'),
        'default_review_registry':CURRENT['registry'],'supplied_native_rules':261,'supplied_native_interfaces':273,
        'literal_catalogue_objects':54,'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':FIRST_WORK,'last':FIRST_WORK+len(works)-1,'count':len(works),'records':wr,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      residual_transitions=list(old.get('residual_transitions',[]))+[
        {'id':'T324-transition-rdic','previous':'T323-RESIDUAL-rdic','kind':'partial-discharge','evidence':pin('theory324-rdic.md'),'remaining':'all other singular weights and arbitrary coupled matching remain'},
        {'id':'T324-transition-specialization','previous':'T323-RESIDUAL-specialization','kind':'partial-discharge','evidence':pin('theory324-specialization.md'),'remaining':'all-rank finite-flat star family supplied; uniform metric/trace transport still requires named data'},
        {'id':'T324-transition-fold','previous':'T323-RESIDUAL-fold','kind':'separator-and-new-comparison','evidence':pin('theory324-fold.md'),'remaining':'native algebraic relative gauges supplied; old shifted filtration unchanged and global categorical requirements remain'},
        {'id':'T324-transition-Hodge','previous':'T323-RESIDUAL-Hodge','kind':'changed-receiver','evidence':pin('theory324-hodge.md'),'remaining':'nearby projected boundary and residue bound one supplied; effective remainder/radius and native octic correspondence remain'}],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory324-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory324-corpus.json'),'authority':'selected source passages only'})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory324/atlas-v2/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory324-publication-v2.json']=json_data({'schema':'Theory324Publication-v2',
      'specification':pin(SPEC),'publisher':pin('apoly/theory324_publish_v2.py'),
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

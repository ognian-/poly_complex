"""Main-only append-only publication after independent receiver reviews."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory283_live_search_current import CURRENT as PARENT
from theory284_live_search_current import CURRENT

MAIN='theory284-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'retain coefficient, carrier, domain, action, orientation, grading and native realization',
 'source similarity and matching sorts do not bind records to native inputs',
 'finite checks, written proofs, source authority and formal kernels remain distinct']
SPEC=json.loads((ROOT/'theory284-publication-spec.json').read_text())
COMP=SPEC['components'];WORKS=SPEC['works']
SCHEMAS=[s[:4] for s in SPEC['schemas']]
SCOPED_GUARDS={s[0]:s[4] for s in SPEC['schemas']}

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,_,_,_ in COMP}|{r for _,_,_,r,_,_ in COMP}
    paths|={MAIN,'theory284-current-config.json','theory284-search-manual-snapshot.md','theory284-search-probes-001.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    outputs={};works=[]
    for n,(title,p) in enumerate(WORKS,39249):
        ep=f'evidence/Theory284-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory284WorkEvidence-v1','work':n,'title':title,'source':pin(p),
          'main_adjudication':pin(MAIN),'authority':'fine-grained recovery address; not an additional theorem','automatic_promotions':0})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{p}]({p}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate derivations.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    new={c:[] for c in COLS}
    def node(slug,title,p,**kw):
        rid='t284-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory284',
          'carrier':p,'receiver':title,'evidence':pin(p),'status':'main-adjudicated scoped record',
          'fiber':{'carrier':p,'grading':'address rank, not chain degree or trace dimension'},
          'semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,p,extra_guards=None):
        new['edges'].append({'id':'t284-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(p),'guards':GUARDS+(extra_guards or []),'automatic_promotions':0})
    center=node('theory','Native products, projected algebraicity and delayed transport',MAIN)
    for slug,title,p,r,lines,debt in COMP:
        rid=node(slug,title,p,scoped_receipt=pin(r),mathematical_lineages=lines);edge(slug,rid,center,p)
        new['proof_routes'].append({'id':'T284-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':p,'receiver':title,'evidence':pin(p),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T284-RESIDUAL-'+slug,'carrier':rid,'observer':'named receiver-local residual',
          'kernel':debt,'zero_means':'named native obligation actually proved','status':'open','guards':GUARDS,'automatic_promotions':0})
    for slug in ['hodge','solid','spectral','AC','mellin','search']:
        p=next(c[2] for c in COMP if c[0]==slug)
        edge('inherited-'+slug,'t283-'+slug,'t284-'+slug,p)
    edge('support-versus-admissibility','t284-hodge','t284-cycles',MAIN,['Different actual carriers; support descent is not a cubical moving theorem.'])
    edge('ordered-transport','t284-mellin','t284-spectral',MAIN,['Shared transport mechanism, not identification of measures or a finite gamma packet.'])
    edge('positive-pole-correction','t284-search','t284-mellin','theory284-search-proof.md',['Manual factor recurrence; no record-to-constructor binding.'])
    edge('supplied-first-response','t284-native','t284-spectral','theory284-native.md')
    for slug,inc,p in [('boundary-coherence',['hodge','cycles','halo'],MAIN),('native-composition',['solid','corpus'],MAIN),('ordered-observers',['mellin','spectral','formal'],MAIN),('manual-binding',['search','native','policy'],MAIN)]:
        new['higher_cells'].append({'id':'t284-cell-'+slug,'rank':2,'incidence':['t284-e-'+i for i in inc],
          'evidence':pin(p),'guards':GUARDS,'status':'guarded relationship diagram, not equality of distinct receivers'})
    comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    grammar=[]
    for name,ins,out,target in SCHEMAS:
        p=comp[target][0];exe=name=='FramedFirstResponseExact'
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory284['+name+']','arity':len(ins),
          'input_sorts':ins,'output_sort':out,'guards':GUARDS+SCOPED_GUARDS[name],'status':'reviewed supplied instance' if exe else ('reviewed procedural schema' if name=='OrderedSourceRoleReview' else 'main-reviewed mathematical schema'),
          'semantic_executable':exe,'executor':'framed-first-response-exact' if exe else None,'evidence':p,'receipt':pin(p),
          'native_binding':'explicit literal bounded input only; no source casting','automatic_promotions':0})
    specs=SPEC['coordinates']
    coords=[]
    for slug,values,labels,target,kind,scope in specs:
        p,r=comp[target];shape=[len(values)]
        typed={'carrier':'Theory284/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope}
        row={'schema':'Theory284Coordinate-v1','id':'coord-t284-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named guarded quantities, not value-only equivalence','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity or symbolic formula','provenance':{**pin(r),'argument':pin(p),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,r,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t284-'+target,r)
    pc=read(PARENT['coordinates']);cp='theory284-coordinate-delta.jsonl';raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory284CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory284/grammar.jsonl';raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']};assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory284-native-extension/v1',parent=PARENT['atlas'],work=39248+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory284/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory284_live_search_current.py',
        'immutable_configuration':pin('theory284-current-config.json'),'manual_snapshot':pin('theory284-search-manual-snapshot.md'),
        'native_objects':pin('theory269-native-objects.json'),'reading_contracts':pin('theory273-reading-library-v1.json'),
        'default_review_registry':CURRENT['registry'],'supplied_native_rules':87,'supplied_native_interfaces':93,
        'literal_catalogue_objects':54,'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39249,'last':39248+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory284-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory284-corpus.json'),'authority':'selected source scope, not whole-paper certification'})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory284/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),
      'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory284-publication.json']=json_data({'schema':'Theory284Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'new_counts':overlay['new_counts'],'work_count':len(WORKS),'coordinate_count':cm['target_count']},flush=True)

if __name__=='__main__':build()

"""Main-only append-only publication after independent receiver reviews."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory293_live_search_current import CURRENT as PARENT
from theory294_live_search_current import CURRENT

MAIN='theory294-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'retain coefficient, carrier, domain, action, orientation, grading and native realization',
 'source similarity and matching sorts do not bind records to native inputs',
 'finite checks, written proofs, source authority and formal kernels remain distinct']
EXECUTORS={'CalibratedCycleInverseExact':'calibrated-cycle-inverse-exact','OcticProjectivePeriodExact':'octic-projective-period-exact','SpectralFoldLeakageExact':'spectral-fold-leakage-exact','CochainComparisonFiveExact':'cochain-comparison-five-exact','GammaProductHeatExact':'gamma-product-heat-exact'}
SPEC=json.loads((ROOT/'theory294-publication-spec.json').read_text())
COMP=SPEC['components'];WORKS=SPEC['works']
SCHEMAS=[s[:4] for s in SPEC['schemas']]
SCOPED_GUARDS={s[0]:s[4] for s in SPEC['schemas']}

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,_,_,_ in COMP}|{r for _,_,_,r,_,_ in COMP}
    paths|={MAIN,'theory294-current-config.json','theory294-search-manual-snapshot.md','theory294-native-probes-final.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    outputs={};works=[]
    for n,(title,p) in enumerate(WORKS,39629):
        ep=f'evidence/Theory294-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory294WorkEvidence-v1','work':n,'title':title,'source':pin(p),
          'main_adjudication':pin(MAIN),'authority':'fine-grained recovery address; not an additional theorem','automatic_promotions':0})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{p}]({p}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate derivations.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    new={c:[] for c in COLS}
    def node(slug,title,p,**kw):
        rid='t294-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory294',
          'carrier':p,'receiver':title,'evidence':pin(p),'status':'main-adjudicated scoped record',
          'fiber':{'carrier':p,'grading':'address rank, not chain degree or trace dimension'},
          'semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,p,extra_guards=None):
        new['edges'].append({'id':'t294-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(p),'guards':GUARDS+(extra_guards or []),'automatic_promotions':0})
    center=node('theory','Curved Hodge germs, projective Fox-H and spectral native residuals',MAIN)
    for slug,title,p,r,lines,debt in COMP:
        rid=node(slug,title,p,scoped_receipt=pin(r),mathematical_lineages=lines);edge(slug,rid,center,p)
        new['proof_routes'].append({'id':'T294-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':p,'receiver':title,'evidence':pin(p),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T294-RESIDUAL-'+slug,'carrier':rid,'observer':'named receiver-local residual',
          'kernel':debt,'zero_means':'named native obligation actually proved','status':'open','guards':GUARDS,'automatic_promotions':0})
    for slug in ['hodge','solid','work2','spectral','AC','mellin','coherence','search']:
        p=next(c[2] for c in COMP if c[0]==slug)
        edge('inherited-'+slug,'t293-'+slug,'t294-'+slug,p)
    for slug,a,b,guard in [
      ('local-native-lifting','circulation','work2','Native path transport does not supply cubical admissibility; actual Work2 filler is separately proved.'),
      ('history-coherence','circulation','coherence','Directed history comparison and higher cochain maps have different carriers; arity is not cell dimension.'),
      ('positive-Mellin-spectrum','mellin','spectral','Actual Gamma product and projective octic adapters share an integral; their receivers are not identified.'),
      ('native-coefficient-relations','solid','work2','Native relations precede receiver detection; same effectivity discipline, not same algebra.'),
      ('special-cycle-feedback','hodge','search','Actual calibrated residue column supplies a bounded inverse, not arbitrary Betti rationality.'),
      ('fold-automata','circulation','AC','Lift-state histories model native proof recovery; no AC quotient shortcut is automatically legal.'),
      ('constructed-versus-observed','spectral','circulation','Exact visible heat transport can hide native filling and integral torsion.'),
      ('fifth-map-ETP','coherence','search','Higher comparison does not transport strict magma equations.'),
      ('native-services','native','search','Explicit literal inputs only; no automatic source casting.')]:
        edge(slug,'t294-'+a,'t294-'+b,MAIN,[guard])
    new['proof_routes'].append({'id':'T294-SCOPED-RESIDUAL-RESOLUTIONS',
      'role':'append-only scoped discharge ledger','evidence':pin(MAIN),'automatic_promotions':0,
      'resolutions':[
        {'source':'T293-RESIDUAL-hodge','resolved':'exact two-parameter marked germ classification; calibrated rank4 inverse; low-degree unprojected period kernel','retained':'cycles on curved branches and exact integral lattice'},
        {'source':'T293-RESIDUAL-solid','resolved':'native unit association together with left-L independence and series nonabsorption','retained':'whole completion and continuous solid comparison'},
        {'source':'T293-RESIDUAL-work2','resolved':'native products, closed secondary W and explicit boundary2W','retained':'W may already bound; old primitive Z not filled'},
        {'source':'T293-RESIDUAL-circulation','resolved':'relative comparison-fibre obstruction, sufficient finite pasting lift and exact spectral leakage','retained':'global higher native enrichment'},
        {'source':'T293-RESIDUAL-coherence','resolved':'actual f5 inverse, length5 bar and sphere gluing','retained':'sixth residual and all-arity comparisons'},
        {'source':'T293-RESIDUAL-mellin','resolved':'actual projective octic ratio and positive independent Gamma product','retained':'absolute integral period matrix and native curved cycle producer'}]})
    prior_residuals={r['id']:r for r in old['residual_signatures']}
    for resolution in new['proof_routes'][-1]['resolutions']:
        resolution['scoped_advance']=resolution.pop('resolved')
        source=prior_residuals[resolution['source']]
        resolution['inherited_kernel_unchanged']=deepcopy(source['kernel'])
        resolution['inherited_status_unchanged']=source['status']
        resolution['whole_inherited_residual_discharged']=False
    for slug,inc in [('native-history',['circulation','work2','coherence']),('constructed-observer',['mellin','spectral','hodge']),('review-boundary',['search','native','halo','policy'])]:
        new['higher_cells'].append({'id':'t294-cell-'+slug,'rank':2,'incidence':['t294-e-'+i for i in inc],
          'evidence':pin(MAIN),'guards':GUARDS,'status':'guarded relationship diagram, not equality of receivers'})
    comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    grammar=[]
    for name,ins,out,target in SCHEMAS:
        p=comp[target][0];exe=name in EXECUTORS
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory294['+name+']','arity':len(ins),
          'input_sorts':ins,'output_sort':out,'guards':GUARDS+SCOPED_GUARDS[name],'status':'reviewed supplied instance' if exe else ('reviewed procedural schema' if name=='NativeConstructionFeedback' else 'main-reviewed mathematical schema'),
          'semantic_executable':exe,'executor':EXECUTORS.get(name),'evidence':p,'receipt':pin(p),
          'native_binding':'explicit literal bounded input only; no source casting','automatic_promotions':0})
    specs=SPEC['coordinates']
    coords=[]
    for slug,values,labels,target,kind,scope in specs:
        p,r=comp[target];shape=[len(values)]
        typed={'carrier':'Theory294/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope}
        row={'schema':'Theory294Coordinate-v1','id':'coord-t294-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named guarded quantities, not value-only equivalence','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity or symbolic formula','provenance':{**pin(r),'argument':pin(p),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,r,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t294-'+target,r)
    pc=read(PARENT['coordinates']);cp='theory294-coordinate-delta.jsonl';raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory294CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory294/grammar.jsonl';raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']};assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory294-native-higher-realization/v1',parent=PARENT['atlas'],work=39628+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory294/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory294_live_search_current.py',
        'immutable_configuration':pin('theory294-current-config.json'),'manual_snapshot':pin('theory294-search-manual-snapshot.md'),
        'native_objects':pin('theory269-native-objects.json'),'reading_contracts':pin('theory273-reading-library-v1.json'),
        'default_review_registry':CURRENT['registry'],'supplied_native_rules':118,'supplied_native_interfaces':124,
        'literal_catalogue_objects':54,'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39629,'last':39628+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory294-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory294-corpus.json'),'authority':'selected source scope, not whole-paper certification'})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory294/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),
      'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory294-publication.json']=json_data({'schema':'Theory294Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'new_counts':overlay['new_counts'],'work_count':len(WORKS),'coordinate_count':cm['target_count']},flush=True)

if __name__=='__main__':build()

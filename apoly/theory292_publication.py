"""Main-only append-only publication after independent receiver reviews."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory291_live_search_current import CURRENT as PARENT
from theory292_live_search_current import CURRENT

MAIN='theory292-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'retain coefficient, carrier, domain, action, orientation, grading and native realization',
 'source similarity and matching sorts do not bind records to native inputs',
 'finite checks, written proofs, source authority and formal kernels remain distinct']
EXECUTORS={'UnequalSlopeGammaExact':'unequal-slope-gamma-exact','OcticProjectionExact':'octic-orthogonal-projection-exact','GluedTransferFiveExact':'glued-transfer-five-exact','CochainComparisonThreeExact':'cochain-comparison-three-exact'}
SPEC=json.loads((ROOT/'theory292-publication-spec.json').read_text())
COMP=SPEC['components'];WORKS=SPEC['works']
SCHEMAS=[s[:4] for s in SPEC['schemas']]
SCOPED_GUARDS={s[0]:s[4] for s in SPEC['schemas']}

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,_,_,_ in COMP}|{r for _,_,_,r,_,_ in COMP}
    paths|={MAIN,'theory292-current-config.json','theory292-search-manual-snapshot.md','theory292-native-probes.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    outputs={};works=[]
    for n,(title,p) in enumerate(WORKS,39548):
        ep=f'evidence/Theory292-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory292WorkEvidence-v1','work':n,'title':title,'source':pin(p),
          'main_adjudication':pin(MAIN),'authority':'fine-grained recovery address; not an additional theorem','automatic_promotions':0})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{p}]({p}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate derivations.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    new={c:[] for c in COLS}
    def node(slug,title,p,**kw):
        rid='t292-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory292',
          'carrier':p,'receiver':title,'evidence':pin(p),'status':'main-adjudicated scoped record',
          'fiber':{'carrier':p,'grading':'address rank, not chain degree or trace dimension'},
          'semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,p,extra_guards=None):
        new['edges'].append({'id':'t292-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(p),'guards':GUARDS+(extra_guards or []),'automatic_promotions':0})
    center=node('theory','Algebraic complements, compatible towers and repaired native lifts',MAIN)
    for slug,title,p,r,lines,debt in COMP:
        rid=node(slug,title,p,scoped_receipt=pin(r),mathematical_lineages=lines);edge(slug,rid,center,p)
        new['proof_routes'].append({'id':'T292-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':p,'receiver':title,'evidence':pin(p),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T292-RESIDUAL-'+slug,'carrier':rid,'observer':'named receiver-local residual',
          'kernel':debt,'zero_means':'named native obligation actually proved','status':'open','guards':GUARDS,'automatic_promotions':0})
    for slug in ['hodge','solid','spectral','AC','mellin','search']:
        p=next(c[2] for c in COMP if c[0]==slug)
        edge('inherited-'+slug,'t291-'+slug,'t292-'+slug,p)
    edge('ordered-transport','t292-mellin','t292-spectral',MAIN,['Shared finite-response/jet mechanism, not identification of spectral measures with a Gamma packet.'])
    edge('paid-mechanisms','t292-search','t292-AC',MAIN,['Construction feedback is not AC completeness or a global ranking gain.'])
    edge('cocycle-middle-object','t292-solid','t292-search',MAIN,['Compatible native ordinary tower is proved; finite Q table services remain distinct.'])
    edge('complete-observer-family','t292-hodge','t292-spectral',MAIN,['Actual flat Hodge obstruction and noise-bounded addressed recovery retain distinct receivers and hypotheses.'])
    edge('supplied-contour-service','t292-native','t292-mellin','theory292-native.md')
    edge('supplied-path-service','t292-native','t292-search','theory292-native.md')
    edge('actual-cycle-construction','t292-cycles','t292-hodge',MAIN,['Phase and tilted-family attempts remain scoped; flat-family rank2 bound does not decide special fibres.'])
    edge('rational-assembly','t292-coherence','t292-cycles',MAIN,['Integral image, rational span and geometric provenance remain separate.'])
    edge('ETP-interpretation-debt','t292-etp','t292-coherence',MAIN,['Actual higher AW-Whitney comparison through arity3 is not a strict magma isomorphism.'])
    edge('integral-filler-obstruction','t292-work2','t292-coherence',MAIN,['Exact class order2 over C; repaired cubical chains retain residuals and do not explicitly fill2Z.'])
    edge('very-general-Hodge','t292-hodge','t292-generic',MAIN,['Countable exceptional parameters; only rational e-sector of this family.'])
    edge('own-image-assembly','t292-assembly','t292-cycles','theory292-coherence-assembly.md',['Actual de Rham projector retains complement; not rational Betti certification or old projected-boundary target.'])
    edge('native-higher-detection','t292-solid','t292-work2',MAIN,['Nonzero detector separates an actual filtration/boundary; the receivers are different.'])
    new['proof_routes'].append({'id':'T292-SCOPED-RESIDUAL-RESOLUTIONS',
      'role':'append-only scoped discharge ledger','evidence':pin(MAIN),'automatic_promotions':0,
      'resolutions':[
        {'source':'T291-RESIDUAL-solid','resolved':'compatible ordinary receiver tower and faithful one-variable formal series',
         'retained':'solid comparison, native faithfulness and native conormal relations'},
        {'source':'T291-RESIDUAL-cycles','resolved':'phase-family dependence and bounded tilted-factor obstruction',
         'retained':'special-fibre algebraic classes and complete repaired/even native fillings'},
        {'source':'T291-RESIDUAL-hodge','resolved':'actual orthogonal complement, limiting flag and maximal flat real H22 plane',
         'retained':'special-fibre Hodge loci, integral saturation and full benchmark'},
        {'source':'T291-RESIDUAL-work2','resolved':'exact integral order2 over C and explicit modified-lift doubling homotopy',
         'retained':'explicit cubical filler of2Z; other coefficient scopes'}]})
    edge('graded-constructions','t292-coherence','t292-solid',MAIN,['Chain degree, arity, ideal order and trace rank are distinct.'])
    for slug,inc,p in [('filtered-obstruction',['hodge','halo'],MAIN),('native-composition',['solid','corpus'],MAIN),('ordered-observers',['mellin','spectral','formal'],MAIN),('manual-binding',['search','native','policy'],MAIN)]:
        new['higher_cells'].append({'id':'t292-cell-'+slug,'rank':2,'incidence':['t292-e-'+i for i in inc],
          'evidence':pin(p),'guards':GUARDS,'status':'guarded relationship diagram, not equality of distinct receivers'})
    comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    grammar=[]
    for name,ins,out,target in SCHEMAS:
        p=comp[target][0];exe=name in EXECUTORS
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory292['+name+']','arity':len(ins),
          'input_sorts':ins,'output_sort':out,'guards':GUARDS+SCOPED_GUARDS[name],'status':'reviewed supplied instance' if exe else ('reviewed procedural schema' if name=='NativeConstructionFeedback' else 'main-reviewed mathematical schema'),
          'semantic_executable':exe,'executor':EXECUTORS.get(name),'evidence':p,'receipt':pin(p),
          'native_binding':'explicit literal bounded input only; no source casting','automatic_promotions':0})
    specs=SPEC['coordinates']
    coords=[]
    for slug,values,labels,target,kind,scope in specs:
        p,r=comp[target];shape=[len(values)]
        typed={'carrier':'Theory292/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope}
        row={'schema':'Theory292Coordinate-v1','id':'coord-t292-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named guarded quantities, not value-only equivalence','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity or symbolic formula','provenance':{**pin(r),'argument':pin(p),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,r,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t292-'+target,r)
    pc=read(PARENT['coordinates']);cp='theory292-coordinate-delta.jsonl';raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory292CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory292/grammar.jsonl';raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']};assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory292-native-higher-realization/v1',parent=PARENT['atlas'],work=39547+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory292/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory292_live_search_current.py',
        'immutable_configuration':pin('theory292-current-config.json'),'manual_snapshot':pin('theory292-search-manual-snapshot.md'),
        'native_objects':pin('theory269-native-objects.json'),'reading_contracts':pin('theory273-reading-library-v1.json'),
        'default_review_registry':CURRENT['registry'],'supplied_native_rules':109,'supplied_native_interfaces':115,
        'literal_catalogue_objects':54,'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39548,'last':39547+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory292-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory292-corpus.json'),'authority':'selected source scope, not whole-paper certification'})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory292/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),
      'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory292-publication.json']=json_data({'schema':'Theory292Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'new_counts':overlay['new_counts'],'work_count':len(WORKS),'coordinate_count':cm['target_count']},flush=True)

if __name__=='__main__':build()

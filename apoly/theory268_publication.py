"""Main-adjudicated append-only atlas, grammar, coordinates and work recovery."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory267_live_search import CURRENT as PARENT
from theory268_live_search import CURRENT
from theory268_search import RULES

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory268-main-integration.md'
GUARDS=['automatic_promotions=0; main receiver-local admission',
 'source visibility and historical authority do not bind actual mathematical inputs',
 'retain carrier, coefficients, degree, domain, branch, orientation, variance and realization',
 'bounded refusal is not nonexistence; retain controls and alternative arguments']
COMPONENTS=[
 ('interior','Actual octic line-interior semistable model','theory268-hodge.md','theory268-hodge.json',
  'Eight endpoints, global extension, joined boundary and contraction survival remain.'),
 ('fan','All-m integral projective quotient fan','theory268-hodge.md','theory268-hodge-independent-review.json',
  'Specified lattice and monomial; finite checker m<=32, geometric proof separately all m.'),
 ('outer','Natural outer completion-defect triangle','theory268-solid.md','theory268-solid.json',
  'Uniform eventual cohomological upper bound controls exchange; arbitrary upper-unbounded towers remain.'),
 ('denominators','Global rowwise and coefficientwise denominator separation','theory268-solid.md','theory268-solid-independent-review.json',
  'E-acyclic localization defect is not the E-local completion defect; no perfectoid receiver.'),
 ('transport','Paid native row transport and witnessed fold lift','theory268-ac.md','theory268-ac-transport-review.json',
  'Ordered fixed-rank relators and native witnesses; final alignment is paid.'),
 ('spectral','Prospective exact finite heat comparison','theory268-ac.md','theory268-ac.json',
  'No all-in speedup, whole-lineage holdout or fold advantage on the frozen panel.'),
 ('orientation','Capped-feasibility separator for orbit dominance','theory268-ac-independent-review.md','theory268-ac-independent-review.json',
  'Retain orientation-sensitive labels; post-freeze exploratory control is not a prospective holdout.'),
 ('formal','Four checked toric arithmetic kernels','env-lean/EnvLean/Theory268Toric.lean','theory268-lean-validation.json',
  'Formal arithmetic only; not formal algebraic geometry or checker correctness.'),
 ('native','Four new explicit native interfaces','theory268-search.md','theory268-search.json',
  'Supplied operands and exact guards; not all atlas records are executable.'),
 ('manual','Maintained search operator and current-data federation','theory268-search-manual-snapshot.md','theory268-search-config.json',
  'Current maintained files may evolve; archived snapshots preserve historical behavior.'),
 ('retrieval','Frozen role-portfolio source adjudication','theory268-retrieval-review.md','theory268-retrieval-independent-review.json',
  'Lexical roles are proposal hints only; mixed source leads, no installed ranking improvement.'),
 ('corpus','Pinned source foundations and orthogonal review','theory268-hodge-source-review.md','theory268-corpus.json',
  'Read-only mirror; source hypotheses do not automatically prove local receiver claims.'),
 ('policy','Canonical typed trajectories and closed learning gate','theory268-policy.md','theory268-policy.json',
  'Three correlated families, no temporal or lineage holdout; no training or learned superiority.'),
 ('halo','Fresh blind and conditioned benchmark halo','theory268-conditioned-halo.md','theory268-conditioned-halo.json',
  'All fifteen hard obligations remain open.')]
WORKS=[
 ('Baseline and extended frontier','theory268-plan.md'),
 ('Fresh blind benchmark halo','theory268-blind-halo.md'),
 ('Semistable source hypotheses','theory268-hodge-source-review.md'),
 ('Weighted charts with varying eta','theory268-hodge.md'),
 ('Integral quotient-fan resolution','theory268-hodge.json'),
 ('Compatible convex support and projectivity','theory268-hodge.md'),
 ('Actual octic common interior chart','theory268-hodge.md'),
 ('Independent all-m proof reconstruction','theory268-hodge-independent-review.md'),
 ('Selective formal toric arithmetic','env-lean/EnvLean/Theory268Toric.lean'),
 ('Solid source upper-bound hypotheses','theory268-solid-source-review.md'),
 ('Natural outer-defect triangle','theory268-solid.md'),
 ('Growing noncompact coefficient tower','theory268-solid.md'),
 ('Three denominator receivers','theory268-solid.json'),
 ('Independent coefficient-defect review','theory268-solid-independent-review.md'),
 ('Paid row permutation and costs','theory268-ac.md'),
 ('Cost-aware naturality and path lifting','theory268-ac-transport-review.json'),
 ('Frozen finite spectral experiment','theory268-ac-freeze.json'),
 ('Literal versus folded heat outcomes','theory268-ac.json'),
 ('Independent exact-target orientation separator','theory268-ac-independent-review.md'),
 ('Main mathematical admission','theory268-mathematical-admission.md'),
 ('Four guarded native constructors','theory268-search.md'),
 ('Frozen control deck and native outcomes','theory268-search.json'),
 ('Independent malformed-input and forgery attacks','theory268-search-independent-review.md'),
 ('Operational search manual snapshot','theory268-search-manual-snapshot.md'),
 ('Explicit current search configuration','theory268-search-config.json'),
 ('Prospective role retrieval and source review','theory268-retrieval-review.md'),
 ('Independent retrieval receiver adjudication','theory268-retrieval-independent-review.md'),
 ('Read-only corpus and orthogonal surprise','theory268-corpus.json'),
 ('Family-grouped verifier trajectories','theory268-policy.md'),
 ('Conditioned four-client halo','theory268-conditioned-halo.md'),
 ('Current atlas grammar coordinate admission',MAIN)]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    works=[]
    for n,(title,path) in enumerate(WORKS,38764):
        ep=f'evidence/Theory268-work-{n}-v1.json';wp=f'work-{n}.md'
        install(ep,json_data({'schema':'Theory268WorkEvidence-v1','work':n,'title':title,
          'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
          'authority':'recovery unit inherits source scope, not an additional theorem'}))
        install(wp,(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Pinned evidence]({ep}).\n\n'
          'Preserve receiver guards, authority distinctions and alternate paths.\n').encode())
        works.append({'work':n,**pin(wp),'evidence':pin(ep)})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS};outputs={}
    def node(slug,title,path,**extra):
        rid='t268-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory268',
          'carrier':path,'receiver':title,'evidence':pin(path),
          'fiber':{'carrier':path,'grading':'address rank, not chain or real rank'},
          'status':'main-adjudicated scoped record','automatic_promotions':0,**extra});return rid
    def edge(slug,a,b,path,kind='scoped-component'):
        rid='t268-e-'+slug;new['edges'].append({'id':rid,'source':a,'target':b,'kind':kind,
          'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0});return rid
    center=node('theory','Retained geometry and operational search',MAIN)
    for slug,title,path,receipt,debt in COMPONENTS:
        rid=node(slug,title,path,native_receipt=pin(receipt),semantic_executable=False)
        edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T268-ROUTE-'+slug,'role':'full-argument-or-scoped-review',
          'carrier':path,'receiver':title,'evidence':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T268-RESIDUAL-'+slug,'carrier':rid,'observer':'receiver-local boundary',
          'kernel':debt,'zero_means':'verify missing native data, not observer resemblance','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,name,path in [
      ('t267-octic-strata','t268-interior','actual-interior-construction','theory268-hodge.md'),
      ('t267-support-loss','t268-interior','retained-contraction-debt','theory268-hodge.md'),
      ('t268-fan','t268-interior','projective-local-realization','theory268-hodge.md'),
      ('t267-solid','t268-outer','controlled-outer-exchange','theory268-solid.md'),
      ('t267-coefficients','t268-denominators','denominator-receiver-refinement','theory268-solid.md'),
      ('t267-ac','t268-transport','paid-fixed-frame-transport','theory268-ac.md'),
      ('t267-spectral','t268-spectral','prospective-costed-guide','theory268-ac.md'),
      ('t268-transport','t268-orientation','lift-versus-capped-dominance','theory268-ac-independent-review.md'),
      ('t268-spectral','t268-orientation','postfreeze-hostile','theory268-ac-independent-review.md'),
      ('t267-search','t268-native','new-literal-receivers','theory268-search.md')]:edge(name,a,b,path,name)
    for slug,parts,path in [('interior-model',['fan','interior','formal'],'theory268-hodge.md'),
      ('outer-defect',['outer','denominators'],'theory268-solid.md'),
      ('paid-fold',['transport','spectral','orientation'],'theory268-ac-independent-review.md'),
      ('operative-search',['manual','native','retrieval'],'theory268-search.md')]:
        new['higher_cells'].append({'id':'t268-cell-'+slug,'rank':2,'incidence':['t268-e-'+p for p in parts],
          'evidence':pin(path),'guards':GUARDS,'status':'guarded mechanism diagram, not equality or a chain boundary'})
    grammar=[]
    for rule in RULES:
        api={'path':'apoly/theory268_search.py','kind':'native-constructor-rule','rule':rule.name,
          'input_sorts':list(rule.inputs),'output_sort':rule.output,
          'requires':'actual named operands, independent goal and exact checks'}
        rid=node('native-'+rule.name,rule.name,'theory268-search.md',manual_native_api=api,semantic_executable=False)
        edge('native-'+rule.name,rid,'t268-native','theory268-search.md','explicit-native-interface')
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory268['+rule.name+']','arity':len(rule.inputs),
          'input_sorts':list(rule.inputs),'output_sort':rule.output,'guards':GUARDS,
          'status':'guarded native API','semantic_executable':False,'executor':None,'manual_native_api':api,
          'evidence':'theory268-search.md','receipt':pin('theory268-search.json'),'automatic_promotions':0})
    specs=[
      ('fan4',[4,7,10,1],['quotient_lattice_index','rays','regular_maximal_cones','max_R_multiplicity'],'fan','ExactToricFanProfile'),
      ('interior',[16,128,8],['covered_line_interiors','included_distinguished_points','excluded_endpoints'],'interior','SameFamilyResolutionCoverage'),
      ('AC-graph',[3241,7092,1629,11],['vertices','simple_edges','swap_orbits','max_degree'],'spectral','FiniteHeatGuideProfile'),
      ('AC-costs',[786,632,632,274,284,284,45374],['symbolic_calls','literal_heat_calls','folded_heat_calls','symbolic_work','literal_heat_work','folded_heat_work','guide_native_calls'],'spectral','FrozenCostComparison'),
      ('orientation',[3,3,2,5,56,840],['atom_cap','literal_certificate_atoms','wrong_orientation_atoms','chosen_alignment_atoms','literal_calls','folded_calls'],'orientation','ExactCappedFeasibilitySeparator'),
      ('native',[7,1,3,1,1,15],['constructed','obstructed','no_certificate','budget_stop','unresolved_input','callback_calls'],'native','FrozenNativeControlOutcomes')]
    comp={s:(p,r) for s,_,p,r,_ in COMPONENTS};coords=[]
    for slug,values,labels,target,kind in specs:
        path,receipt=comp[target];typed={'carrier':'Theory268/'+slug,'coefficient':'Z','coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}]};shape=[len(values)]
        row={'schema':'Theory268Coordinate-v1','id':'coord-t268-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named receiver and exact ordered quantities; no value-only equivalence','exact':True,
          'guards':GUARDS,'authority':'main-adjudicated exact scoped quantity',
          'provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},'automatic_promotions':0,
          'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t268-'+target,receipt,'typed-coordinate-address')
    pc=read(PARENT['coordinates']);cp='theory268-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory268CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory268/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source']in ids and e['target']in ids for e in new['edges'])
    for c in COLS:assert len({r['id']for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay']);overlay.update(
      identifier='Coh_poly/Theory268-retained-geometry-operational-search/v1',parent=PARENT['atlas'],work=38763+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory268/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory268_live_search.py',
        'immutable_configuration':pin('theory268-search-config.json'),'manual_snapshot':pin('theory268-search-manual-snapshot.md'),
        'implementation_freeze':pin('theory268-search.json'),'native_objects':pin('theory268-native-objects.json'),
        'default_review_registry':CURRENT['registry'],'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':38764,'last':38763+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id']for r in new['residual_signatures']],
      new_counts={c:len(new[c])for c in COLS},global_counts={c:len(old[c])+len(new[c])for c in COLS},
      final_validation={'path':'theory268-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory268-corpus.json'),'authority':'source foundations; local proof separately main-admitted'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
      {'id':'T267-RESIDUAL-octic-strata','scope':'actual projective reduced-SNC model on all line interiors',
       'remaining':'eight endpoints, global extension and actual central support','evidence':'theory268-hodge.md'},
      {'id':'T267-RESIDUAL-solid','scope':'natural outer-defect triangle and upper-bounded exchange',
       'remaining':'unrestricted upper-unbounded towers and perfectoid realization','evidence':'theory268-solid.md'},
      {'id':'T267-RESIDUAL-spectral','scope':'paid native quotient lift and exact prospective finite heat comparison',
       'remaining':'orientation-sensitive capped dominance and useful all-in search gains','evidence':'theory268-ac-independent-review.md'}]
    target={**overlay,**{c:old[c]+new[c]for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n'for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory268/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory268-publication.json']=json_data({'schema':'Theory268Publication-v1','parent':{k:pin(v)for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists()or(ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'grammar':len(grammar),'coordinates':len(coords),'new':overlay['new_counts']})

if __name__=='__main__':build()

"""Main-authorized append-only publication; no historical record cast."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory264_live_search import CURRENT as PARENT
from theory265_live_search import CURRENT
from theory265_search import RULES

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory265-main-mathematics.md'
GUARDS=['automatic_promotions=0; main receiver-local adjudication required',
 'source-role interpretation is not mathematical proof or executable binding',
 'retain coefficient, carrier, ordered operands, degree, domain, topology and realization',
 'bounded refusal is not nonexistence; preserve full alternate derivations']
COMPONENTS=[
 ('semistable-surface','Projective semistable surface and local regulator','theory265-hodge.md','theory265-hodge.json',
  'Named family only; source-scoped regulator foundations. No octic join or classical Hodge proof.'),
 ('monodromy-detector','Supplied rational cokernel detector','theory265-hodge.md','theory265-hodge.json',
  'PN=0 is checked; generic matrix data supplies no Hodge or geometric realization. Zero may be inconclusive.'),
 ('cokernel-annihilator','Complete rational annihilator producer','theory265-inputs.md','theory265-hodge.json',
  'Finite rational matrices, dimension at most64; basis theorem retained separately from generic detector.'),
 ('solid','Integral solid completion and stationary realization','theory265-solid.md','theory265-solid.json',
  'Compact P, bounded quotient tower, finite-type B and source-scoped foundations; no arbitrary discrete-completion identification.'),
 ('denominator-family','Two strict denominator comparison defects','theory265-solid.md','theory265-solid.json',
  'Classifier covers the stated symbolic affine-exponent families; not arbitrary infinite-array decidability.'),
 ('sufficient-statistic','Coarsest lossless parameter-relative statistic','theory265-inputs.md','theory265-inputs.json',
  'Strict positivity, actual parameter map, carrier and ordered support; no ambient information preservation claim.'),
 ('restricted-fisher','Exact parameter-restricted Fisher comparison','theory265-inputs.md','theory265-inputs.json',
  'Finite positive exponential family, same actual support, exact rational input.'),
 ('ac-witness-introduction','Witnessed stable AC introduction and substitution','theory265-ac.md','theory265-ac-v3.json',
  'Literal free-group witness and native stable moves; no witness acquisition, unrestricted Tietze move or conjecture resolution.'),
 ('ac-polygon-realization','Embedded polygon to native AC certificate','theory265-ac.md','theory265-ac-v3.json',
  'Supplied checked convex polygon and boundary tree; rank at most8, no arbitrary presentation embedding.'),
 ('ac-lean','Selective group-identity formal kernel','env-lean/EnvLean/Theory265AC.lean','theory265-ac-v3.json',
  'Five group equations only; not formal verification of Python or all geometric arguments.'),
 ('search','Constructive missing-input search and feedback','theory265-search.md','theory265-search.json',
  'Independent supplied instances and exposed follow-up intervention; no universal discovery or policy advantage.'),
 ('source-review','Eighth disjoint source-role review','theory265-bulk-adjudication.md','adjudication/theory265/coverage-v1.json',
  'Historical role coverage is not theorem verification or generic executable binding.'),
 ('source-search','Historical source-memory contrast','theory265-source-search-review.md','theory265-source-search-runs.json',
  'Reused diagnostic questions at equal caps; source contacts require manual interpretation.'),
 ('corpus','Pinned source contracts and independent review','theory265-corpus-review.md','theory265-corpus-review.json',
  'Selective read-only source reading, not an exhaustive literature wave or reproof of foundations.'),
 ('policy','Verifier-constrained construction trajectory lane','theory265-policy.md','theory265-policy.json',
  'Correlated families, no new trained model and no claimed learned advantage.'),
 ('mechanisms','Reviewed missing-witness and comparison recipes','theory265-mechanisms.md','theory265-mechanisms.json',
  'Checked-instance hooks remain bounded; research recipes supply no target theorem or automatic binding.'),
 ('halo','Blind then conditioned standing clients','theory265-conditioned-halo.md','theory265-conditioned-halo.json',
  'All fifteen standing hard obligations remain open.')]

# Explicit recovery units, not independent theorem counts.
WORKS=[
 ('Baseline and inherited frontier','theory265-plan.md','Exact successor scope with nonclaims.'),
 ('Fresh blind benchmark pass','theory265-blind-halo.md','Four clients and fifteen gates checked before conditioning.'),
 ('Mirrored source contracts','theory265-corpus-review.md','Sasaki and solid hypotheses read at their exact receivers.'),
 ('Two plane models distinguished','theory265-hodge.md','Finite-flat multiplicity-two model is not the reduced semistable model.'),
 ('Projective component resolution','theory265-hodge.md','Ordered component blowups resolve all64 node pairs.'),
 ('Dual complex and boundary matrices','theory265-hodge.json','f=(36,160,128), ranks=(35,119), b=(1,6,9).'),
 ('Proper Chow boundary transport','theory265-hodge.md','Pushforward is64beta, with the R-unit norm accounted for.'),
 ('Odd monodromy projector','theory265-hodge.md','The whole monodromy image is annihilated, not only the class stabilized.'),
 ('Plane trace detector','theory265-hodge.md','Finite degree64 trace transports nonzero coinvariant detection.'),
 ('Decomposable local regulator','theory265-hodge.md','Admissibility and Kummer increment give nonzero local singularity.'),
 ('Monodromy-image hostile','theory265-hodge.json','A nonzero closed class can still lie in the monodromy image.'),
 ('Integral solid completion','theory265-solid.md','Compact product tensor commutes with the bounded quotient tower.'),
 ('Full stationary global sections','theory265-solid.md','The all-order completed fixture is realized without equating discrete and solid completions.'),
 ('Localization versus completion','theory265-solid.md','Coefficient denominator growth separates X from Y.'),
 ('Product versus localization','theory265-solid.md','Product-index denominator growth separates Y from Z.'),
 ('Symbolic denominator classifier','theory265-solid.json','Named affine exponent families carry exact all-index decisions.'),
 ('Coarsest sufficient coinput','theory265-inputs.md','Projected feature equality constructs the missing statistic.'),
 ('Parameter-relative information loss','theory265-inputs.json','Zero restricted loss can coexist with positive ambient loss.'),
 ('Complete annihilator coinput','theory265-inputs.md','All left-nullspace rows supply a complete linear detector.'),
 ('Normal-closure witness compilation','theory265-ac.md','Every supplied factor compiles to charged native atoms.'),
 ('Guarded stable introduction','theory265-ac.md','The defining relator is introduced only after a free-group witness check.'),
 ('Addressed occurrence substitutions','theory265-ac.md','Both signed replacements retain conjugators and helper restoration.'),
 ('Singleton elimination','theory265-ac.md','All other occurrences are cleared before legal deletion.'),
 ('Polygon geometry receiver','theory265-ac.md','Exact convexity, incidence, area and cyclic rotations are checked.'),
 ('Dual-tree AC bounds','theory265-ac.md','7m-5 atoms and stated peak/work bounds hold in the polygon class.'),
 ('Geometric versus atomic experiment','theory265-ac-v3.json','Seven supplied geometries certify; five atomic searches exhaust their budgets.'),
 ('Selective Lean equations','env-lean/EnvLean/Theory265AC.lean','Five group identities, no campaign-wide formalization claim.'),
 ('Independent receiver reconstruction','theory265-independent-review.md','Alternate order, source conditions and frozen instances reviewed.'),
 ('Native guard and pin repairs','theory265-native-review.md','Malformed polygon rejection and transitive static source pins repaired.'),
 ('Independent search requests','theory265-search.json','Twelve frozen requests keep mathematical and budget outcomes separate.'),
 ('Producer feedback interventions','theory265-search.md','Budget continuation and a complete detector are post-key actions.'),
 ('Trajectory readiness','theory265-policy.md','Pinned traces retain family dependence and a closed training gate.'),
 ('Eighth disjoint source frame','adjudication/theory265/selection-frame-v1.json','27,987 selected occurrences exclude the prior195,933.'),
 ('Shared role-contract adjudication','theory265-bulk-adjudication.md','Exact source roles, not renewed theorem claims.'),
 ('Individual exception judgments','theory265-bulk-exception-review.json','Malformed declarations and unresolved source bindings stay visible.'),
 ('Coordinate meaning review','theory265-bulk-coordinate-review.json','Capability indices, dimensions, counts and spectra stay distinct.'),
 ('Residual meaning review','theory265-bulk-residual-review.json','Conditional debt remains open after source interpretation.'),
 ('Disjoint registry merge','adjudication/theory265/coverage-v1.json','Old roles preserved, new generic bindings remain zero.'),
 ('Source-memory contrast','theory265-source-search-review.md','Measures role visibility separately from executable construction.'),
 ('Conditioned benchmark status','theory265-conditioned-halo.md','Hodge and solid prerequisites advance; hard gates stay open.'),
 ('Live bound catalogue','theory265-native-objects.json','Seven explicit new operands supplement the old catalogue.'),
 ('Reusable mechanism contracts','theory265-mechanisms.md','Five contracts expose exact moves, data loss, hostile controls and remaining inputs.'),
 ('Append-only global publication',MAIN,'Guarded edges and typed quantities retain mathematical receiver distinctions.'),
 ('Validation boundary','apoly/theory265_validate.py','New tests, Lean kernel, source pins and delta reconstruction.'),
 ('Synthesis and successor','theory265.md','Resolved octic join, nonstationary comparison and witness acquisition remain frontier.')]

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build_halo():
    r=deepcopy(load('theory264-conditioned-halo.json'))
    r.update(schema='Theory265ConditionedHalo-v1',source=pin('theory265-conditioned-halo.md'),
             blind_packet_sha256=file_sha(ROOT/'theory265-blind-halo.json'),
             role='fresh blind four-client sentinel followed by pinned Sasaki/solid corpus reading and receiver-local review')
    updates={'classical-hodge':'Actual semistable surface and detected decomposable local regulator; octic join missing.',
     'condensed-perfectoid':'Integral compact-solid completion and two strict denominator failures; unbounded/perfectoid gates open.',
     'categorical-kahler':'No named geometric off-diagonal receiver; no-change.',
     'discrete-lie':'No native building/global extension construction; no-change.'}
    for c in r['clients']:
        c['delta']=updates[c['client_id']];assert all(o['status']=='open' for o in c['obligations'])
    assert sum(len(c['obligations']) for c in r['clients'])==15
    install('theory265-conditioned-halo.json',json_data(r))
    parent='halo-deltas/theory264/manifest.json'
    h={'schema':'Theory265HaloManifest-v1','parent_manifest':parent,'parent_manifest_sha256':file_sha(ROOT/parent),
      'published_registry_manifest':'benchmark-clients/manifest-v31.json','fresh_worker_instances':3,
      'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0,
      'packets':[pin('theory265-'+s) for s in ('blind-halo.md','blind-halo.json','conditioned-halo.md',
       'conditioned-halo.json','corpus-review.md','corpus-review.json','policy.md','policy.json')]}
    h['digest']=digest_value(h);install('halo-deltas/theory265/manifest.json',json_data(h))

def build():
    build_halo();workrefs=[]
    for n,(title,path,outcome) in enumerate(WORKS,38635):
        ep=f'evidence/Theory265-work-{n}-v1.json'
        install(ep,json_data({'schema':'Theory265WorkEvidence-v1','work':n,'title':title,'outcome':outcome,
          'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
          'authority':'recovery unit, inherits exact source scope, not an additional theorem'}))
        wp=f'work-{n}.md';install(wp,(f'# Work {n} — {title}\n\n{outcome}\n\n'
          f'Source: [{path}]({path}). [Pinned evidence]({ep}).\n\n'
          'Preserve receiver guards and alternate routes; no automatic promotion.\n').encode())
        workrefs.append({'work':n,**pin(wp),'evidence':pin(ep)})
    coverage=load('adjudication/theory265/coverage-v1.json')
    assert coverage['generic_bindings_added']==0
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS};outputs={};grammar=[]
    def node(slug,title,path,**extra):
        rid='t265-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory265',
          'carrier':path,'receiver':title,'evidence':pin(path),'status':'main-adjudicated scoped record',
          'fiber':{'carrier':path,'authority':'exact pinned proof/source contract',
                   'grading':'address rank, not chain degree or filtration'},'automatic_promotions':0,**extra});return rid
    def edge(slug,a,b,kind,path):
        rid='t265-e-'+slug;new['edges'].append({'id':rid,'source':a,'target':b,'kind':kind,
          'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0});return rid
    center=node('theory','Native realization and constructive missing inputs',MAIN)
    for slug,title,path,receipt,debt in COMPONENTS:
        extra={'native_receipt':pin(receipt),'semantic_executable':False}
        match=[r for r in RULES if r.name==slug]
        if match:
            r=match[0];api={'path':'apoly/theory265_search.py','kind':'native-constructor-rule','rule':slug,'input_sorts':list(r.inputs),
              'output_sort':r.output,'requires':'actual named operands, requested goal, reviewer and evidence'}
            extra['manual_native_api']=api
            grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory265['+slug+']','arity':len(r.inputs),
              'input_sorts':list(r.inputs),'output_sort':r.output,'guards':GUARDS+[debt],'status':'guarded native API',
              'semantic_executable':False,'executor':None,'manual_native_api':api,'residual':debt,
              'evidence':path,'receipt':pin(receipt),'automatic_promotions':0})
        rid=node(slug,title,path,**extra);edge(slug,rid,center,'adjudicated-component-of',path)
        new['proof_routes'].append({'id':'T265-ROUTE-'+slug,'role':'retained-full-argument-or-scoped-review',
          'carrier':path,'evidence':pin(path),'receiver':title,'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T265-RESIDUAL-'+slug,'carrier':rid,'observer':'receiver-local scope boundary',
          'kernel':debt,'zero_means':'supply and verify the missing native data','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,label,path in (
      ('t264-plane-cover-transport','t265-semistable-surface','proper-common-generic-cycle','theory265-hodge.md'),
      ('t264-regulator','t265-monodromy-detector','named-regulator-prerequisites-filled','theory265-hodge.md'),
      ('t265-monodromy-detector','t265-semistable-surface','odd-projector-trace-detection','theory265-hodge.md'),
      ('t264-solid','t265-solid','stationary-completed-realization','theory265-solid.md'),
      ('t265-solid','t265-denominator-family','localization-commutation-separators','theory265-solid.md'),
      ('t264-statistical-fold','t265-sufficient-statistic','construct-missing-statistic','theory265-inputs.md'),
      ('t265-sufficient-statistic','t265-restricted-fisher','actual-producer-receiver-composition','theory265-inputs.md'),
      ('t265-cokernel-annihilator','t265-monodromy-detector','actual-complete-detector-composition','theory265-inputs.md'),
      ('t264-ac-replay','t265-ac-witness-introduction','witnessed-stable-macro-compilation','theory265-ac.md'),
      ('t264-ac-geometry','t265-ac-polygon-realization','bounded-native-geometric-producer','theory265-ac.md')):
        edge(label,a,b,label,path)
    for slug,parts,path in (
      ('surface-regulator',['semistable-surface','monodromy-detector'],'theory265-hodge.md'),
      ('solid-comparison',['solid','denominator-family'],'theory265-solid.md'),
      ('statistical-coinput',['sufficient-statistic','restricted-fisher'],'theory265-inputs.md'),
      ('linear-coinput',['cokernel-annihilator','monodromy-detector'],'theory265-inputs.md'),
      ('AC-realization',['ac-witness-introduction','ac-polygon-realization','ac-lean'],'theory265-ac.md')):
        new['higher_cells'].append({'id':'t265-cell-'+slug,'rank':2,'name':slug,'incidence':['t265-e-'+p for p in parts],
          'evidence':pin(path),'status':'guarded mechanism diagram, not automatic equivalence','guards':GUARDS,'automatic_promotions':0})
    for label,start,end in [('baseline',0,3),('Hodge',3,11),('solid',11,16),('coinputs',16,19),('AC',19,27),
                            ('search-review',27,32),('bulk',32,39),('closure',39,len(WORKS))]:
        rid=node('phase-'+label,label+' phase','theory265-plan.md',work_records=workrefs[start:end])
        edge('phase-'+label,rid,center,'publication-phase-not-new-theorem','theory265-plan.md')
    specs=[
      ('surface-dual-f',[36,160,128],['vertices','edges','triangles'],'semistable-surface','Z','DualComplexFaceVector'),
      ('surface-dual-ranks',[35,119],['d1','d2'],'semistable-surface','Q','DualComplexBoundaryRanks'),
      ('surface-dual-betti',[1,6,9],['degree0','degree1','degree2'],'semistable-surface','Q','DualComplexBettiVector'),
      ('odd-monodromy',[6,4,38,10,16,0],['H1','odd_H1','H2','H2_N_rank','odd_tensor','odd_tensor_N_rank'],'monodromy-detector','Q','NamedMonodromyProfile'),
      ('proper-unit-boundary',[64,1],['curve_product_degree','norm_R_valuation'],'semistable-surface','Q','NamedBoundaryPushCoefficients'),
      ('parameter-fold',[4,2,1,0],['support','classes','ambient_loss_rank','restricted_loss_rank'],'sufficient-statistic','Q','ParameterRelativeFoldProfile'),
      ('denominator-controls',[[0,1,1],[0,0,1]],['p^(-j)','p^(-i)'],'denominator-family','Z[1/p]','MembershipIn_X_Y_Z'),
      ('polygon-paths',[4,7,15,17,23,23,35],['rank2','rank3','rank4','rank5','rank6','rank7','rank8'],'ac-polygon-realization','Z','FrozenExpandedAtomicLengths')]
    comp={s:(p,r,d) for s,_,p,r,d in COMPONENTS};coordinates=[]
    for slug,values,labels,target,coeff,kind in specs:
        path,receipt,debt=comp[target];shape=[len(values)]+([len(values[0])] if isinstance(values[0],list) else [])
        axes=[{'name':'named quantity','labels':labels}]
        if len(shape)==2:axes.append({'name':'receiver','labels':['X','Y','Z']})
        typed={'carrier':'Theory265/'+slug,'coefficient':coeff,'coordinate_type':kind,'values':values,'axes':axes}
        row={'schema':'Theory265Coordinate-v1','id':'coord-t265-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'exact named receiver and ordered axes','exact':True,'guards':GUARDS+[debt],
          'authority':'main-adjudicated scoped quantity','provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),
          'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coordinates.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id'],coordinate_registry=CURRENT['coordinates'])
        edge('coord-'+slug,rid,'t265-'+target,'typed-coordinate-address',receipt)
    pc=load(PARENT['coordinates']);raw=''.join(canonical(r)+'\n' for r in coordinates).encode();cp='theory265-coordinate-delta.jsonl'
    cm={'schema':'Theory265CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coordinates),
      'target_count':pc['target_count']+len(coordinates),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),
      'records':coordinates,'automatic_promotions':0,'main_adjudicated':True}
    cm['digest']=digest_value(cm);outputs[cp]=raw;outputs[CURRENT['coordinates']]=json_data(cm)
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();gp='atlas-deltas/theory265/grammar.jsonl'
    outputs[gp]=raw;outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta',
      'parent_manifest':PARENT['grammar'],'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),
      'parent_length':len(og),'parent_target_digest':digest_value(og),'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),
      'delta_length':len(grammar),'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']};assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(load(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory265-native-realization/v1',parent=PARENT['atlas'],work=38634+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory265/manifest.json',
      review_registry={**pin(CURRENT['registry']),'count':coverage['combined_reviewed'],'authority':'source-role-only'},
      coverage_funnel=coverage,main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/theory265_live_search.py','class':'AtlasObjectBoundSearch',
        'implementation_freeze':pin('theory265-search.json'),'native_objects':pin('theory265-native-objects.json'),
        'default_review_registry':CURRENT['registry'],'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':38635,'last':38634+len(WORKS),'count':len(WORKS),'records':workrefs,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory265-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory265-corpus-review.json'),'authority':'source contracts; native main proof separate'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
      {'id':'T262-RESIDUAL-collision-boundary','scope':'named plane-node and semistable surface boundary/regulator prerequisites filled',
       'remaining':'resolved octic join and nonzero image in its native receiver','evidence':'theory265-hodge.md'},
      {'id':'T263-RESIDUAL-hodge-bridge','scope':'named plane cover and decomposable local regulator singularity constructed',
       'remaining':'octic join, compatible nearby/trace transport and image nonvanishing','evidence':'theory265-hodge.md'},
      {'id':'T264-RESIDUAL-regulator','scope':'named semistable surface and nonzero decomposable local regulator constructed',
       'remaining':'resolved octic join and compatible nonzero image','evidence':'theory265-hodge.md'},
      {'id':'T264-RESIDUAL-solid','scope':'stationary integral completion and Gamma comparison; explicit localization failures',
       'remaining':'general nonstationary/unbounded and perfectoid receivers','evidence':'theory265-solid.md'},
      {'id':'T264-RESIDUAL-ac-geometry','scope':'checked convex polygon producer class',
       'remaining':'geometry acquisition from arbitrary presentations','evidence':'theory265-ac.md'}]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory265/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    report={'schema':'Theory265Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},'new_counts':overlay['new_counts'],
      'global_counts':overlay['global_counts'],'grammar_added':len(grammar),'coordinates_added':len(coordinates),
      'work_addresses':len(WORKS),'source_role_coverage':coverage['combined_reviewed'],'automatic_promotions':0,
      'all_generic_grammar_semantic_executable':False,'current':CURRENT}
    outputs['theory265-publication.json']=json_data(report)
    for p,data in outputs.items():assert not (ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print(json.dumps(report,indent=2))

if __name__=='__main__':build()

"""Main-adjudicated Theory274 results and append-only global addresses."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory273_live_search_current import CURRENT as PARENT
from theory274_live_search_current import CURRENT

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory274-main-integration.md'
GUARDS=['automatic_promotions=0; main receiver-local admission',
 'reading metadata is not a native object binding',
 'retain carrier, coefficients, grading, domain, branch, orientation, variance and realization',
 'full arguments and alternate paths retained; no global conjecture discharge']
COMPONENTS=[
 ('hodge','Lifted ordered-form block exchange','theory274-hodge.md','theory274-hodge-independent-review.json','Actual scalar anti-character pairing and smooth-fibre comparison remain.'),
 ('hodge-eight','Eight independent endpoint minus-Chow classes','theory274-hodge.md','theory274-hodge-independent-review.json','Lower bound >=8, not exact dimension or symmetry of the original boundary.'),
 ('solid','Compact-source finite-cell factorization and explicit probe presentation','theory274-solid.md','theory274-solid-independent-review.json','No finite whole-category detector or perfectoid realization.'),
 ('product','Infinite native products are not R-cellular','theory274-solid.md','theory274-solid-independent-review.json','Finite projections miss invisible map; E exchange is a different functor.'),
 ('AC','Fresh adaptive stopping and literal cost comparison','theory274-ac.md','theory274-ac-independent-review.json','Adaptive4/8 versus single6/8; no deployment, optimality or nonreachability claim.'),
 ('mellin','Actual continuous positive-trace spectral receiver','theory274-mellin.md','theory274-mellin-corrigendum-approval.json','Reduced L2 acyclicity only; no group or tube-algebra adapter.'),
 ('collision','Multiplicity-sensitive determinant-class spectral collision','theory274-mellin.md','theory274-mellin-corrigendum-approval.json','Uniform positive-rate bounds essential; generic weak limits insufficient.'),
 ('corpus','Coordinate actions recover rational skyscraper support','theory274-corpus.md','theory274-corpus.json','Not arbitrary coherent or derived reconstruction, nor solid realization.'),
 ('formal','Five general transport and factorization Lean kernels','theory274-formal.md','theory274-formal.json','No geometric, solid-category or analytic theorem formalized by proxy.'),
 ('search','Matched same-query coinput and adapter experiment','theory274-search.md','theory274-search-attempt-001.json','Zero new non-overlay ingredients on six questions; bounded not global negative.'),
 ('wave36','Corrected Wave36 source recoveries and rejected claims','theory274-wave36-adjudication.md','theory274-wave36-adjudication.json','No novelty or absence certificate from old backlog or truncated search.'),
 ('probe','Supplied labeled coordinate-arrow decoder','theory274-search-probe.md','theory274-search-probe.json','Campaign-local Q probe, not a global native interface or general sheaf reconstruction.'),
 ('policy','Canonical trajectory export and readiness','theory274-policy.md','theory274-policy.json','No temporal/whole-lineage learned evaluation; training disabled.'),
 ('halo','Four-client blind and conditioned scope receipts','theory274-conditioned-halo.md','theory274-conditioned-halo.json','All fifteen standing hard gates remain open.')]
WORKS=[
 ('Pinned successor scope and inherited obligations','theory274-plan.md'),
 ('Fresh blind four-client questions','theory274-blind-halo.md'),
 ('Block-exchange coordinate identities','theory274-hodge.md'),
 ('Exact endpoint ideals and ordered U V preservation','theory274-hodge-independent-review.md'),
 ('Chosen fan equivariance and height preservation','theory274-hodge-independent-review.md'),
 ('Eight independent global minus-Chow classes','theory274-hodge.md'),
 ('Boundary invariance not required and pairing debt','theory274-hodge.md'),
 ('Compact-domain Q-null finite-cell factorization','theory274-solid.md'),
 ('Filtered finite-free presentation with uniform poles','theory274-solid.md'),
 ('Explicit compact stages of invisible probes','theory274-solid.md'),
 ('Infinite product noncellularity and split tower','theory274-solid.md'),
 ('Finite-deletion invariance and rank-zero hostile','theory274-solid-independent-review.md'),
 ('Frozen fresh adaptive AC allocation','theory274-ac-design.md'),
 ('Equal-ceiling native AC experiment and restart cost','theory274-ac.md'),
 ('Independent literal certificate and resource review','theory274-ac-independent-review.md'),
 ('Positive continuous trace measures and convolution','theory274-mellin.md'),
 ('Reduced L2 homology versus unreduced quotient','theory274-mellin-review.md'),
 ('Guarded determinant continuity at pole collision','theory274-mellin.md'),
 ('Heat Mellin strip and logarithmic asymptotics','theory274-mellin.md'),
 ('Finite-moment hostile and exact algebra checks','theory274-math-checks.json'),
 ('Five selective general Lean kernels','theory274-formal.md'),
 ('Read-only diagonal source and labeled maps','theory274-corpus.md'),
 ('Rational-skyscraper reconstruction and F3 hostiles','theory274-corpus.md'),
 ('Wave36 absence and novelty claim corrections','theory274-wave36-adjudication.md'),
 ('Prospective same-query overlay experiment','theory274-search-design.md'),
 ('Actual multi-input joins and declared adapter controls','theory274-search.md'),
 ('Guard-only self-match and coordinate visibility','theory274-search.md'),
 ('Four main-adjudicated source question outcomes','theory274-wave36-adjudication.md'),
 ('Supplied coordinate-action probe','theory274-search-probe.md'),
 ('Maintained operator and search manual','theory274-search-manual-snapshot.md'),
 ('Verifier-constrained trajectory export','theory274-policy.md'),
 ('Conditioned four-client benchmark scope','theory274-conditioned-halo.md'),
 ('Main integration and remaining native inputs','theory274-main-integration.md'),
 ('Synthesis and successor frontier','theory274.md')]
SCHEMAS=[
 ('BlockExchangeChowLowerBound',['SplitEndpointChowSummands','NonzeroEndpointClass','ActualLiftedBlockExchange'],'ChowDimensionLowerBound','theory274-hodge.md'),
 ('CompactQNullFactorization',['CompactNativeSource','NativeMap','CellularCoreflection','NullReflectedMap'],'FiniteCellFactorization','theory274-solid.md'),
 ('UniformPoleFiniteFreeLift',['PowerSeriesRowKernel','CommonDenominatorBound','ActualProductSections'],'FiniteFreeComparisonLift','theory274-solid.md'),
 ('InfiniteProductInvisibleMap',['InfiniteIndexSet','NativeProduct','UniformPoleMap'],'NonzeroInvisibleProductMap','theory274-solid.md'),
 ('PositiveTraceCollision',['PositiveRatePacket','CommonExponentialCoupling','UniformLogIntegrability'],'DeterminantClassSpectralCollision','theory274-mellin.md'),
 ('HeatMellinReceiver',['ActualTraceMeasure','PositiveOperator','MellinStripAndSector'],'NativeHeatGammaPacket','theory274-mellin.md'),
 ('LabeledSkyscraperDecoder',['RationalSkyscraperGuard','CommonOneDimensionalFibres','ThreeLabeledMultiplicationMaps'],'ProjectivePoint','theory274-corpus.md'),
 ('MatchedCoinputOverlayExperiment',['FixedQueryAndReceiver','ExplicitInputChannels','GuardedProposalAdapters','EqualBudgets'],'BoundedAdvisoryComparison','theory274-search.md'),
 ('FreshAdaptiveACAllocation',['LiteralNativeTarget','FrozenDisjointSources','PaidResourcesAndReplayLedger'],'BoundedPolicyComparison','theory274-ac.md')]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    required={MAIN,'theory274-search-config.json','theory274-search-manual-snapshot.md','theory274-corpus.json'}
    required.update(p for _,p in WORKS)
    required.update(p for _,_,a,b,_ in COMPONENTS for p in(a,b))
    assert all((ROOT/p).is_file() for p in required),sorted(p for p in required if not(ROOT/p).is_file())
    outputs={};works=[]
    for n,(title,path) in enumerate(WORKS,38954):
        ep=f'evidence/Theory274-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory274WorkEvidence-v1','work':n,'title':title,
            'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
            'authority':'recovery address, not an additional theorem'})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Pinned evidence]({ep}).\n\n'
            'Preserve hypotheses, alternate paths and receiver-local authority.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
            'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS}
    def node(slug,title,path,**kw):
        rid='t274-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory274',
            'carrier':path,'receiver':title,'evidence':pin(path),
            'fiber':{'carrier':path,'grading':'address rank, not cell degree or trace dimension'},
            'status':'main-adjudicated scoped record','semantic_executable':False,'automatic_promotions':0,**kw})
        return rid
    def edge(slug,a,b,path):
        new['edges'].append({'id':'t274-e-'+slug,'source':a,'target':b,'kind':slug,
            'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0})
    center=node('theory','Native probes, continuous spectral collision and corrected creative search',MAIN)
    for slug,title,path,receipt,debt in COMPONENTS:
        rid=node(slug,title,path,scoped_receipt=pin(receipt));edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T274-ROUTE-'+slug,'role':'full-argument-and-retained-alternatives',
            'carrier':path,'receiver':title,'evidence':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T274-RESIDUAL-'+slug,'carrier':rid,
            'observer':'remaining receiver-local debt','kernel':debt,'zero_means':'named native input supplied and checked',
            'status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,path in [
        ('t273-hodge-four','t274-hodge-eight','block-exchange-strengthens-bound','theory274-hodge.md'),
        ('t274-hodge','t274-hodge-eight','lifted-symmetry-not-boundary-invariance','theory274-hodge.md'),
        ('t273-solid','t274-solid','effective-finite-cell-factorization','theory274-solid.md'),
        ('t274-solid','t274-product','infinite-product-invisible-witness','theory274-solid.md'),
        ('t273-AC','t274-AC','fresh-adaptive-negative-control','theory274-ac.md'),
        ('t273-mellin','t274-mellin','adjacent-receiver-not-same-germ','theory274-main-integration.md'),
        ('t274-mellin','t274-collision','uniform-integrability-preserves-logdet','theory274-mellin.md'),
        ('t273-corpus','t274-corpus','action-maps-repair-value-only-hostile','theory274-corpus.md'),
        ('t274-corpus','t274-probe','supplied-map-finite-check','theory274-search-probe.md'),
        ('t274-wave36','t274-search','matched-control-after-correction','theory274-wave36-adjudication.md'),
        ('t274-search','t274-solid','source-question-not-discovery-first','theory274-wave36-adjudication.md'),
        ('t274-search','t274-collision','new-positive-receiver-not-original-germ','theory274-wave36-adjudication.md')]:edge(slug,a,b,path)
    for slug,parts,path in [
        ('native-probes',['hodge','solid','corpus'],'theory274-main-integration.md'),
        ('continuous-response',['mellin','collision','formal'],'theory274-main-integration.md'),
        ('corrected-search',['wave36','search','probe'],'theory274-wave36-adjudication.md')]:
        new['higher_cells'].append({'id':'t274-cell-'+slug,'rank':2,'incidence':['t274-e-'+p for p in parts],
            'evidence':pin(path),'guards':GUARDS,'status':'guarded mechanism diagram; no unproved cross-receiver equality'})
    grammar=[]
    for name,ins,out,path in SCHEMAS:
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory274['+name+']','arity':len(ins),
            'input_sorts':ins,'output_sort':out,'guards':GUARDS,'status':'main-reviewed mathematical proposal schema',
            'semantic_executable':False,'executor':None,'evidence':path,'receipt':pin(path),
            'automatic_promotions':0,'native_binding':'not constructed by declaration matching'})
    specs=[
        ('hodge',[8],['lower_bound_on_minus_Chow_dimension'],'hodge-eight','ProvedDimensionLowerBound',
         {'coefficient':'Q','fixed_model':'Theory269 SNC central octic','not_exact_dimension':True,'original_boundary_invariance_not_assumed':True}),
        ('AC',[6,4,4,8],['single_successes','uniform_signed_successes','adaptive_successes','fresh_inputs'],'AC','FrozenAdaptivePanel',
         {'atoms':7,'peak':10,'work':58,'native_call_ceiling':4096,'no_adaptive_gain':True,'quota_stop_not_infeasible':True}),
        ('AC-cost',[12052,27990,17112],['single_calls','uniform_calls','adaptive_calls'],'AC','ExactNativeCallCounts',
         {'fresh_panel_only':True,'independent_replay_separately_charged':True,'not_wall_time_or_asymptotic':True}),
        ('spectral-logdet',[-1,'-1/2',-2],['rate1','rate2','rates1_1'],'mellin','ExactLogDeterminant',
         {'coefficient':'Q','operator':'multiplication by lambda on the named probability law','not_group_von_Neumann_realization':True}),
        ('projective',[13,1,13,5,7],['P2_F3_points','value_only_classes','full_arrow_classes','omit_x2_classes','zero_pattern_classes'],'corpus','ScopedObserverSeparationCounts',
         {'coefficient':'F3','rational_skyscrapers_only':True}),
        ('matched-search',[6,0],['frozen_question_pairs','new_nonoverlay_ingredient_IDs'],'search','BoundedMatchedSearchCounts',
         {'not_global_recall':True,'same_queries_and_budgets':True,'manual_authoring_first':True}),
        ('formal',[5],['general_kernel_theorems'],'formal','FormalKernelCount',
         {'not_geometric_theorem_formalization':True})]
    coords=[];comp={s:(p,r) for s,_,p,r,_ in COMPONENTS}
    for slug,values,labels,target,kind,scope in specs:
        path,receipt=comp[target];typed={'carrier':'Theory274/'+slug,'coefficient':scope.get('coefficient','Z'),'coordinate_type':kind,
            'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope};shape=[len(values)]
        row={'schema':'Theory274Coordinate-v1','id':'coord-t274-'+slug,**typed,'shape':shape,'observer':kind,
            'normalization':'named quantities only; never value-only equivalence','exact':True,'guards':GUARDS,
            'authority':'main-adjudicated scoped quantities','provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},
            'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t274-'+target,receipt)
    pc=read(PARENT['coordinates']);cp='theory274-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory274CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
        'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
        'parent_count':pc['target_count'],'new_count':len(coords),'target_count':pc['target_count']+len(coords),
        'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,'automatic_promotions':0,'main_adjudicated':True}
    cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory274/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
        'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
        'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
        'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS: assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory274-native-probes/v1',parent=PARENT['atlas'],
        work=38953+len(WORKS),grammar=CURRENT['grammar'],halo='halo-deltas/theory274/manifest.json',main_mathematics=pin(MAIN),
        active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory274_live_search_current.py',
            'immutable_configuration':pin('theory274-search-config.json'),'manual_snapshot':pin('theory274-search-manual-snapshot.md'),
            'implementation_freeze':pin('theory274-search-freeze.json'),'native_objects':pin('theory269-native-objects.json'),
            'reading_contracts':pin('theory273-reading-library-v1.json'),'default_review_registry':CURRENT['registry'],
            'all_atlas_records_are_composable':False,'automatic_promotions':0},
        coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
        phase_grouped_work_records={'first':38954,'last':38953+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
        global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
        new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
        final_validation={'path':'theory274-validation.json','pin_deferred_to_closure':True},
        literature_contacts={'review':pin('theory274-corpus.json'),'authority':'source-scoped and independently reconstructed local consequence'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
        {'id':'T273-RESIDUAL-hodge-four','scope':'lifted cross-block action yields >=8 independent endpoint classes',
         'remaining':'native scalar pairing, exact rank and smooth-fibre/period comparison','evidence':'theory274-hodge.md'},
        {'id':'T273-RESIDUAL-probes','scope':'compact factorization, explicit finitefree stages and nonzero invisible product map',
         'remaining':'effective broad native classification and perfectoid realization','evidence':'theory274-solid.md'},
        {'id':'T273-RESIDUAL-AC','scope':'fresh adaptive allocation tested; bounded loss versus single',
         'remaining':'new continuation policy on separately frozen panel','evidence':'theory274-ac.md'},
        {'id':'T273-RESIDUAL-reading','scope':'matched same-query coinput control, exact coordinates, supplied-map probe',
         'remaining':'positive-content and role-sensitive ranking, new native inputs','evidence':'theory274-wave36-adjudication.md'}]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory274/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
        'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
        'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory274-publication.json']=json_data({'schema':'Theory274Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
        'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
        'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
        'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items(): assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items(): install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'grammar':len(grammar),'coordinates':len(coords),'new':overlay['new_counts']},flush=True)

if __name__=='__main__':build()

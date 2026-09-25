"""Main-adjudicated Theory273 results and append-only global addresses."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory272_live_search_current import CURRENT as PARENT
from theory273_live_search_current import CURRENT

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory273-main-integration.md'
GUARDS=['automatic_promotions=0; main receiver-local admission',
 'reading metadata is not a native object binding',
 'retain carrier, coefficients, grading, domain, branch, orientation, variance and realization',
 'full arguments and alternate paths retained; no global conjecture discharge']
COMPONENTS=[
 ('hodge','Global minus-character endpoint Chow splitting','theory273-hodge.md','theory273-hodge-independent-review.json','Local endpoint relations, scalar anti-character pairing and full motivic cocycle remain.'),
 ('hodge-four','Four independent global minus-Chow classes','theory273-hodge.md','theory273-hodge-independent-review.json','Lower bound >=4, not exact dimension or both blocks; inherited same-cycle nonzero input retained.'),
 ('solid','E-local t-invertible Gamma-invisible completion defect','theory273-solid.md','theory273-solid-independent-review.json','Effective native probe descriptions and perfectoid/descent receiver remain.'),
 ('probes','Cellular and invisible native detecting families','theory273-solid-independent-review.md','theory273-solid-independent-review.json','Compact in K does not mean compact in N; no finite universal detector.'),
 ('AC','Fresh paid-alignment policy and bounded no-gain result','theory273-ac.md','theory273-ac-independent-review.json','Different adaptive scheduling/caps require a new frozen experiment; general AC open.'),
 ('mellin','Same-germ entire logarithm-plane continuation','theory273-mellin.md','theory273-mellin-independent-review.json','Fixed triple-Gamma family only; general Fox-H continuation not supplied.'),
 ('monodromy','Individual cyclic unipotent monodromy of length three','theory273-mellin.md','theory273-mellin-independent-review.json','Not pointwise nonvanishing or ordinary vertical integration outside convergence.'),
 ('corpus','Perfect generators and projective diagonal probes','theory273-corpus-review.md','theory273-corpus-review.json','Scheme receiver; probe tuples alone do not reconstruct transition maps.'),
 ('formal','General quotient and invariant-detector Lean kernels','theory273-formal.md','theory273-formal.json','No Lean formalization of Chow geometry, native solid foundations or analytic convergence.'),
 ('reading','Reviewed grammar/result aliases and prospective source questions','theory273-search.md','theory273-retrieval-adjudication.json','Finite curated reading library, not new native constructors or global recall theorem.'),
 ('status','As-of-parent scoped obligations with retained historical paths','theory273-reading-library.md','theory273-reading-library-v1.json','Status closure remains receiver-scoped; prospective run excludes new T273 results.'),
 ('probe','Supplied finite relations and endpoint-killing hostile','theory273-search.md','theory273-probe-feedback.json','Finite rational receiver is not an octic Chow presentation; no automatic source binding.'),
 ('policy','Canonical trajectories and verifier-constrained readiness','theory273-policy.md','theory273-policy.json','Independent temporal/whole-lineage holdouts missing; training remains off.'),
 ('halo','Four standing clients and conditioned scope boundaries','theory273-conditioned-halo.md','theory273-conditioned-halo.json','All standing benchmark hard obligations remain open.')]
WORKS=[
 ('Pinned successor and inherited obligations','theory273-plan.md'),
 ('Fresh blind four-client sentinel','theory273-blind-halo.md'),
 ('Actual endpoint overlap geometry','theory273-hodge.md'),
 ('Strict-Q repair incidence correction','theory273-hodge-independent-review.md'),
 ('Chow localization and invariant overlap relations','theory273-hodge.md'),
 ('Global minus-character split inclusion','theory273-hodge.md'),
 ('Transitive endpoint symmetry and four-class bound','theory273-hodge-independent-review.md'),
 ('Invariant operational pairings remain blind','theory273-hodge.md'),
 ('Exact finite relation hostiles','theory273-detection-validation.json'),
 ('Native cellular adjunction and invisible reflector','theory273-solid.md'),
 ('Localized product sections and noncompact module','theory273-solid.md'),
 ('Actual E-local invisible completion defect','theory273-solid.md'),
 ('Compact probes in the invisible subcategory','theory273-solid-independent-review.md'),
 ('Guarded complete completion test','theory273-solid.md'),
 ('Frozen paid AC endpoint-alignment design','theory273-ac-design.md'),
 ('Fresh equal-budget AC experiment','theory273-ac.md'),
 ('Independent native alignment and cost review','theory273-ac-independent-review.md'),
 ('Mellin differential equation and contour margin','theory273-mellin.md'),
 ('Entire Frobenius family and same-germ identification','theory273-mellin.md'),
 ('Globally convergent coalesced-pole residue series','theory273-mellin-independent-review.md'),
 ('Individual unipotent monodromy and transfer separation','theory273-mellin.md'),
 ('Reusable quotient and detector Lean kernels','theory273-formal.md'),
 ('Mirrored perfect-twist source and typed corrections','theory273-corpus-review.md'),
 ('Projective diagonal probes and value-only hostile','theory273-corpus-review.md'),
 ('Independent prospective source questions','theory273-independent-questions.json'),
 ('Reviewed grammar aliases and scoped statuses','theory273-reading-library.md'),
 ('Equal-budget source portfolio comparison','theory273-retrieval-run.json'),
 ('Manual source-result adjudication','theory273-retrieval-adjudication.json'),
 ('Actual supplied-input relation probe and feedback','theory273-probe-feedback.json'),
 ('Maintained current search operator and manual','theory273-search-manual-snapshot.md'),
 ('Verifier-constrained trajectory readiness','theory273-policy.md'),
 ('Conditioned benchmark and read-only corpus lanes','theory273-conditioned-halo.md'),
 ('Main integration and global detection frontier','theory273-main-integration.md'),
 ('Campaign synthesis and remaining hard gates','theory273.md')]
SCHEMAS=[
 ('MinusCharacterChowSplit',['FixedEquivariantClosedUnion','FullChowRelationPresentation','OverlapCharacterVanishing'],'SplitChowDetector','theory273-hodge.md'),
 ('TransitiveEndpointLowerBound',['SplitEndpointChowSummand','NonzeroSameCycleBoundary','LiftedTransitiveBlockAction'],'ChowDimensionLowerBound','theory273-hodge.md'),
 ('LocalizedInvisibleCompletion',['FixedBESolidReceiver','AllObjectExchange','NativeInfiniteProductGenerator'],'InvisibleNativeCompletionDefect','theory273-solid.md'),
 ('CellularInvisibleDetection',['NativeDefectObject','CellularAdjunction','InvisibleCompactProbeFamily'],'JointNativeDetectionCriterion','theory273-solid.md'),
 ('PaidAlignmentPortfolio',['LiteralNativeACTarget','FrozenFreshPanel','PaidTransportAndResourceLedger'],'BoundedPolicyComparison','theory273-ac.md'),
 ('SameGermFrobeniusMellin',['FixedTripleGammaGerm','ConvergentFrobeniusFamily','ActualAsymptoticGermMatch'],'LogCoverMellinContinuation','theory273-mellin.md'),
 ('CyclicMonodromyResponse',['LogCoverMellinContinuation','RetainedPoleMultiplicity'],'NativeMonodromyResponse','theory273-mellin.md'),
 ('ProjectiveDiagonalProbes',['DerivedProjectiveSpaceObject','NativeDiagonalResolution','ActualTransitionMaps'],'JointSchemeDetection','theory273-corpus-review.md'),
 ('ReviewedGrammarAliasPortfolio',['PinnedReviewedContracts','EvidenceAndReceiptMatchedAliases','ScopedParentStatus','BoundedIndependentQuestion'],'AdvisorySourcePortfolio','theory273-search.md')]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    required={MAIN,'theory273-search-config.json','theory273-search-manual-snapshot.md','theory273-corpus.json'}
    required.update(p for _,p in WORKS)
    required.update(p for _,_,a,b,_ in COMPONENTS for p in(a,b))
    assert all((ROOT/p).is_file() for p in required),sorted(p for p in required if not(ROOT/p).is_file())
    outputs={};works=[]
    for n,(title,path) in enumerate(WORKS,38920):
        ep=f'evidence/Theory273-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory273WorkEvidence-v1','work':n,'title':title,
            'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
            'authority':'recovery address, not an additional theorem'})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Pinned evidence]({ep}).\n\n'
            'Preserve hypotheses, alternate paths and receiver-local authority.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
            'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS}
    def node(slug,title,path,**kw):
        rid='t273-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory273',
            'carrier':path,'receiver':title,'evidence':pin(path),
            'fiber':{'carrier':path,'grading':'address rank, not cell degree or trace dimension'},
            'status':'main-adjudicated scoped record','semantic_executable':False,'automatic_promotions':0,**kw})
        return rid
    def edge(slug,a,b,path):
        new['edges'].append({'id':'t273-e-'+slug,'source':a,'target':b,'kind':slug,
            'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0})
    center=node('theory','Global Chow detection, invisible completion and native monodromy',MAIN)
    for slug,title,path,receipt,debt in COMPONENTS:
        rid=node(slug,title,path,scoped_receipt=pin(receipt));edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T273-ROUTE-'+slug,'role':'full-argument-and-retained-alternatives',
            'carrier':path,'receiver':title,'evidence':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T273-RESIDUAL-'+slug,'carrier':rid,
            'observer':'remaining receiver-local debt','kernel':debt,'zero_means':'named native input supplied and checked',
            'status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,path in [
        ('t272-endpoint','t273-hodge','global-relation-detector','theory273-hodge.md'),
        ('t273-hodge','t273-hodge-four','symmetry-split-lower-bound','theory273-hodge.md'),
        ('t272-solid','t273-solid','localized-invisible-kernel','theory273-solid.md'),
        ('t273-solid','t273-probes','cellular-and-invisible-probes','theory273-solid.md'),
        ('t272-AC','t273-AC','paid-alignment-policy-test','theory273-ac.md'),
        ('t272-mellin','t273-mellin','same-germ-global-continuation','theory273-mellin.md'),
        ('t273-mellin','t273-monodromy','individual-response-not-transfer','theory273-mellin.md'),
        ('t273-corpus','t273-probes','joint-detection-analogy-no-adapter','theory273-main-integration.md'),
        ('t273-hodge','t273-probe','finite-relation-shadow-not-Chow-presentation','theory273-probe-feedback.json'),
        ('t272-reading','t273-reading','reviewed-grammar-family-aliases','theory273-search.md'),
        ('t273-status','t273-reading','as-of-parent-scoped-status','theory273-reading-library.md'),
        ('t273-probe','t273-reading','explicit-supplied-input-feedback','theory273-search.md')]:edge(slug,a,b,path)
    for slug,parts,path in [
        ('detection',['hodge','solid','corpus'],'theory273-main-integration.md'),
        ('analytic-response',['mellin','monodromy','formal'],'theory273-main-integration.md'),
        ('reading',['reading','status','probe'],'theory273-search.md')]:
        new['higher_cells'].append({'id':'t273-cell-'+slug,'rank':2,'incidence':['t273-e-'+p for p in parts],
            'evidence':pin(path),'guards':GUARDS,'status':'guarded mechanism diagram; no unproved cross-receiver equality'})
    grammar=[]
    for name,ins,out,path in SCHEMAS:
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory273['+name+']','arity':len(ins),
            'input_sorts':ins,'output_sort':out,'guards':GUARDS,'status':'main-reviewed mathematical proposal schema',
            'semantic_executable':False,'executor':None,'evidence':path,'receipt':pin(path),
            'automatic_promotions':0,'native_binding':'not constructed by declaration matching'})
    specs=[
        ('hodge',[4],['lower_bound_on_minus_Chow_dimension'],'hodge-four','ProvedDimensionLowerBound',
         {'coefficient':'Q','fixed_model':'Theory269 SNC central octic','not_exact_dimension':True,'inherited_nonzero_beta':True}),
        ('overlap',[2,4],['strict_Q_repair_divisors','invariant_boundary_generators'],'hodge','OverlapGeneratorCount',
         {'coefficient':'Q','not_independence_or_Picard_rank':True,'ambient_repair_components_separate':6}),
        ('AC',[9,9,9,12],['single_successes','unsigned_eight_successes','paid_eight_successes','fresh_inputs'],
         'AC','FrozenPaidAlignmentPanel',{'atoms':7,'peak':10,'work':58,'native_call_ceiling':8192,
             'no_solve_rate_gain':True,'quota_stops_not_nonreachability':True}),
        ('monodromy',[3,2],['cyclic_monodromy_length','nonzero_function_response_order'],'monodromy','NativeMonodromyOrder',
         {'coefficient':'C','receiver':'fixed triple-Gamma logarithm-cover germ','not_pointwise_nonvanishing':True}),
        ('corpus',[3],['designated_P2_twist_probes'],'corpus','DiagonalDetectionFamilySize',
         {'coefficient':'arbitrary field k','each_designated_probe_essential':True,'direct_sum_is_one_packaged_probe':True,'not_universal_minimum':True}),
        ('finite-relations',[2,1],['positive_H0_rank','endpoint_killing_H0_rank'],'probe','FiniteRelationHostileRanks',
         {'coefficient':'Q','not_octic_Chow_ranks':True})]
    coords=[];comp={s:(p,r) for s,_,p,r,_ in COMPONENTS}
    for slug,values,labels,target,kind,scope in specs:
        path,receipt=comp[target];typed={'carrier':'Theory273/'+slug,'coefficient':scope.get('coefficient','Z'),'coordinate_type':kind,
            'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope};shape=[len(values)]
        row={'schema':'Theory273Coordinate-v1','id':'coord-t273-'+slug,**typed,'shape':shape,'observer':kind,
            'normalization':'named quantities only; never value-only equivalence','exact':True,'guards':GUARDS,
            'authority':'main-adjudicated scoped quantities','provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},
            'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t273-'+target,receipt)
    pc=read(PARENT['coordinates']);cp='theory273-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory273CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
        'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
        'parent_count':pc['target_count'],'new_count':len(coords),'target_count':pc['target_count']+len(coords),
        'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,'automatic_promotions':0,'main_adjudicated':True}
    cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory273/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
        'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
        'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
        'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS: assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory273-global-detection/v1',parent=PARENT['atlas'],
        work=38919+len(WORKS),grammar=CURRENT['grammar'],halo='halo-deltas/theory273/manifest.json',main_mathematics=pin(MAIN),
        active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory273_live_search_current.py',
            'immutable_configuration':pin('theory273-search-config.json'),'manual_snapshot':pin('theory273-search-manual-snapshot.md'),
            'implementation_freeze':pin('theory273-retrieval-freeze.json'),'native_objects':pin('theory269-native-objects.json'),
            'reading_contracts':pin('theory273-reading-library-v1.json'),'default_review_registry':CURRENT['registry'],
            'all_atlas_records_are_composable':False,'automatic_promotions':0},
        coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
        phase_grouped_work_records={'first':38920,'last':38919+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
        global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
        new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
        final_validation={'path':'theory273-validation.json','pin_deferred_to_closure':True},
        literature_contacts={'review':pin('theory273-corpus.json'),'authority':'source-scoped and independently reconstructed local consequence'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
        {'id':'T272-RESIDUAL-endpoint','scope':'split global inclusion on endpoint minus sectors and >=4 lower bound',
         'remaining':'local endpoint Chow relations, scalar anti-pairing and full motivic cocycle','evidence':'theory273-hodge.md'},
        {'id':'T272-RESIDUAL-unit-observer','scope':'nonzero E-local t-invertible Gamma-invisible defect and native detecting map',
         'remaining':'effective probe descriptions and positive cellular criteria','evidence':'theory273-solid.md'},
        {'id':'T272-RESIDUAL-AC','scope':'fresh paid-alignment portfolio tested; bounded no-gain result',
         'remaining':'different frozen adaptive allocation and caps','evidence':'theory273-ac.md'},
        {'id':'T272-RESIDUAL-mellin','scope':'entire logarithm-plane same-germ continuation and individual monodromy',
         'remaining':'controlled larger packets, irregular asymptotics and broader slope cases','evidence':'theory273-mellin.md'}]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory273/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
        'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
        'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory273-publication.json']=json_data({'schema':'Theory273Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
        'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
        'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
        'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items(): assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items(): install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'grammar':len(grammar),'coordinates':len(coords),'new':overlay['new_counts']},flush=True)

if __name__=='__main__':build()

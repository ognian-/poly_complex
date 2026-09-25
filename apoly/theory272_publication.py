"""Main-adjudicated T272 results with append-only global addresses."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory271_live_search import CURRENT as PARENT
from theory272_live_search_current import CURRENT

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory272-main-integration.md'
GUARDS=['automatic_promotions=0; main receiver-local admission',
 'reading metadata is not a native object binding',
 'retain carrier, coefficients, grading, domain, branch, orientation, variance and realization',
 'full arguments and alternate paths retained; no global conjecture discharge']
COMPONENTS=[
 ('endpoint','Actual octic signed endpoint boundary','theory272-hodge.md','theory272-hodge-independent-review.json','Global Chow relations, explicit compatible pairing and motivic stratum cocycle remain.'),
 ('solid','Native completion kernel and E-local coreflection','theory272-solid.md','theory272-solid-independent-review.json','Specified perfectoid site and effective descent remain.'),
 ('denominator','Arbitrary polynomial localization completion classification','theory272-solid.md','theory272-solid.json','All-index membership is not a finite algorithm; Gamma is not conservative.'),
 ('unit-observer','Native Gamma-invisible incomplete solid object','theory272-solid-independent-review.md','theory272-solid-independent-review.json','This object is not E-local: LH=0. Gamma detection inside the E-local kernel remains open.'),
 ('AC','Paid signed transport and peak-filtered reachability','theory272-ac.md','theory272-ac.json','Boundary-alignment search portfolio untested; general AC reachability open.'),
 ('mellin','Angular Abel boundary and three-sheet transfer response','theory272-mellin.md','theory272-mellin-independent-review.json','General continuation outside the closed strip and individual integral monodromy remain.'),
 ('corpus','Perfect twists and P1 two-probe reconstruction','theory272-corpus-review.md','theory272-corpus-review.json','Scheme receiver only; native solid/perfectoid transfer not supplied.'),
 ('formal','General quadratic finite-difference Lean kernels','theory272-formal.md','theory272-formal.json','No Lean verification of geometric or analytic foundations.'),
 ('reading','Expanded reviewed sources and result-family aliases','theory272-search.md','theory272-retrieval-adjudication.json','Finite reviewed library, not a whole-atlas type classifier or recall theorem.'),
 ('status','Current scoped obligations with preserved historical routes','theory272-reading-library.md','theory272-reading-library-v1.json','Scoped closure never silently closes another receiver.'),
 ('probe','Reading, explicit probe and receiver-local feedback','theory272-search.md','theory272-probe-feedback.json','Probe checks supplied receiver only, no new constructor inferred from text.'),
 ('policy','Canonical trajectories and readiness evaluation','theory272-policy.md','theory272-policy.json','Independent temporal and whole-lineage holdouts missing; training off.'),
 ('halo','Standing benchmarks and scoped advances','theory272-conditioned-halo.md','theory272-conditioned-halo.json','All15 standing obligations remain open.')]
WORKS=[
 ('Baseline and scoped successor','theory272-plan.md'),
 ('Fresh blind four-client sentinel','theory272-blind-halo.md'),
 ('Separate plane equations exclude toric repairs','theory272-hodge.md'),
 ('Deck-fixed support cancellation across endpoint charts','theory272-hodge.md'),
 ('First and second endpoint surface equations','theory272-hodge.md'),
 ('Connected genus-nine double covers','theory272-hodge.md'),
 ('Generic divisor valuation and coefficient one','theory272-hodge.md'),
 ('Same-cycle signed32-term boundary','theory272-hodge-independent-review.md'),
 ('Exact finite geometry and hostile support checks','theory272-geometry-validation.json'),
 ('Actual Koszul divisibility tower','theory272-solid.md'),
 ('Native orthogonality and reflective completion','theory272-solid.md'),
 ('E-local defect coreflection and essential image','theory272-solid.md'),
 ('Pure lim1 and finite-precision failure','theory272-solid.md'),
 ('Arbitrary polynomial denominator classification','theory272-solid.md'),
 ('Independent completion review and Gamma-invisible hostile','theory272-solid-independent-review.md'),
 ('Signed edge transport with paid intermediates','theory272-ac.md'),
 ('Peak-filtered reachability and path coherence','theory272-ac.md'),
 ('Frozen native macro comparison and negative result','theory272-ac-accounting.json'),
 ('Boundary-alignment alternate transport','theory272-ac-alignment-validation.json'),
 ('Angular Abel boundary receiver','theory272-mellin.md'),
 ('Three-sheet second transfer response','theory272-mellin-independent-review.md'),
 ('Reusable formal algebraic kernels','theory272-formal.md'),
 ('Source-scoped residue detector and perfect twists','theory272-corpus-review.md'),
 ('Independent receiver questions','theory272-independent-questions.json'),
 ('Reviewed source and same-result alias expansion','theory272-reading-library.md'),
 ('Equal-budget source portfolio comparison','theory272-retrieval-run.json'),
 ('Manual result adjudication and scoped-status correction','theory272-retrieval-adjudication.json'),
 ('Explicit receiver probe and feedback','theory272-probe-feedback.json'),
 ('Maintained current search operator','theory272-search-manual-snapshot.md'),
 ('Canonical policy trajectories and readiness','theory272-policy.md'),
 ('Conditioned benchmark and read-only corpus receipt','theory272-conditioned-halo.md'),
 ('Main integration and successor frontier','theory272-main-integration.md')]
SCHEMAS=[
 ('EndpointDivisorFromJoin',['ActualGraphUnitCycle','SeparatePlaneEquations','EquivariantResolvedModel','GenericSourceValuations'],'SignedEndpointBoundary','theory272-hodge.md'),
 ('SolidDivisibilityCoreflector',['FixedBESolidReceiver','ActualKoszulBonds','AllObjectExchange'],'NativeCompletionKernel','theory272-solid.md'),
 ('PolynomialLocalizationCompletion',['FixedBESolidReceiver','NonzeroPolynomialMultiplicativeSet'],'GuardedCompletionClassification','theory272-solid.md'),
 ('PaidSignedPathTransport',['OrderedRankTwoNativePath','TargetFixedSignedAction','ExactResourceLedger'],'PeakPreservingNativePath','theory272-ac.md'),
 ('AngularAbelContourTransfer',['CommonTripleGammaFamily','AngularBoundaryPath','OrientedContourPair'],'BoundaryTransferResponse','theory272-mellin.md'),
 ('P1TwoProbeReconstruction',['DerivedQuasiCoherentP1Object','NativeDiagonalResolution'],'JointDetectionTriangle','theory272-corpus-review.md'),
 ('ReviewedFamilyStatusPortfolio',['PinnedSourceContracts','VerifiedResultAliases','ScopedObligationLinks','BoundedReviewBudget'],'AdvisoryCurrentPortfolio','theory272-search.md')]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    required={MAIN,'theory272-search-config.json','theory272-search-manual-snapshot.md','theory272-corpus.json'}
    required.update(p for _,p in WORKS)
    required.update(p for _,_,a,b,_ in COMPONENTS for p in(a,b))
    assert all((ROOT/p).is_file() for p in required),sorted(p for p in required if not(ROOT/p).is_file())
    outputs={};works=[]
    for n,(title,path) in enumerate(WORKS,38888):
        ep=f'evidence/Theory272-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory272WorkEvidence-v1','work':n,'title':title,
            'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
            'authority':'recovery address, not an additional theorem'})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Pinned evidence]({ep}).\n\n'
            'Preserve hypotheses, alternate paths and receiver-local authority.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
            'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS}
    def node(slug,title,path,**kw):
        rid='t272-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory272',
            'carrier':path,'receiver':title,'evidence':pin(path),
            'fiber':{'carrier':path,'grading':'address rank, not cell degree or trace dimension'},
            'status':'main-adjudicated scoped record','semantic_executable':False,'automatic_promotions':0,**kw})
        return rid
    def edge(slug,a,b,path):
        new['edges'].append({'id':'t272-e-'+slug,'source':a,'target':b,'kind':slug,
            'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0})
    center=node('theory','Endpoint divisors, native completion and current source discovery',MAIN)
    for slug,title,path,receipt,debt in COMPONENTS:
        rid=node(slug,title,path,scoped_receipt=pin(receipt));edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T272-ROUTE-'+slug,'role':'full-argument-and-retained-alternatives',
            'carrier':path,'receiver':title,'evidence':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T272-RESIDUAL-'+slug,'carrier':rid,
            'observer':'remaining receiver-local debt','kernel':debt,'zero_means':'named native input supplied and checked',
            'status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,path in [
        ('t271-support','t272-endpoint','actual-endpoint-coefficients','theory272-hodge.md'),
        ('t271-solid','t272-solid','exchange-enables-coreflector','theory272-solid.md'),
        ('t272-denominator','t272-solid','exact-completion-client','theory272-solid.md'),
        ('t272-unit-observer','t272-solid','unit-only-detection-counterexample','theory272-solid-independent-review.md'),
        ('t272-corpus','t272-unit-observer','lossy-observer-two-native-receivers','theory272-main-integration.md'),
        ('t271-AC','t272-AC','paid-transport-not-free-adjacency','theory272-ac.md'),
        ('t271-mellin','t272-mellin','new-angular-boundary-receiver','theory272-mellin.md'),
        ('t272-corpus','t272-solid','joint-detector-analogy-no-adapter','theory272-corpus-review.md'),
        ('t271-reading','t272-reading','expanded-reviewed-families','theory272-search.md'),
        ('t272-status','t272-reading','scoped-status-retains-old-route','theory272-reading-library.md'),
        ('t272-probe','t272-reading','explicit-receiver-feedback','theory272-search.md')]:edge(slug,a,b,path)
    for slug,parts,path in [
        ('completion',['solid','denominator','corpus'],'theory272-main-integration.md'),
        ('reading',['reading','status','probe'],'theory272-search.md')]:
        new['higher_cells'].append({'id':'t272-cell-'+slug,'rank':2,'incidence':['t272-e-'+p for p in parts],
            'evidence':pin(path),'guards':GUARDS,'status':'guarded mechanism diagram; no unproved cross-receiver equality'})
    grammar=[]
    for name,ins,out,path in SCHEMAS:
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory272['+name+']','arity':len(ins),
            'input_sorts':ins,'output_sort':out,'guards':GUARDS,'status':'main-reviewed mathematical proposal schema',
            'semantic_executable':False,'executor':None,'evidence':path,'receipt':pin(path),
            'automatic_promotions':0,'native_binding':'not constructed by declaration matching'})
    specs=[
        ('endpoint',[8,16,16,9],['endpoints','positive_surface_terms','negative_surface_terms','base_curve_genus'],
         'endpoint','SignedBoundarySupportProfile',{'coefficient':'Q','signed_coefficients':['1/2','-1/2'],
             'not_Chow_dimensions_or_independence':True}),
        ('AC',[8,4,2,12],['signed_actions','global_extra_atom_bound','fresh_solves_each_arm','fresh_inputs'],
         'AC','PaidTransportAndFrozenPanel',{'target':'literal ordered(x,y)','atoms':5,'peak':10,'work':42,
             'online_quota':2048,'boundary_alignment_not_tested_in_panel':True}),
        ('mellin',[3,2],['log_sheets','finite_difference_order'],'mellin','ContourTransferResponseOrder',
         {'branch_logs':'x,x+2pii,x-2pii','right_boundary':'angular Abel','not_individual_integral_monodromy':True}),
        ('corpus',[2],['jointly_conservative_scheme_observers'],'corpus','NativeProbeFamilySize',
         {'receiver':'D_qc(P1_k)','not_solid_adapter':True})]
    coords=[];comp={s:(p,r) for s,_,p,r,_ in COMPONENTS}
    for slug,values,labels,target,kind,scope in specs:
        path,receipt=comp[target];typed={'carrier':'Theory272/'+slug,'coefficient':'Z','coordinate_type':kind,
            'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope};shape=[len(values)]
        row={'schema':'Theory272Coordinate-v1','id':'coord-t272-'+slug,**typed,'shape':shape,'observer':kind,
            'normalization':'named quantities only; never value-only equivalence','exact':True,'guards':GUARDS,
            'authority':'main-adjudicated scoped quantities','provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},
            'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t272-'+target,receipt)
    pc=read(PARENT['coordinates']);cp='theory272-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory272CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
        'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
        'parent_count':pc['target_count'],'new_count':len(coords),'target_count':pc['target_count']+len(coords),
        'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,'automatic_promotions':0,'main_adjudicated':True}
    cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory272/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
        'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
        'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
        'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS: assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory272-endpoint-completion/v1',parent=PARENT['atlas'],
        work=38887+len(WORKS),grammar=CURRENT['grammar'],halo='halo-deltas/theory272/manifest.json',main_mathematics=pin(MAIN),
        active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory272_live_search_current.py',
            'immutable_configuration':pin('theory272-search-config.json'),'manual_snapshot':pin('theory272-search-manual-snapshot.md'),
            'implementation_freeze':pin('theory272-retrieval-freeze.json'),'native_objects':pin('theory269-native-objects.json'),
            'reading_contracts':pin('theory272-reading-library-v1.json'),'default_review_registry':CURRENT['registry'],
            'all_atlas_records_are_composable':False,'automatic_promotions':0},
        coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
        phase_grouped_work_records={'first':38888,'last':38887+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
        global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
        new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
        final_validation={'path':'theory272-validation.json','pin_deferred_to_closure':True},
        literature_contacts={'review':pin('theory272-corpus.json'),'authority':'source-scoped and independently reconstructed local consequence'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
        {'id':'T271-RESIDUAL-support','scope':'actual32-term signed endpoint boundary; toric repairs avoided',
         'remaining':'global relations, compatible evaluated pairing, full motivic cocycle','evidence':'theory272-hodge.md'},
        {'id':'T271-RESIDUAL-solid','scope':'native completion kernel/coreflection and polynomial-localization classification',
         'remaining':'perfectoid receiver adapter and effective descent','evidence':'theory272-solid.md'},
        {'id':'T271-RESIDUAL-mellin','scope':'angular Abel boundary on the two strip edges',
         'remaining':'general continuation outside closed strip','evidence':'theory272-mellin.md'}]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory272/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
        'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
        'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory272-publication.json']=json_data({'schema':'Theory272Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
        'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
        'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
        'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items(): assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items(): install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'grammar':len(grammar),'coordinates':len(coords),'new':overlay['new_counts']},flush=True)

if __name__=='__main__':build()

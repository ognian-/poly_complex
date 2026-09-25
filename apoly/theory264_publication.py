"""Main-authorized append-only mathematical publication; no inferred bindings."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory263_live_search import CURRENT as PARENT
from theory264_live_search import CURRENT
from theory264_search import RULES

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory264-main-mathematics.md'
GUARDS=['automatic_promotions=0; main receiver-local adjudication required',
    'source-role interpretation is not mathematical proof or executable binding',
    'retain coefficient, carrier, ordered operands, degree, domain, topology and realization',
    'bounded refusal is not nonexistence; old evidence remains unchanged']
COMPONENTS=[
 ('statistical-fold','Positive statistical fold and conditional Fisher residual','theory264-fisher.md','theory264-fisher.json',
  'Finite strictly positive rational masses and actual statistic. No signed measure, no reconstruction from covariance alone.'),
 ('plane-cover-transport','Finite-flat plane-cover transport and nonzero Chow boundary','theory264-plane-cover.md','theory264-plane-cover.json',
  'Named t=+-2 family only; scheme multiplicity essential. No octic join or regulator nonvanishing.'),
 ('coherent-roos','Specified higher-coherent completed transfer','theory264-transport.md','theory264-transport-v2.json',
  'Normalized supplied SDR, all-degree polynomial guards, uniform complete topology; no arbitrary higher coherence.'),
 ('ac-replay','Ordered ordinary and stable AC certificate receiver','theory264-ac.md','theory264-ac-receipt-v2.json',
  'Exact move receiver and atomic limits; no Tietze shortcut, conjecture resolution or scored submission.'),
 ('solid','Finite-type algebraization and actual bounded solid models','theory264-transport.md','theory264-transport-v2.json',
  'Source-scoped solid foundations. No ordinary-product solidification or completion/base-change comparison; no perfectoid descent.'),
 ('plucker','Squared source Pluecker magnitudes to positive tree law','theory264-fisher.md','theory264-fisher.json',
  'Codimension-one source chart and nonzero labelled coordinates. Phase and orientation data lost; no generic tropical flag reconstruction.'),
 ('ac-geometry','Compatible rotation and embedded two-disk calibrations','theory264-ac.md','theory264-ac-receipt-v2.json',
  'No arbitrary presentation triangulation, global rotation producer or thickening-to-move compiler.'),
 ('ac-fold','Proof-carrying macro and representative-path fold','theory264-ac.md','theory264-ac-receipt-v2.json',
  'Every quotient arc needs native lifts and expanded atomic costs; rank-changing reversal still needs an addressed witness.'),
 ('ac-lean','Ordinary normal-closure and typed-path Lean kernel','env-lean/EnvLean/Theory264AC.lean','theory264-ac-receipt-v2.json',
  'Not a formal Python verifier, Fox derivative or stable deletion proof.'),
 ('regulator','Semistable regulator source interface reopened','theory264-corpus-review.md','theory264-corpus-review.json',
  'Need actual semistable product model and detector in the regulator target; nonzero Chow boundary is insufficient.'),
 ('corpus','Pinned mirrored and primary source contracts','theory264-corpus-review.md','theory264-corpus-review.json',
  'Four selectively read mirrored sources and three primary AC sources, not a new exhaustive literature wave.'),
 ('search','Named coinput resolution and native question execution','theory264-search-adjudication.md','theory264-search-adjudication.json',
  'Known-source supplied instances, post-question guard repair; no whole-lineage holdout or automatic source-card cast.'),
 ('source-review','Seventh disjoint source-role interpretation','theory264-bulk-adjudication.md','adjudication/theory264/coverage-v1.json',
  'Family-contract adjudication, not195933 individually reproved theorems; generic bindings0.'),
 ('source-search','Equal-budget historical source contrast','theory264-source-search-review.md','theory264-source-search-runs.json',
  'Known fixed questions; contacts require manual interpretation, no recall or speedup claim.'),
 ('policy','Verifier-constrained trajectory and negative AC ranking evidence','theory264-policy.md','theory264-policy-readiness.json',
  'Few correlated families, no training readiness or demonstrated policy advantage.'),
 ('halo','Blind then conditioned four-client sentinels','theory264-conditioned-halo.md','theory264-conditioned-halo.json',
  'All15 hard obligations remain open; AC is an additional scoped client.')]

# Each address is one distinct recovery unit, not an independent theorem.
WORKS=[
 ('Baseline and inherited obligations','theory264-plan.md','Pins the exact successor scope and no-conjecture claims.'),
 ('Fresh blind four-client sentinel','theory264-blind-halo.md','Freezes typed triggers before source conditioning.'),
 ('Conditioned literature contracts','theory264-corpus-review.md','Separates source hypotheses from actual native inputs.'),
 ('Seventh disjoint review frame','theory264-bulk-frame-note.json','Separates the historical denominator from current mathematical claims.'),
 ('Plane quotient node equations','theory264-plane-cover.md','The cleared quotient equation holds on U^2=w^8-R^8.'),
 ('Finite tail patch repair','theory264-independent-review.md','Adds the missing q=0 patch and its exact equation.'),
 ('Eight source blowups','theory264-plane-cover.md','Overlaps glue; exceptional multiplicity is two.'),
 ('Finite-flat degree-eight model','theory264-plane-cover.md','Noncontraction, properness and regularity supply flatness.'),
 ('Graph pullback rather than false automorphism','theory264-plane-cover.md','Reciprocal quotient graphs are not plane automorphisms.'),
 ('Degree64 nonzero plane boundary','theory264-plane-cover.md','Localization and push-pull preserve nonvanishing over Q.'),
 ('Regulator and octic receiver boundary','theory264-corpus-review.md','Semistable surface and regulator detector remain required.'),
 ('Total covariance fold theorem','theory264-fisher.md','I_full=I_coarse+conditional covariance loss.'),
 ('Weight-independent loss kernel','theory264-fisher.md','Strict positivity identifies the within-fibre difference span.'),
 ('Sufficiency and retained conditional law','theory264-fisher.md','A zero form alone does not reconstruct probabilities.'),
 ('Restricted tangent pullback','theory264-fisher.md','L^T R L tests a named parameter subspace.'),
 ('Nested statistical loss','theory264-fisher.md','Loss matrices add under nested conditional expectations.'),
 ('Leaf-block rank loss','theory264-fisher.json','The27-tree pilot has full/coarse/lost ranks6/4/2.'),
 ('Source Pluecker probability adapter','theory264-fisher.md','Nine squared-coordinate weights normalize to1444.'),
 ('Signed and rank-additivity hostiles','theory264-fisher.md','Reject signed mass; arbitrary residual ranks do not add.'),
 ('Exact ordinary AC moves','theory264-ac.md','Order, alphabet and free reduction are native data.'),
 ('Stable insertion and guarded deletion','theory264-ac.md','Only isolated positive singleton deletion is legal.'),
 ('Expanded atomic cost law','theory264-ac.md','Composition subtracts the shared endpoint cost once.'),
 ('Lifted macro fold edges','theory264-ac.md','Source and target representative paths are required.'),
 ('Integral nonabelian Fox transport','theory264-ac.md','Full free-group-ring derivatives obey all move laws.'),
 ('Training conformance boundary','theory264-ac-receipt-v2.json','848paired traces are conformance, not independent discoveries.'),
 ('Negative macro-ranking experiment','theory264-ac-receipt-v2.json','Both arms solve9/9; templates cost more in7cases.'),
 ('Rotation-system obstruction calibration','theory264-ac.md','Same theta graph has genus0 or1 supplied rotations.'),
 ('Embedded two-disk positive pilot','theory264-ac.md','A spanning-tree presentation admits the explicit two-inversion certificate.'),
 ('Selective Lean AC kernel','env-lean/EnvLean/Theory264AC.lean','Normal closures are preserved; no complete verifier formalization.'),
 ('Specified homotopy triangle','theory264-transport.md','A supplied R fills U-S-T, not merely a closed difference.'),
 ('Next inclusion and projection coherences','theory264-transport.md','b(KRI) and b(PRK) correct the two triangle comparisons.'),
 ('Horizontal interchange','theory264-transport.md','TS is a real degree-minus-two filler with shift order two.'),
 ('Binary transfer correction','theory264-transport.md','PGKFI fills the multiplicativity defect.'),
 ('Triple transfer correction','theory264-transport.md','PHKGKFI fills the specified associator difference.'),
 ('Unfillable triangle hostile','theory264-transport.md','D=0 and nonzero closed defect do not provide a filler.'),
 ('Completed-module versus jet authority','theory264-transport.md','Uniform positive gain proves convergence; finite jets only test it.'),
 ('Actual compact-solid limit pilot','theory264-transport.md','The source product lemma and exact fibre functor yield a guarded exchange.'),
 ('Stationary finite-type algebraization','theory264-transport.md','Adjugates over Z[1/N,t,1/q] give the actual integral solid model.'),
 ('Strict source-family review','theory264-bulk-adjudication.md','65kernels bind exact source roles, not historical theorem truth.'),
 ('Exceptional source-role contracts','theory264-bulk-exception-review.json','43source-specific guards preserve malformed and open declarations.'),
 ('Coordinate meaning refinement','theory264-bulk-coordinate-integrity.json','Exact and approximate values, metadata and dimensions stay distinct.'),
 ('Residual declaration interpretation','theory264-bulk-adjudication.md','498predicates and2tails preserve their undischarged debt.'),
 ('Append-only disjoint registry merge','adjudication/theory264/coverage-v1.json','195933reviewed roles retain two new rejected bindings.'),
 ('Frozen source-memory contrast','theory264-source-search-review.md','Equal caps isolate the new role-index tranche.'),
 ('Exact-context coinput resolver','theory264-search-adjudication.md','Carrier and ordered support admit choices, not automatic maps.'),
 ('Family-diverse review allocation','theory264-feedback.json','Explicit families diversify without deleting alternate histories.'),
 ('Twelve supplied native questions','theory264-independent-comparison.json','Known-source conformance is separated from blind novelty.'),
 ('Main receiver-local search adjudication','theory264-search-adjudication.md','Six constructions, five guarded refusals, one ambiguity.'),
 ('Independent guard repair','theory264-native-guard-review.md','Three concrete malformed-input defects fixed and regression-tested.'),
 ('Recurrent trajectory readiness','theory264-policy.md','Correlated trajectories exported; model training gate remains closed.'),
 ('Conditioned benchmark receipts','theory264-conditioned-halo.md','Hodge and solid scoped advances; no hard conjecture discharge.'),
 ('Append-only global atlas publication','theory264-main-mathematics.md','New mechanisms connect to inherited frontiers with guarded edges.'),
 ('Four native grammar interfaces','apoly/theory264_search.py','Actual named objects instantiate ports; generic records stay nonexecuting.'),
 ('Typed new coordinates','theory264-main-mathematics.md','Eight labelled profiles retain coefficient and carrier contracts.'),
 ('Final validation boundary','apoly/theory264_validate.py','Exact checks, formal kernel, pins and reconstructed deltas are tested.'),
 ('Campaign synthesis and successor','theory264.md','Geometric realization and proof-carrying search remain the strongest continuation.')]

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build_work_records():
    assert len(WORKS)==56
    for n,(title,path,outcome) in enumerate(WORKS,38579):
        assert (ROOT/path).is_file(),path
        evidence={'schema':'Theory264WorkEvidence-v1','work':n,'title':title,
            'outcome':outcome,'source':pin(path),'main_adjudication':pin(MAIN),
            'authority':'recovery unit; inherits exact source authority, not an extra theorem',
            'automatic_promotions':0}
        ep=f'evidence/Theory264-work-{n}-v1.json'; install(ep,json_data(evidence))
        install(f'work-{n}.md', ('# Work '+str(n)+' — '+title+'\n\n'+outcome+
            '\n\nSee ['+path+']('+path+') and [pinned evidence]('+ep+').\n\n'
            'Scope: '+GUARDS[1]+'. Preserve all guards and alternate routes; no automatic promotion.\n').encode())

def build_halo():
    r=deepcopy(load('theory263-conditioned-halo.json'))
    r.update(schema='Theory264ConditionedHalo-v1',source=pin('theory264-conditioned-halo.md'),
        blind_packet_sha256=file_sha(ROOT/'theory264-blind-halo.json'))
    updates={'classical-hodge':'Finite-flat degree8plane cover; degree64nonzero plane-product Chow boundary; octic/regulator still missing.',
        'condensed-perfectoid':'Actual bounded integral solid model and compact-solid tower comparison; completed product/base-change unproved.',
        'categorical-kahler':'No named off-diagonal geometric response; hard gates unchanged.',
        'discrete-lie':'No new action/building or ambient-extension receiver; hard gates unchanged.'}
    for c in r['clients']:
        c['delta']=updates[c['client_id']]; assert all(o['status']=='open' for o in c['obligations'])
    assert sum(len(c['obligations']) for c in r['clients'])==15
    install('theory264-conditioned-halo.json',json_data(r))
    parent='halo-deltas/theory263/manifest.json'
    m={'schema':'Theory264HaloManifest-v1','parent_manifest':parent,'parent_manifest_sha256':file_sha(ROOT/parent),
        'published_registry_manifest':'benchmark-clients/manifest-v31.json','fresh_worker_instances':1,
        'reused_specialists':2,'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,
        'automatic_promotions':0,'packets':[pin('theory264-'+p) for p in (
            'blind-halo.md','blind-halo.json','conditioned-halo.md','conditioned-halo.json',
            'corpus-review.md','corpus-review.json','policy.md','policy-readiness.json')]}
    m['digest']=digest_value(m);install('halo-deltas/theory264/manifest.json',json_data(m))

def build():
    build_work_records();build_halo()
    coverage=load('adjudication/theory264/coverage-v1.json')
    assert coverage['combined_reviewed']==195933 and coverage['generic_bindings_added']==0
    old=fast_materialize(PARENT['atlas']); og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS}; outputs={}
    def node(slug,title,path,**extra):
        rid='t264-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory264',
            'carrier':path,'receiver':title,'status':'main-adjudicated scoped record',
            'fiber':{'carrier':path,'authority':'see pinned proof/source contract',
                'grading':'address rank, not cell/cochain/filtration degree'},
            'evidence':pin(path),'automatic_promotions':0,**extra});return rid
    def edge(slug,a,b,kind,path):
        rid='t264-e-'+slug;new['edges'].append({'id':rid,'source':a,'target':b,
            'kind':kind,'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0});return rid
    center=node('theory','Liftable geometry and proof-carrying construction',MAIN)
    grammar=[]
    for slug,title,path,receipt,debt in COMPONENTS:
        matches=[r for r in RULES if r.name==slug]
        extra={'native_receipt':pin(receipt),'semantic_executable':False}
        if matches:
            r=matches[0];api={'path':'apoly/theory264_search.py','interface':slug,
                'input_sorts':list(r.inputs),'output_sort':r.output,
                'requires':'actual independently named operands, requested goal, reviewer and evidence'}
            extra['manual_native_api']=api
            grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory264['+slug+']',
                'arity':len(r.inputs),'input_sorts':list(r.inputs),'output_sort':r.output,
                'guards':GUARDS+[debt],'status':'guarded native API; generic declaration nonexecuting',
                'semantic_executable':False,'executor':None,'manual_native_api':api,
                'residual':debt,'evidence':path,'receipt':pin(receipt),'automatic_promotions':0})
        rid=node(slug,title,path,**extra);edge(slug,rid,center,'adjudicated-component-of',path)
        new['proof_routes'].append({'id':'T264-ROUTE-'+slug,'role':'retained-full-argument-or-scoped-review',
            'carrier':path,'evidence':pin(path),'receiver':title,'authority':'see exact receiver contract',
            'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T264-RESIDUAL-'+slug,'carrier':rid,
            'observer':'receiver-local scope boundary','kernel':debt,'zero_means':'supply and verify missing native data',
            'status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,label,path in (
        ('t263-hodge-bridge','t264-plane-cover-transport','plane-node-prerequisite-filled','theory264-plane-cover.md'),
        ('t263-filtered-roos-transport','t264-coherent-roos','supplied-higher-coherence','theory264-transport.md'),
        ('t263-leaf-information','t264-statistical-fold','positive-statistic-loss-adapter','theory264-fisher.md'),
        ('t264-coherent-roos','t264-solid','stationary-finite-type-realization','theory264-transport.md'),
        ('t264-plucker','t264-statistical-fold','positive-only-squared-magnitude-adapter','theory264-fisher.md'),
        ('t264-ac-fold','t264-ac-replay','certificate-lifted-edge','theory264-ac.md'),
        ('t264-ac-geometry','t264-ac-replay','calibration-certificate-not-general-compiler','theory264-ac.md'),
        ('t264-plane-cover-transport','t264-regulator','missing-semstable-product-and-detector','theory264-corpus-review.md')):
        edge(label,a,b,label,path)
    for slug,parts,path in (
        ('coherence-realization',['coherent-roos','solid'],'theory264-transport.md'),
        ('statistical-loss',['statistical-fold','plucker'],'theory264-fisher.md'),
        ('ac-realization',['ac-replay','ac-fold','ac-geometry'],'theory264-ac.md'),
        ('hodge-boundary',['plane-cover-transport','regulator'],'theory264-plane-cover.md')):
        new['higher_cells'].append({'id':'t264-cell-'+slug,'rank':2,'name':slug,
            'incidence':['t264-e-'+p for p in parts],'evidence':pin(path),
            'status':'guarded mechanism diagram, not automatic equivalence','guards':GUARDS,'automatic_promotions':0})
    work_refs=[]
    for n,(title,path,outcome) in enumerate(WORKS,38579):
        ref={'work':n,**pin(f'work-{n}.md'),'evidence':pin(f'evidence/Theory264-work-{n}-v1.json')}
        work_refs.append(ref)
    for start,end,label in [(38579,38582,'baseline'),(38583,38589,'plane'),(38590,38597,'fisher'),
            (38598,38607,'AC'),(38608,38616,'coherence'),(38617,38622,'bulk'),(38623,38629,'search'),(38630,38634,'publication')]:
        rid=node('phase-'+label,label+' phase','theory264-plan.md',work_records=[w for w in work_refs if start<=w['work']<=end])
        edge('phase-'+label,rid,center,'phase-provenance-not-new-theorem','theory264-plan.md')
    coordinates=[]
    specs=[
        ('cover-degrees',[8,64,2],['curve_degree','product_degree','exceptional_multiplicity'],'plane-cover-transport','Z','NamedFiniteFlatDegreeAndMultiplicity'),
        ('plane-central-incidence',[14,16,8],['components','reduced_nodes','new_exceptionals'],'plane-cover-transport','Z','NamedModelIncidenceCounts'),
        ('leaf-fisher-ranks',[27,6,4,2],['support','full_rank','coarse_rank','loss_rank'],'statistical-fold','Q','PositiveLeafStatisticalFoldRanks'),
        ('plucker-law',[9,1444,2],['trees','normalizer','vertex_log_rank'],'plucker','Q','SourceChartSquaredPluckerProfile'),
        ('nonadditive-ranks',[1,1,1],['full','coarse','loss'],'statistical-fold','Q','NonAdditiveFisherRankControl'),
        ('coherence-stage-ranks',[2,3,3,2],['degree0','degree1','degree2','degree3'],'coherent-roos','Q[[t]]','NamedFreeModuleRanks'),
        ('theta-rotation-genera',[1,0],['same_order','opposite_order'],'ac-geometry','Z','CappedRibbonGraphGenus'),
        ('AC-move-alphabets',[14,257],['ordinary_rank2','stable_rank_at_most8'],'ac-replay','Z','FrozenMoveSpecificationCardinality')]
    components={s:(p,r) for s,_,p,r,_ in COMPONENTS}
    for slug,values,labels,target,coefficient,kind in specs:
        path,receipt=components[target]; typed={'carrier':'Theory264/'+slug,'coefficient':coefficient,
            'coordinate_type':kind,'values':values,'axes':[{'name':'labelled_quantity','labels':labels}]}
        row={'schema':'Theory264Coordinate-v1','id':'coord-t264-'+slug,**typed,'shape':[len(values)],
            'observer':kind,'normalization':'exact named receiver and ordered axes; not general identification',
            'exact':True,'guards':GUARDS+[next(c[4] for c in COMPONENTS if c[0]==target)],
            'authority':'main-adjudicated scoped quantity','provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},
            'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value([len(values)]),
            'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coordinates.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id'],coordinate_registry=CURRENT['coordinates'])
        edge('coord-'+slug,rid,'t264-'+target,'typed-coordinate-address',receipt)
    pc=load(PARENT['coordinates']);raw=''.join(canonical(r)+'\n' for r in coordinates).encode();cp='theory264-coordinate-delta.jsonl'
    cm={'schema':'Theory264CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
        'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
        'parent_count':pc['target_count'],'new_count':len(coordinates),'target_count':pc['target_count']+len(coordinates),
        'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coordinates,'automatic_promotions':0,'main_adjudicated':True}
    cm['digest']=digest_value(cm);outputs[cp]=raw;outputs[CURRENT['coordinates']]=json_data(cm)
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();gp='atlas-deltas/theory264/grammar.jsonl'
    outputs[gp]=raw; outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta',
        'parent_manifest':PARENT['grammar'],'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),
        'parent_length':len(og),'parent_target_digest':digest_value(og),'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),
        'delta_length':len(grammar),'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(load(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory264-liftable-geometry/v1',parent=PARENT['atlas'],work=38634,
        grammar=CURRENT['grammar'],halo='halo-deltas/theory264/manifest.json',
        review_registry={**pin(CURRENT['registry']),'count':coverage['combined_reviewed'],'authority':'source-role-only'},
        coverage_funnel=coverage,main_mathematics=pin(MAIN),
        active_search={'entrypoint':'apoly/theory264_live_search.py','class':'AtlasObjectBoundSearch',
            'implementation_freeze':pin('theory264-search-freeze-v2.json'),'native_objects':pin('theory264-native-objects.json'),
            'default_review_registry':CURRENT['registry'],'all_atlas_records_are_composable':False,'automatic_promotions':0},
        coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
        phase_grouped_work_records={'first':38579,'last':38634,'count':56,'records':work_refs,'not_additional_theorems':True},
        global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
        new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
        final_validation={'path':'theory264-validation.json','pin_deferred_to_closure':True},
        literature_contacts={'review':pin('theory264-corpus-review.json'),'authority':'source contracts only; main synthesis separate'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
        {'id':'T263-RESIDUAL-hodge-bridge','scope':'named plane-node comparison filled','remaining':'octic join and singular regulator','evidence':'theory264-plane-cover.md'},
        {'id':'T263-RESIDUAL-filtered-roos-transport','scope':'specified triangles and stationary integral solid model','remaining':'arbitrary coherence and completed base change','evidence':'theory264-transport.md'}]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory264/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    manifest={'format_version':2,'parent_manifest':PARENT['atlas'],'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),
        'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,'collections':collections,
        'target_semantic_digest':digest_value(target)};outputs[CURRENT['atlas']]=json_data(manifest)
    report={'schema':'Theory264Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
        'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
        'coordinates_added':len(coordinates),'work_addresses':56,'source_role_coverage':coverage['combined_reviewed'],
        'automatic_promotions':0,'all_generic_grammar_semantic_executable':False,'current':CURRENT}
    outputs['theory264-publication.json']=json_data(report)
    for p,data in outputs.items():assert not (ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==manifest['target_semantic_digest']
    print(json.dumps(report,indent=2))

if __name__=='__main__':build()

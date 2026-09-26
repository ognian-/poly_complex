"""Main-owned typed, append-only mathematical publication after local review."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory274_live_search_current import CURRENT as PARENT
from theory275_live_search_current import CURRENT

MAIN='theory275-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local admission',
 'preserve carrier, coefficient, native realization, domain, grading and variance',
 'source similarity and reading roles are not native object bindings',
 'proofs, hostiles and alternate paths retained; no global conjecture discharge']
COMP=[
 ('hodge','Actual support elliptic correspondence and anti-character response','theory275-hodge.md','theory275-hodge-review.json',
  ['Hodge','Chow','fold'],'Ambient Gysin kernel, epsilon compatibility, global operational lift and same-cycle nearby map remain.'),
 ('solid','Faithful row-finite invisible operator algebra','theory275-solid.md','theory275-solid-review.json',
  ['condensed','fold','factorization'],'Only supplied row-finite/common-pole maps; arbitrary native endomorphisms and geometric defect adapter remain.'),
 ('recurrence','Native recurrence fibers and completion-sensitive inverses','theory275-solid.md','theory275-solid-review.json',
  ['condensed','p-adic','automata'],'Monic A versus C receivers differ; nonmonic 1-2L and scalar2 not invertible; general denominator classification remains.'),
 ('spectral','Native group-ring product boundary and repeated Mellin poles','theory275-spectral.md','theory275-spectral-review.json',
  ['discrete-Lie','RDIC','Fox-H','factorization'],'Not the full torus cellular complex; dependent factors, twists and nonabelian or tube-algebra receivers remain.'),
 ('covers','Exact finite quotient residuals and moment alias threshold','theory275-spectral.md','theory275-spectral-review.json',
  ['fold','L2','spectral'],'Fixed-r abelian family only; finite ordinary determinant is zero, pseudodeterminant differs.'),
 ('equations','Reflection preserves but need not reflect equations','theory275-corpus.md','theory275-corpus.json',
  ['ETP','automata','fold'],'Expanded unital associative signature; no historical ETP pair or supplied signature adapter.'),
 ('search','Ordered role matching with guarded coinput visibility','theory275-search.md','theory275-search-review.json',
  ['reflection','multiscale','meta-grammar'],'Outcome-informed correction; positive fields are not semantic truth; no automatic native binding or global recall.'),
 ('formal','General shift and correspondence Lean kernels','theory275-formal.md','theory275-formal.json',
  ['formalization'],'Native category, Chow geometry and analytic convergence remain written proofs, not formalized by proxy.'),
 ('halo','Fresh blind questions and scoped conditioned benchmark advances','theory275-conditioned-halo.md','theory275-conditioned-halo.json',
  ['benchmarks'],'All15 standing hard gates remain open; no fake adapter for unchanged clients.'),
 ('policy','Verifier-constrained canonical trajectory readiness','theory275-policy.md','theory275-policy.json',
  ['trajectory-policy'],'No independent temporal/whole-lineage learned evaluation; training remains disabled.')]
WORKS=[
 ('Pinned first autonomous successor','theory275-plan.md'),
 ('Fresh blind four-client interface questions','theory275-blind-halo.md'),
 ('Actual endpoint support product and elliptic maps','theory275-hodge.md'),
 ('Signed embedded correspondence identification','theory275-hodge.md'),
 ('Independent intersection minus16 and response trace16','theory275-hodge-review.md'),
 ('Support functional and exact ambient descent debt','theory275-hodge.md'),
 ('Native row-finite matrix construction','theory275-solid.md'),
 ('Finite-column ideal and infinite-rank converse','theory275-solid-review.md'),
 ('Uniform-pole versus unrestricted product operators','theory275-solid.md'),
 ('Native monic recurrence fibers and inverses','theory275-solid.md'),
 ('Completed inverse beyond row-finite quotient','theory275-solid-review.md'),
 ('Integral nonmonic recurrence p-adic residual','theory275-solid.md'),
 ('Native abelian group-ring spectral receiver','theory275-spectral.md'),
 ('Repeated Mellin poles and real heat asymptotic','theory275-spectral.md'),
 ('Finite-cover kernel and pseudodeterminant','theory275-spectral-review.md'),
 ('Exact moment aliasing and product versus sum hostile','theory275-math-checks.json'),
 ('Read-only source boundary and orthogonal equation control','theory275-corpus.md'),
 ('Four variable-level Lean kernels','theory275-formal.md'),
 ('Prospective role and content search experiment','theory275-search-design.md'),
 ('Retained greedy failure and ordered matching repair','theory275-search-matching-design.md'),
 ('Independent search review and main portfolio adjudication','theory275-search-adjudication.md'),
 ('Maintained operator documentation','theory275-search-manual-snapshot.md'),
 ('Canonical trajectory and learning readiness','theory275-policy.md'),
 ('Conditioned benchmark obligations','theory275-conditioned-halo.md'),
 ('Main mathematical admission and authority boundaries',MAIN),
 ('Synthesis and actual successor frontier','theory275.md')]
SCHEMAS=[
 ('EndpointSupportEllipticResponse',['ActualEndpointSupportProduct','FiniteEllipticMaps','SignedEmbeddedCorrespondence'],
  'SupportAntiCharacterFunctional','theory275-hodge.md'),
 ('RowFiniteInvisibleKernel',['NativeCompactProduct','RowFiniteCommonPoleMatrix','CellularNullReflector'],
  'FiniteColumnKernelCriterion','theory275-solid.md'),
 ('MonicNativeRecurrence',['ActualProductReceiver','MonicIntegralRecurrence','CommonPoleGuard'],
  'FiniteCellRecurrenceSplitting','theory275-solid.md'),
 ('CompleteUnitInverse',['DerivedCompleteNativeProduct','PolynomialUnitModuloT','CompatibleReductions'],
  'NativeCompletedOperatorInverse','theory275-solid.md'),
 ('IntegralRecurrenceObstruction',['CompactNativeRecurrenceCofiber','InfiniteRankSectionQuotient'],
  'NonzeroInvisibleCofiber','theory275-solid.md'),
 ('GroupProductMellin',['AbelianGroupRingProductBoundary','HaarTrace','IntegralStrip'],
  'NativeMultiplicitySensitiveMellinPacket','theory275-spectral.md'),
 ('CyclicProductCover',['FixedProductBoundary','ActualCyclicQuotient','TraceNormalization'],
  'KernelPseudodeterminantAndMomentResidual','theory275-spectral.md'),
 ('OrderedCoinputMatching',['OrderedReadingRoles','PositiveFieldEligibility','DistinctNonoverlayIngredients'],
  'GuardedReadingPortfolio','theory275-search.md'),
 ('EquationReflectionHostile',['NativeOneSidedShift','FiniteCellDefect','NullReflector'],
  'NonEquationReflectingQuotientControl','theory275-corpus.md')]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,r,_,_ in COMP}|{r for _,_,p,r,_,_ in COMP}
    paths|={'theory275-search-config.json','theory275-search-manual-snapshot.md','theory275-search-adjudication.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    outputs={};works=[]
    for n,(title,path) in enumerate(WORKS,38988):
        ep=f'evidence/Theory275-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory275WorkEvidence-v1','work':n,'title':title,
          'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
          'authority':'fine-grained recovery address; not an additional theorem'})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate proof paths.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS}
    def node(slug,title,path,**kw):
        rid='t275-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory275',
          'carrier':path,'receiver':title,'evidence':pin(path),
          'fiber':{'carrier':path,'grading':'address rank; not chain degree or trace rank'},
          'status':'main-adjudicated scoped record','semantic_executable':False,'automatic_promotions':0,**kw})
        return rid
    def edge(slug,a,b,path):
        new['edges'].append({'id':'t275-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0})
    center=node('theory','Native invisible operators, elliptic support response and group Mellin collisions',MAIN)
    for slug,title,path,receipt,lines,debt in COMP:
        rid=node(slug,title,path,mathematical_lineages=lines,scoped_receipt=pin(receipt))
        edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T275-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':path,'receiver':title,'evidence':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T275-RESIDUAL-'+slug,'carrier':rid,
          'observer':'named receiver-local residual','kernel':debt,'zero_means':'native input supplied and checked',
          'status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,path in [
      ('t274-hodge-eight','t275-hodge','support-response-not-yet-ambient-pairing','theory275-hodge.md'),
      ('t274-solid','t275-solid','effective-native-operator-ideal','theory275-solid.md'),
      ('t275-solid','t275-recurrence','coefficient-sensitive-native-inverses','theory275-solid.md'),
      ('t274-collision','t275-spectral','new-group-receiver-not-same-measure','theory275-spectral.md'),
      ('t275-spectral','t275-covers','actual-finite-quotient-residual','theory275-spectral.md'),
      ('t275-solid','t275-equations','quotient-equation-reflection-hostile','theory275-corpus.md'),
      ('t274-search','t275-search','preserved-failure-and-ordered-role-repair','theory275-search-adjudication.md')]:edge(slug,a,b,path)
    for slug,parts,path in [
      ('native-defect',['solid','recurrence','equations'],'theory275-solid.md'),
      ('trace-factorization',['spectral','covers','formal'],'theory275-spectral.md'),
      ('response-authority',['hodge','search','halo'],MAIN)]:
        new['higher_cells'].append({'id':'t275-cell-'+slug,'rank':2,'incidence':['t275-e-'+p for p in parts],
          'evidence':pin(path),'guards':GUARDS,'status':'guarded relation diagram; no cross-receiver equality inferred'})
    grammar=[]
    for name,ins,out,path in SCHEMAS:
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory275['+name+']',
          'arity':len(ins),'input_sorts':ins,'output_sort':out,'guards':GUARDS,
          'status':'main-reviewed mathematical proposal schema','semantic_executable':False,
          'executor':None,'evidence':path,'receipt':pin(path),'automatic_promotions':0,
          'native_binding':'not implied by declaring a sort'})
    specs=[
      ('elliptic',[2,4,2,-16,16],['degree_f','degree_g','H1_response_rank','D_square','response_trace'],'hodge',
       'SupportCorrespondenceProfile',{'coefficient':'Q','carrier':'T x C and actual open support','ambient_descent':False}),
      ('common-pole',[0,1],['fiber_rank_on_G','fiber_rank_on_X'],'recurrence',
       'ReceiverDependentRecurrenceFiber',{'coefficient':'C=Z[[t]][1/t]','polynomial':'z-t^-1','rank_over':'R-native free object'}),
      ('pole',[1,2,3,4],['r1','r2','r3','r4'],'spectral','MellinPoleMultiplicity',
       {'coefficient':'C','pole':'s=1/2','operator':'product circle boundary Laplacian','same_Betti_logdet_NS':[0,0,1]}),
      ('cover-nullity',[5,19],['N3_r2','N3_r3'],'covers','FiniteCoverKernelDimension',
       {'coefficient':'C','unnormalized':True,'general_formula':'N^r-(N-1)^r'}),
      ('cover-pdet',[6561,282429536481],['N3_r2','N3_r3'],'covers','FiniteCoverPseudodeterminant',
       {'coefficient':'Z','omit_kernel':True,'ordinary_determinant':0}),
      ('formal',[4],['general_variable_theorems'],'formal','FormalKernelCount',
       {'coefficient':'Z','deep_geometry_formalized':False})]
    coords=[];comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    for slug,values,labels,target,kind,scope in specs:
        path,receipt=comp[target]
        typed={'carrier':'Theory275/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope};shape=[len(values)]
        row={'schema':'Theory275Coordinate-v1','id':'coord-t275-'+slug,**typed,'shape':shape,
          'observer':kind,'normalization':'named guarded quantities; no value-only equivalence','exact':True,
          'guards':GUARDS,'authority':'main-adjudicated scoped quantities',
          'provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},'automatic_promotions':0,
          'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t275-'+target,receipt)
    pc=read(PARENT['coordinates']);cp='theory275-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory275CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
      'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
      'parent_count':pc['target_count'],'new_count':len(coords),'target_count':pc['target_count']+len(coords),
      'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,'automatic_promotions':0,'main_adjudicated':True}
    cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory275/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory275-native-operators/v1',parent=PARENT['atlas'],
      work=38987+len(WORKS),grammar=CURRENT['grammar'],halo='halo-deltas/theory275/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory275_live_search_current.py',
        'immutable_configuration':pin('theory275-search-config.json'),'manual_snapshot':pin('theory275-search-manual-snapshot.md'),
        'role_matching':'opt-in campaign pilot, not default ranking','native_objects':pin('theory269-native-objects.json'),
        'reading_contracts':pin('theory273-reading-library-v1.json'),'default_review_registry':CURRENT['registry'],
        'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':38988,'last':38987+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory275-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory275-corpus.json'),'authority':'source-scoped prerequisite and local consequence'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
      {'id':'T274-RESIDUAL-hodge','scope':'explicit support anti-character functional evaluated at16','remaining':'ambient descent and same-cycle transport','evidence':'theory275-hodge.md'},
      {'id':'T274-RESIDUAL-solid','scope':'exact native row-finite kernel and recurrence cofibers','remaining':'geometric receiver and further denominator classification','evidence':'theory275-solid.md'},
      {'id':'T274-RESIDUAL-mellin','scope':'actual group-ring receiver for repeated poles','remaining':'different measure; no tube algebra or general group theorem','evidence':'theory275-spectral.md'},
      {'id':'T274-RESIDUAL-search','scope':'field-positive ordered-role correction tested','remaining':'independent future evaluation and native missing maps','evidence':'theory275-search-adjudication.md'}]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory275/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory275-publication.json']=json_data({'schema':'Theory275Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'new':overlay['new_counts'],'grammar_added':len(grammar),'coordinates_added':len(coords)},flush=True)

if __name__=='__main__':build()

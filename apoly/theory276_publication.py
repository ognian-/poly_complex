"""Main-owned typed, append-only mathematical publication after local review."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory275_live_search_current import CURRENT as PARENT
from theory276_live_search_current import CURRENT

MAIN='theory276-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local admission',
 'preserve carrier, coefficient, native realization, domain, grading and variance',
 'source similarity and reading roles are not native object bindings',
 'proofs, hostiles and alternate paths retained; no global conjecture discharge']
COMP=[
 ('hodge','Full affine support functional and explicit ambient residual','theory276-hodge.md','theory276-hodge-review.json',
  ['Hodge','Chow','fold'],'Evaluate anti-character residual K+−K−, full Gysin kernel and projective infinity; global outputs remain.'),
 ('solid','Native arithmetic recurrence cofibers and rational invisibility','theory276-solid.md','theory276-solid-review.json',
  ['condensed','fold','factorization'],'No arbitrary polynomial denominator classification or geometric perfectoid receiver.'),
 ('recurrence','Arithmetic towers, prime-support decomposition and slope-sensitive maps','theory276-solid.md','theory276-solid-review.json',
  ['condensed','p-adic','automata'],'Prime-support decomposition is not full isomorphism classification; slope separation applies only to equivariant maps.'),
 ('spectral','Root-incidence group boundary and scaled Dyson Mellin receiver','theory276-spectral.md','theory276-spectral-review.json',
  ['Coxeter','RDIC','Fox-H','factorization'],'A-family only; not full torus homology, arbitrary root arrangements, building or subfactor identification.'),
 ('covers','Finite collision residuals and unequal-beta spectral factorization','theory276-spectral.md','theory276-spectral-review.json',
  ['fold','L2','spectral'],'Equality of probability laws is not chain equivalence; fixed-k cover limit and pseudodeterminant guard.'),
 ('corpus','Source Gysin challenge and historical reopening','theory276-corpus.md','theory276-corpus.json',
  ['Hodge','literature','ETP'],'Source hypotheses and local tube comparison do not prove global Chow descent or historical equation reflection.'),
 ('search','Mixed-arity portfolio with aggregate repair budget','theory276-search.md','theory276-search-review.json',
  ['reflection','multiscale','meta-grammar'],'Reading proposals only; field positivity does not understand negation; baseline losses and explicit caps retained.'),
 ('formal','Four variable-level algebra and descent Lean kernels','theory276-formal.md','theory276-formal.json',
  ['formalization'],'Native category, Chow geometry and analytic convergence remain written/source-scoped proofs.'),
 ('halo','Fresh blind and conditioned four-client packets','theory276-conditioned-halo.md','theory276-conditioned-halo.json',
  ['benchmarks'],'All15 standing hard gates remain open.'),
 ('policy','Canonical grouped trajectory readiness','theory276-policy.md','theory276-policy.json',
  ['trajectory-policy'],'No independent temporal/whole-lineage learned evaluation; training remains disabled.')]

WORKS=[
 ('Pinned second autonomous successor','theory276-plan.md'),
 ('Fresh blind four-client interface questions','theory276-blind-halo.md'),
 ('Actual cone support Chow presentation','theory276-hodge.md'),
 ('Deleted-locus extension of elliptic response','theory276-hodge.md'),
 ('Epsilon union gluing and response32','theory276-hodge.md'),
 ('Principal divisor produces ambient residual surfaces','theory276-hodge.md'),
 ('Independent support and divisor review','theory276-hodge-review.md'),
 ('Native arithmetic recurrence realization','theory276-solid.md'),
 ('Integral section quotient and nonzero invisible cofiber','theory276-solid.md'),
 ('Prime-local reduction and rational invisible action','theory276-solid.md'),
 ('Actual inverse tower and prime-support decomposition','theory276-solid.md'),
 ('Underlying equivalence versus slope intertwiners','theory276-solid-review.md'),
 ('Dependent A2 root-product group receiver','theory276-spectral.md'),
 ('Dyson source and scaled Fox-H heat packet','theory276-spectral.md'),
 ('Unequal-beta positive spectral law','theory276-spectral.md'),
 ('Independent local A2 asymptotic and finite matrix checks','theory276-spectral-review.md'),
 ('Exact root-cover rank pseudodeterminant and alias guard','theory276-spectral.json'),
 ('Read-only corpus and orthogonal reopening','theory276-corpus.md'),
 ('Four reusable formal kernels','theory276-formal.md'),
 ('Prospectively frozen mixed-arity experiment','theory276-search-design.md'),
 ('Aggregate cost and diverse reading portfolios','theory276-search.md'),
 ('Independent search review and main adjudication','theory276-search-adjudication.md'),
 ('Maintained search documentation','theory276-search-manual-snapshot.md'),
 ('Canonical trajectory and learning readiness','theory276-policy.md'),
 ('Conditioned benchmark obligations','theory276-conditioned-halo.md'),
 ('Main mathematical admission and authority boundaries',MAIN),
 ('Synthesis and actual successor frontier','theory276.md')]

SCHEMAS=[
 ('ConeSupportResponse',['ActualConeSupport','LineBundleChowQuotient','BoundaryAnnihilatingFunctional'],
  'FullAffineSupportResponse','theory276-hodge.md'),
 ('UnionSupportGluing',['TwoSupportComponents','IntersectionCycleGenerators','CompatibleFunctionals'],
  'GluedSupportFunctional','theory276-hodge.md'),
 ('AmbientResidualTransfer',['NativeIntegralThreefold','PrincipalDivisorFactorization','BoundaryMultiplicityCheck'],
  'SameCycleAmbientResidual','theory276-hodge.md'),
 ('ArithmeticNativeCofiber',['CompactNativeProduct','CoprimeIntegerRecurrence','ActualDerivedCotensor'],
  'NonzeroRationalInvisibleCofiber','theory276-solid.md'),
 ('PrimeSupportDecomposition',['NativeArithmeticTower','FiniteBezoutCRT','CellularNullReflector'],
  'PrimeSupportDirectSumWithSlopeGuard','theory276-solid.md'),
 ('RootIncidenceMellin',['IntegralATypeRootBoundary','PositiveGroupTrace','DysonIntegralDomain'],
  'ScaledGammaHeatPacket','theory276-spectral.md'),
 ('RootBetaLaw',['RootSpectralMoments','CompactSpectralSupport','UnequalBetaMoments'],
  'PositiveMeasureEqualityNotChainMap','theory276-spectral.md'),
 ('RootFiniteCover',['FixedRootBoundary','ActualCyclicQuotient','CollisionMultiplicity'],
  'FiniteKernelPseudodeterminantResidual','theory276-spectral.md'),
 ('MixedArityReading',['OrderedDistinctRolePools','UnaryMechanismChannel','AggregateRepairBudget'],
  'GuardedMixedArityPortfolio','theory276-search.md')]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,r,_,_ in COMP}|{r for _,_,p,r,_,_ in COMP}
    paths|={'theory276-search-config.json','theory276-search-manual-snapshot.md','theory276-search-adjudication.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    outputs={};works=[]
    for n,(title,path) in enumerate(WORKS,39014):
        ep=f'evidence/Theory276-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory276WorkEvidence-v1','work':n,'title':title,
          'source':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0,
          'authority':'fine-grained recovery address; not an additional theorem'})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate proof paths.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    new={c:[] for c in COLS}
    def node(slug,title,path,**kw):
        rid='t276-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory276',
          'carrier':path,'receiver':title,'evidence':pin(path),
          'fiber':{'carrier':path,'grading':'address rank; not chain degree or trace rank'},
          'status':'main-adjudicated scoped record','semantic_executable':False,'automatic_promotions':0,**kw})
        return rid
    def edge(slug,a,b,path):
        new['edges'].append({'id':'t276-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0})
    center=node('theory','Affine Chow residuals, arithmetic invisible towers and root-spectral geometry',MAIN)
    for slug,title,path,receipt,lines,debt in COMP:
        rid=node(slug,title,path,mathematical_lineages=lines,scoped_receipt=pin(receipt))
        edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T276-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':path,'receiver':title,'evidence':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T276-RESIDUAL-'+slug,'carrier':rid,
          'observer':'named receiver-local residual','kernel':debt,'zero_means':'native input supplied and checked',
          'status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,path in [
      ('t275-hodge','t276-hodge','affine-extension-and-ambient-residual','theory276-hodge.md'),
      ('t275-solid','t276-solid','native-arithmetic-cofiber','theory276-solid.md'),
      ('t276-solid','t276-recurrence','prime-support-versus-slope','theory276-solid.md'),
      ('t275-spectral','t276-spectral','joint-dependence-changes-exponent','theory276-spectral.md'),
      ('t276-spectral','t276-covers','positive-law-and-finite-cover-residual','theory276-spectral.md'),
      ('t276-hodge','t276-corpus','global-gysin-versus-local-tube','theory276-corpus.md'),
      ('t275-search','t276-search','mixed-arity-and-aggregate-budget','theory276-search-adjudication.md')]:edge(slug,a,b,path)
    for slug,parts,path in [
      ('native-action-and-cofiber',['solid','recurrence','formal'],'theory276-solid.md'),
      ('root-law-and-cover',['spectral','covers'],'theory276-spectral.md'),
      ('affine-response-source-guard',['hodge','corpus','halo'],MAIN)]:
        new['higher_cells'].append({'id':'t276-cell-'+slug,'rank':2,'incidence':['t276-e-'+p for p in parts],
          'evidence':pin(path),'guards':GUARDS,'status':'guarded relation diagram; no cross-receiver equality inferred'})
    grammar=[]
    for name,ins,out,path in SCHEMAS:
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory276['+name+']',
          'arity':len(ins),'input_sorts':ins,'output_sort':out,'guards':GUARDS,
          'status':'main-reviewed mathematical proposal schema','semantic_executable':False,
          'executor':None,'evidence':path,'receipt':pin(path),'automatic_promotions':0,
          'native_binding':'not implied by declaring a sort'})
    specs=[
      ('support',[16,16,32,-64],['epsilon_plus','epsilon_minus','glued_response','forced_residual_response'],'hodge',
       'AffineSupportResponseProfile',{'coefficient':'Q','carrier':'D_+ union D_- in affine endpoint X','ambient_descent':False}),
      ('prime-support',[2,3],['first_prime','second_prime'],'recurrence',
       'ArithmeticPrimeSupport',{'coefficient':'Z','example_denominator':6,'decomposition':'W_1,6 = W_1,2 directsum W_1,3; no slope-intertwining claim'}),
      ('root-exponent',['1/2','1/3','1/4','1/5'],['k2','k3','k4','k5'],'spectral',
       'TraceSpectralExponent',{'coefficient':'Q','Mellin_pole_order':1,'NS_normalization':'twice exponent','chain_degrees':[1,0],'module_ranks':[1,1]}),
      ('root-moment',[2,6,24,120],['k2','k3','k4','k5'],'spectral',
       'FirstTraceMoment',{'coefficient':'Z','normalization':'Haar probability trace','formula':'k!'}),
      ('cover-nullity',[7,58],['N3_k3','N4_k4'],'covers','FiniteRootCoverKernelDimension',
       {'coefficient':'Z','unnormalized':True,'formula':'N^(k-1)-(N-1)_(k-1)'}),
      ('cover-pdet',[729,281474976710656],['N3_k3','N4_k4'],'covers','FiniteRootCoverPseudodeterminant',
       {'coefficient':'Z','omit_kernel':True,'ordinary_determinant':0}),
      ('formal',[4],['general_variable_theorems'],'formal','FormalKernelCount',
       {'coefficient':'Z','deep_geometry_formalized':False})]
    coords=[];comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    for slug,values,labels,target,kind,scope in specs:
        path,receipt=comp[target]
        typed={'carrier':'Theory276/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope};shape=[len(values)]
        row={'schema':'Theory276Coordinate-v1','id':'coord-t276-'+slug,**typed,'shape':shape,
          'observer':kind,'normalization':'named guarded quantities; no value-only equivalence','exact':True,
          'guards':GUARDS,'authority':'main-adjudicated scoped quantities',
          'provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},'automatic_promotions':0,
          'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t276-'+target,receipt)
    pc=read(PARENT['coordinates']);cp='theory276-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory276CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
      'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
      'parent_count':pc['target_count'],'new_count':len(coords),'target_count':pc['target_count']+len(coords),
      'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,'automatic_promotions':0,'main_adjudicated':True}
    cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory276/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory276-arithmetic-root-residuals/v1',parent=PARENT['atlas'],
      work=39013+len(WORKS),grammar=CURRENT['grammar'],halo='halo-deltas/theory276/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory276_live_search_current.py',
        'immutable_configuration':pin('theory276-search-config.json'),'manual_snapshot':pin('theory276-search-manual-snapshot.md'),
        'mixed_arity':'opt-in campaign pilot, not default ranking','native_objects':pin('theory269-native-objects.json'),
        'reading_contracts':pin('theory273-reading-library-v1.json'),'default_review_registry':CURRENT['registry'],
        'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39014,'last':39013+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory276-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory276-corpus.json'),'authority':'source-scoped prerequisite and local consequence'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
      {'id':'T275-RESIDUAL-hodge','scope':'full affine support gluing and actual ambient residual representative','remaining':'residual nonvanishing, full Gysin kernel and projective infinity','evidence':'theory276-hodge.md'},
      {'id':'T275-RESIDUAL-recurrence','scope':'native arithmetic towers, rational invisibility and prime-support decomposition','remaining':'higher recurrence operators and geometric receiver','evidence':'theory276-solid.md'},
      {'id':'T275-RESIDUAL-spectral','scope':'A-type dependent factors, scaled Mellin law and finite covers','remaining':'general arrangements and nonabelian receivers','evidence':'theory276-spectral.md'},
      {'id':'T275-RESIDUAL-search','scope':'prospective mixed-arity and aggregate-cost experiment','remaining':'native binding and portfolio tradeoffs; no global recall theorem','evidence':'theory276-search-adjudication.md'}]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory276/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory276-publication.json']=json_data({'schema':'Theory276Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'new':overlay['new_counts'],'grammar_added':len(grammar),'coordinates_added':len(coords)},flush=True)

if __name__=='__main__':build()

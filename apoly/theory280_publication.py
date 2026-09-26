"""Main-only append-only publication after independent receiver reviews."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory279_live_search_current import CURRENT as PARENT
from theory280_live_search_current import CURRENT

MAIN='theory280-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'retain coefficient, carrier, domain, action, orientation, grading and native realization',
 'source similarity and matching sorts do not bind records to native inputs',
 'finite checks, written proofs, source authority and formal kernels remain distinct']
COMP=[
 ('hodge','Actual product-open trace and full normalization blowup','theory280-hodge.md','theory280-hodge-review.json',
  ['Hodge','Chow','fold'],'Actual weight-four pullback value, full support kernel and projective endpoint remain.'),
 ('solid','Faithful completed native scalar algebra and coherent jets','theory280-solid.md','theory280-solid-review.json',
  ['condensed','factorization','p-adic'],'Full endomorphism dg algebra, center, higher maps and geometric perfectoid receiver remain.'),
 ('spectral','Persistent Fourier relations and disconnected trace laws','theory280-spectral.md','theory280-spectral-review.json',
  ['spectral','fold','RDIC','Fox-H'],'General nonabelian and determinant-class approximation remain; finite prefixes cannot prove persistence.'),
 ('AC','Paid Nielsen transport and cost-aware bounded construction','theory280-ac-proof.md','theory280-ac-review.json',
  ['Andrews-Curtis','Work2','fold','automata'],'Generic primitive recognition, Pareto scheduling and difficult AC instances remain.'),
 ('mellin','Controlled split-pole confluence of the actual Mellin germ','theory280-mellin.md','theory280-mellin-review.json',
  ['Fox-H','EML','factorization','fold'],'Other collisions, contour walls and native spectral clients remain.'),
 ('corpus','Relative mixed-cone duality and source-scoped boundary control','theory280-corpus.md','theory280-corpus.json',
  ['literature','Hodge'],'Sources do not compute the actual cycle trace.'),
 ('search','Matched role search with source-deep adjudication','theory280-search.md','theory280-search-review.json',
  ['reflection','mechanism-search'],'No new ingredient, automatic binding or measured global ranking gain.'),
 ('native','Supplied relation-lattice exact moment constructor','theory280-native.md','theory280-native-review.json',
  ['spectral','search'],'Literal bounded input only; no inferred infinite convergence.'),
 ('formal','Sheet polynomial and paid group transport kernels','theory280-formal.md','theory280-formal.json',
  ['formalization','AC','Fox-H'],'Deep geometric, analytic and native-category proofs remain written mathematics.'),
 ('halo','Fresh blind and conditioned four-client halo','theory280-conditioned-halo.md','theory280-conditioned-halo.json',
  ['benchmarks'],'All fifteen inherited hard gates remain open.'),
 ('policy','Grouped canonical trajectories and readiness evaluation','theory280-policy.md','theory280-policy.json',
  ['trajectory-policy'],'No trained policy or independent learned holdout gain.')]
WORKS=[
 ('Pinned successor and inherited obligations','theory280-plan.md'),
 ('Fresh blind four-client sentinel','theory280-blind-halo.md'),
 ('Equivariant acyclic divisor cuts','theory280-hodge.md'),
 ('Non-Tate boundary channel and exact localization','theory280-hodge.md'),
 ('Actual product-open compact-support trace','theory280-hodge.md'),
 ('Full-center blowup and normalization','theory280-hodge.md'),
 ('Degree-eight boundary across excluded points','theory280-hodge.md'),
 ('Native inverse-limit coefficient algebra','theory280-solid.md'),
 ('Compact-source faithfulness theorem','theory280-solid.md'),
 ('Strict enlargement and native geometric-series inverse','theory280-solid.md'),
 ('Noncommuting localization and completion','theory280-solid.md'),
 ('Coherent truncated scalar actions on arithmetic jets','theory280-solid.md'),
 ('Persistent Fourier subgroup classification','theory280-spectral.md'),
 ('Disconnected zero-mass and reduced determinant limits','theory280-spectral.md'),
 ('Exact eventually stationary Fourier moments','theory280-spectral.md'),
 ('Two-component heat law and erased-component residual','theory280-spectral.md'),
 ('Paid automorphism transport theorem','theory280-ac-proof.md'),
 ('Strict Nielsen-exposed word family','theory280-ac-proof.md'),
 ('Prospective cost-aware AC comparison','theory280-ac.md'),
 ('Retained resource-tradeoff controls','theory280-ac.md'),
 ('Uniform split-pole contour and differential equation','theory280-mellin.md'),
 ('Stable confluent divided-difference basis','theory280-mellin.md'),
 ('Actual germ matching and sheet degeneration','theory280-mellin.md'),
 ('Independent mathematical review and main admission','theory280-main-integration.md'),
 ('Read-only source and historical surprise intake','theory280-corpus.md'),
 ('Corrected Wave37 mechanisms and nonclaims','theory280-wave37-admission.md'),
 ('Reusable Lean kernels and retained failures','theory280-formal.md'),
 ('Frozen matched role searches','theory280-search.md'),
 ('Source-deep fixed-reservation adjudication','theory280-search-adjudication.md'),
 ('Supplied lattice moment interface and hostile probes','theory280-native.md'),
 ('Conditioned benchmark closure and grouped policy evaluation','theory280-conditioned-halo.md'),
 ('Atlas grammar and coordinate publication','theory280-main-integration.md'),
 ('Search manual and current endpoint validation','theory280-search.md'),
 ('Synthesis and strongest successor','theory280.md')]
SCHEMAS=[
 ('ProductOpenTrace',['ActualProperNormalization','EquivariantLocalizationSequence','ProperDegreeFourProductCover'],'LiftIndependentActualTrace','hodge'),
 ('FullNormalizationBlowup',['ActualReducedCycle','InvertiblePulledBackCenterIdeal','ClosedChartLift'],'SameCycleStrictTransformNormalization','hodge'),
 ('FaithfulNativeScalar',['NativeCompletedCoefficientAlgebra','CompactSourceFiniteCellObstruction','SpecifiedQuotientAction'],'FaithfulCompletedScalarSubalgebra','solid'),
 ('NativeScalarJets',['FaithfulNativeScalarAction','CoherentJordanAction'],'FaithfulTruncatedScalarAction','solid'),
 ('PersistentFourierLimit',['FiniteSubgroupSequence','AllCharacterMembershipEventuallyStable'],'PossiblyDisconnectedHaarLimit','spectral'),
 ('ReducedSpectralLimit',['PersistentFourierLimit','ThreePrimitiveCharacters','FixedPositiveWeights'],'ZeroMassAndReducedLogLimit','spectral'),
 ('PaidNielsenTransport',['InverseFreeGroupMaps','NativeBasisPath','CoordinateACCertificate'],'PaidLiteralOrdinaryACCertificate','AC'),
 ('ControlledGammaConfluence',['GuardedSplitGammaPacket','UniformContour','StableDividedDifferenceBasis'],'SameGermConfluentMonodromy','mellin'),
 ('RoleSourceAdjudication',['FrozenRoleQuestion','ActualSourcePayloads','ReceiverLocalReview'],'KnownInputOrMissingProducerFeedback','search'),
 ('RelationLatticeMomentExact',['RelationLatticeMomentInput'],'RelationLatticeMomentCertificate','native')]

SCOPED_GUARDS={
 'ProductOpenTrace':['same actual X,K+,N+, projector and U=(hd(b^4+d^4)!=0)',
   'specified localization sequence with rank-two weight-three kernel',
   'proper Cartesian normalization square and dim(N minus N_U)<=1',
   'actual degree-four etale product cover; proper into U, not asserted proper into X'],
 'FullNormalizationBlowup':['actual finite normalizing N_s to reduced K_s in this affine X',
   'center T=(b=d=h=0), pullback ideal(h) invertible',
   'proper closed chart lift and dense h!=0 isomorphism',
   'projective infinity and remaining A1 singularities not resolved'],
 'FaithfulNativeScalar':['specified native completed E-algebra before t-localization and quotient',
   'compact V and inherited compact-source finite-cell factorization criterion',
   'D=Z2[[t]][1/2,1/t], not arbitrary Q2[[t]][1/t]',
   'faithful subalgebra only; no full endomorphism or center computation'],
 'NativeScalarJets':['same specified coherent F-linear D action',
   'finite Jordan length r>=1; construct D[u]/u^r action, not all maps'],
 'PersistentFourierLimit':['finite subgroups of T^2 with normalized Haar',
   'every fixed character membership eventually constant, not finite-prefix inference'],
 'ReducedSpectralLimit':['characters exactly u,v,uv on subgroups of T^2',
   'weights fixed and strictly positive; zeros omitted only in reduced log',
   'actual persistent Fourier limit including all finite components'],
 'PaidNielsenTransport':['literal ordered rank-two free-group relators and fourteen ordinary moves',
   'checked two-sided inverse word substitutions and native basis certificate',
   'expanded conjugations and final inverse-basis correction fully charged'],
 'ControlledGammaConfluence':['Theta=Gamma(s-epsilon)Gamma(s)Gamma(s+epsilon)Gamma(a-s)',
   '5/4<Re(a)<2, abs(epsilon)<1/8, initial abs(Im(L))<2pi',
   'upward initial contour Re(s)=1/2 and actual residue-matched germ'],
 'RoleSourceAdjudication':['frozen first non-overlay reservations, source payloads actually read',
   'reading relevance does not bind source records to constructor inputs'],
 'RelationLatticeMomentExact':['0..2 independent literal integer rows with absolute entries<=32',
   'weights integers1..4, moment integer0..4, coefficient Z',
   'no inference of convergence or source-record binding']}

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,_,_,_ in COMP}|{r for _,_,_,r,_,_ in COMP}
    paths|={MAIN,'theory280-current-config.json','theory280-search-manual-snapshot.md','theory280-search-probes.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    outputs={};works=[]
    for n,(title,p) in enumerate(WORKS,39121):
        ep=f'evidence/Theory280-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory280WorkEvidence-v1','work':n,'title':title,'source':pin(p),
          'main_adjudication':pin(MAIN),'authority':'fine-grained recovery address; not an additional theorem','automatic_promotions':0})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{p}]({p}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate derivations.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    new={c:[] for c in COLS}
    def node(slug,title,p,**kw):
        rid='t280-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory280',
          'carrier':p,'receiver':title,'evidence':pin(p),'status':'main-adjudicated scoped record',
          'fiber':{'carrier':p,'grading':'address rank, not chain degree or trace dimension'},
          'semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,p):
        new['edges'].append({'id':'t280-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(p),'guards':GUARDS,'automatic_promotions':0})
    center=node('theory','Effective native mechanisms and measured information',MAIN)
    for slug,title,p,r,lines,debt in COMP:
        rid=node(slug,title,p,scoped_receipt=pin(r),mathematical_lineages=lines);edge(slug,rid,center,p)
        new['proof_routes'].append({'id':'T280-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':p,'receiver':title,'evidence':pin(p),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T280-RESIDUAL-'+slug,'carrier':rid,'observer':'named receiver-local residual',
          'kernel':debt,'zero_means':'named native obligation actually proved','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,p in [
      ('t279-hodge','t280-hodge','actual-product-open-trace','theory280-hodge.md'),
      ('t279-solid','t280-solid','native-scalar-algebra','theory280-solid.md'),
      ('t279-spectral','t280-spectral','persistent-disconnected-limits','theory280-spectral.md'),
      ('t279-AC','t280-AC','paid-coordinate-extension','theory280-ac-proof.md'),
      ('t273-mellin','t280-mellin','same-germ-confluence','theory280-mellin.md'),
      ('t280-native','t280-spectral','supplied-not-inferred-relation-lattice','theory280-native.md'),
      ('t280-formal','t280-mellin','polynomial-sheet-kernel-not-analytic-proof','theory280-formal.md'),
      ('t279-search','t280-search','matched-roles-and-missing-producer','theory280-search.md')]:edge(slug,a,b,p)
    for slug,inc,p in [('component-residual',['spectral','native','formal'],'theory280-spectral.md'),
      ('paid-coordinates',['AC','formal'],'theory280-ac-proof.md'),
      ('actual-cycle-source',['hodge','corpus','halo'],MAIN),
      ('confluent-extension',['mellin','formal'],'theory280-mellin.md')]:
        new['higher_cells'].append({'id':'t280-cell-'+slug,'rank':2,'incidence':['t280-e-'+s for s in inc],
          'evidence':pin(p),'guards':GUARDS,'status':'guarded relation diagram, not cross-receiver equality'})
    comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    grammar=[]
    for name,ins,out,target in SCHEMAS:
        p=comp[target][0];exe=name=='RelationLatticeMomentExact'
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory280['+name+']','arity':len(ins),
          'input_sorts':ins,'output_sort':out,'guards':GUARDS+SCOPED_GUARDS[name],'status':'reviewed supplied instance' if exe else 'main-reviewed mathematical schema',
          'semantic_executable':exe,'executor':'relation-lattice-moment-exact' if exe else None,'evidence':p,'receipt':pin(p),
          'native_binding':'explicit literal bounded input only; no source casting','automatic_promotions':0})
    specs=[
      ('hodge-localization',[2,4,2,3,4],['boundary rank','middle rank','quotient rank','boundary weight','quotient weight'],'hodge','ExactMixedWeightProfile',{'coefficient':'Q','trace_evaluated':False}),
      ('boundary-cover',[8,1],['etale degree','Cartier multiplicity'],'hodge','FullAffineNormalizationBoundary',{'coefficient':'Q','q_zero_included':True,'projective_infinity_included':False}),
      ('disconnected-law',['1/2',16,768,4],['zero mass','first moment','second moment','reduced determinant'],'spectral','DisconnectedTraceSpectralFingerprint',{'coefficient':'R','subgroup':'T times mu2','weights':[1,2,1]}),
      ('AC-family',['3m+8','4m+4','5m^2+16m+30'],['atoms','peak','work'],'AC','PaidNativeResourceFormula',{'coefficient':'Z','m':'integer>=2','literal_source':'((xy)^m y,(xy)^(m+1)y)','optimality':False}),
      ('AC-panel',[10,8,12,12],['C2 solved','cyclic solved','Nielsen solved','hybrid solved'],'AC','FrozenStructuralSuccessCount',{'coefficient':'Z','structural_cases':12,'nontrivial_controls':2,'generic_distribution':False,'atom_peak_work_caps':[96,96,8192],'native_call_ceiling':4096,'C2_replay_reserve':96,'C2_search_ceiling':4000,'design':'theory280-ac-design.json'}),
      ('gamma-confluence',[2,3,3],['stable Wronskian','generic distinct phases','limiting nilpotent length'],'mellin','GuardedConfluentProfile',{'coefficient':'C','a_guard':'5/4<Re(a)<2','epsilon_guard':'abs(epsilon)<1/8'}),
      ('native-lattice',[2,'1/2',768],['components','zero mass','second moment'],'native','SuppliedLatticeFingerprint',{'coefficient':'Z','basis':[[0,2]],'weights':[1,2,1],'moment_order':2})]
    coords=[]
    for slug,values,labels,target,kind,scope in specs:
        p,r=comp[target];shape=[len(values)]
        typed={'carrier':'Theory280/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope}
        row={'schema':'Theory280Coordinate-v1','id':'coord-t280-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named guarded quantities, not value-only equivalence','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity or symbolic formula','provenance':{**pin(r),'argument':pin(p),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,r,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t280-'+target,r)
    pc=read(PARENT['coordinates']);cp='theory280-coordinate-delta.jsonl';raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory280CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory280/grammar.jsonl';raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']};assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory280-native-response/v1',parent=PARENT['atlas'],work=39120+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory280/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory280_live_search_current.py',
        'immutable_configuration':pin('theory280-current-config.json'),'manual_snapshot':pin('theory280-search-manual-snapshot.md'),
        'native_objects':pin('theory269-native-objects.json'),'reading_contracts':pin('theory273-reading-library-v1.json'),
        'default_review_registry':CURRENT['registry'],'supplied_native_rules':83,'supplied_native_interfaces':89,
        'literal_catalogue_objects':54,'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39121,'last':39120+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory280-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory280-corpus.json'),'authority':'selected source scope, not whole-paper certification'})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory280/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),
      'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory280-publication.json']=json_data({'schema':'Theory280Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'new_counts':overlay['new_counts'],'work_count':len(WORKS),'coordinate_count':cm['target_count']},flush=True)

if __name__=='__main__':build()

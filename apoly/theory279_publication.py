"""Main-only append-only publication after independent receiver reviews."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory278_live_search_current import CURRENT as PARENT
from theory279_live_search_current import CURRENT

MAIN='theory279-main-integration.md'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
GUARDS=['automatic_promotions=0; main receiver-local adjudication',
 'retain coefficient, carrier, domain, action, orientation, grading and native realization',
 'source similarity and matching sorts do not bind records to native inputs',
 'finite checks, written proofs, source authority and formal kernels remain distinct']
COMP=[
 ('hodge','Single-cycle stabilizer and actual response obstruction','theory279-hodge.md','theory279-hodge-review.json',
  ['Hodge','Chow','fold'],'Actual period scalar, full support kernel and projective transport remain.'),
 ('solid','Repeated mixed-place native jets and relative dg composition','theory279-solid.md','theory279-solid-review.json',
  ['condensed','factorization','p-adic'],'Actual coefficient endomorphism algebra, general places and geometric perfectoid receiver remain.'),
 ('spectral','Finite character kernels and logarithmic approximation','theory279-spectral.md','theory279-spectral-review.json',
  ['spectral','fold','RDIC','Fox-H'],'General nonabelian covers and full-law inference from finitely many orders remain unavailable.'),
 ('AC','Cyclic-streaming native relator compiler and exact cost separation','theory279-ac-proof.md','theory279-ac-review.json',
  ['Andrews-Curtis','Work2','fold','automata'],'General AC, generic primitive recognition and generic solver advantage remain open.'),
 ('corpus','Read-only source challenge and guarded orthogonal receiver','theory279-corpus.md','theory279-corpus.json',
  ['literature','Hodge'],'Source theorem hypotheses do not supply the missing actual period.'),
 ('search','Frozen source reservations and main supplied-producer feedback','theory279-search.md','theory279-search-review.json',
  ['reflection','mechanism-search'],'No autonomous novelty, default ranking improvement or generic source binding.'),
 ('native','Supplied character-kernel exact constructor','theory279-native.md','theory279-native-review.json',
  ['spectral','search'],'Bounded literal inputs only; infinite limits not executed.'),
 ('formal','Finite kernel incidence and literal group substitution kernels','theory279-formal.md','theory279-formal.json',
  ['formalization','AC','fold'],'Deep geometric, analytic and native-category proofs not formalized.'),
 ('halo','Fresh blind and conditioned four-client halo','theory279-conditioned-halo.md','theory279-conditioned-halo.json',
  ['benchmarks'],'All inherited standing hard gates remain open.'),
 ('policy','Grouped canonical trajectories and readiness review','theory279-policy.md','theory279-policy.json',
  ['trajectory-policy'],'No independent holdout gain or trained policy deployment.')]
WORKS=[
 ('Pinned successor with AC reactivation','theory279-plan.md'),
 ('Fresh blind four-client sentinel','theory279-blind-halo.md'),
 ('Actual single-cycle stabilizer','theory279-hodge.md'),
 ('Hodge-type and signed response comparison','theory279-hodge.md'),
 ('Exceptional detector and period debt','theory279-hodge.md'),
 ('Repeated mixed coefficient lattice','theory279-solid.md'),
 ('Native coherent Jordan comparison','theory279-solid.md'),
 ('Positive-place completion and nonsplitting','theory279-solid.md'),
 ('Separable derived mapping complexes','theory279-solid.md'),
 ('Relative compositional dg model','theory279-solid.md'),
 ('Three character-kernel incidence formula','theory279-spectral.md'),
 ('Exact cyclotomic factor products','theory279-spectral.md'),
 ('Controlled logarithmic approximation','theory279-spectral.md'),
 ('Full Fourier escape and aliasing separator','theory279-spectral.md'),
 ('Paid cyclic relator normalization','theory279-ac-proof.md'),
 ('Streaming substitution and resource theorem','theory279-ac-proof.md'),
 ('Quadratic versus linear compiler family','theory279-ac-proof.md'),
 ('Frozen AC solver comparison','theory279-ac.md'),
 ('Independent mathematical reviews','theory279-main-integration.md'),
 ('Read-only corpus and orthogonal challenge','theory279-corpus.md'),
 ('Three general Lean kernels','theory279-formal.md'),
 ('Frozen atlas source search','theory279-search-design.md'),
 ('Main fixed-reservation adjudication','theory279-search-adjudication.md'),
 ('Supplied character-kernel probes','theory279-native.md'),
 ('Conditioned benchmark and trajectory receipts','theory279-conditioned-halo.md'),
 ('Validated synthesis and successor','theory279.md')]
SCHEMAS=[
 ('SingleCycleStabilizer',['ActualCycle','AddressedFiniteStabilizer','EquivariantHodgeReceiver'],'SingleCycleResponseNotValue','hodge'),
 ('RepeatedMixedPlace',['MixedQuadraticPower','CorrectedFiniteFreeLattice','CompatiblePrueferQuotient'],'NativeArithmeticJordanJet','solid'),
 ('RelativeJetComposition',['SpecifiedNativeFieldAction','NativeEndomorphismDGAlgebra','FiniteFreePolynomialResolutions'],'EnrichedJetMappingModel','solid'),
 ('CharacterKernelProduct',['FiniteTorusMatrix','ThreeAddressedCharacterKernels','PositiveWeights'],'FiniteRankAndPseudodeterminant','spectral'),
 ('ControlledLogCover',['CharacterKernelProducts','ThreeEscapingOrders','FixedPositiveWeights'],'NormalizedLogDeterminantLimit','spectral'),
 ('FullSpectralCover',['AllFixedFourierModesEscape','ContinuousBaseMultiplier'],'WeakSpectralLawLimit','spectral'),
 ('CyclicStreamingAC',['LiteralRankTwoRelators','CyclicCoreUniqueOccurrence','UnimodularExponentMatrix'],'PaidOrdinaryACCertificate','AC'),
 ('SourceMechanismFeedback',['FrozenQuestion','ReviewedSourcePayload','ExplicitProbeOrMissingProducer'],'AdjudicatedMechanismFeedback','search'),
 ('CharacterKernelExact',['CharacterKernelInput'],'CharacterKernelCertificate','native')]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    paths={p for _,p in WORKS}|{p for _,_,p,_,_,_ in COMP}|{r for _,_,_,r,_,_ in COMP}
    paths|={MAIN,'theory279-current-config.json','theory279-search-manual-snapshot.md','theory279-search-probes.json'}
    assert all((ROOT/p).is_file() for p in paths),sorted(p for p in paths if not(ROOT/p).is_file())
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar'])
    outputs={};works=[]
    for n,(title,p) in enumerate(WORKS,39095):
        ep=f'evidence/Theory279-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory279WorkEvidence-v1','work':n,'title':title,'source':pin(p),
          'main_adjudication':pin(MAIN),'authority':'fine-grained recovery address; not an additional theorem','automatic_promotions':0})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{p}]({p}). [Evidence]({ep}).\n\n'
          'Retain receiver guards, residuals and alternate derivations.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    new={c:[] for c in COLS}
    def node(slug,title,p,**kw):
        rid='t279-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory279',
          'carrier':p,'receiver':title,'evidence':pin(p),'status':'main-adjudicated scoped record',
          'fiber':{'carrier':p,'grading':'address rank, not chain degree or trace dimension'},
          'semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,p):
        new['edges'].append({'id':'t279-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(p),'guards':GUARDS,'automatic_promotions':0})
    center=node('theory','Effective native mechanisms and measured information',MAIN)
    for slug,title,p,r,lines,debt in COMP:
        rid=node(slug,title,p,scoped_receipt=pin(r),mathematical_lineages=lines);edge(slug,rid,center,p)
        new['proof_routes'].append({'id':'T279-ROUTE-'+slug,'role':'complete-argument-and-alternate-proof',
          'carrier':p,'receiver':title,'evidence':pin(p),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T279-RESIDUAL-'+slug,'carrier':rid,'observer':'named receiver-local residual',
          'kernel':debt,'zero_means':'named native obligation actually proved','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,p in [
      ('t278-hodge','t279-hodge','single-cycle-response','theory279-hodge.md'),
      ('t278-recurrence','t279-solid','repeated-mixed-place','theory279-solid.md'),
      ('t278-covers','t279-spectral','finite-kernel-and-log-limit','theory279-spectral.md'),
      ('t274-AC','t279-AC','new-native-compiler-not-restart','theory279-ac-proof.md'),
      ('t279-native','t279-spectral','finite-constructor-not-analytic-execution','theory279-native.md'),
      ('t279-formal','t279-AC','terminal-group-kernel-not-full-compiler','theory279-formal.md'),
      ('t279-formal','t279-spectral','finite-incidence-kernel','theory279-formal.md'),
      ('t278-search','t279-search','fixed-source-review-and-supplied-probes','theory279-search.md')]:edge(slug,a,b,p)
    for slug,inc,p in [('native-spectrum',['spectral','native','formal'],'theory279-spectral.md'),
      ('paid-macro',['AC','formal'],'theory279-ac-proof.md'),
      ('actual-cycle-source',['hodge','corpus','halo'],MAIN)]:
        new['higher_cells'].append({'id':'t279-cell-'+slug,'rank':2,'incidence':['t279-e-'+s for s in inc],
          'evidence':pin(p),'guards':GUARDS,'status':'guarded relation diagram, not cross-receiver equality'})
    comp={s:(p,r) for s,_,p,r,_,_ in COMP}
    grammar=[]
    for name,ins,out,target in SCHEMAS:
        p=comp[target][0];exe=name=='CharacterKernelExact'
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory279['+name+']','arity':len(ins),
          'input_sorts':ins,'output_sort':out,'guards':GUARDS,'status':'reviewed supplied instance' if exe else 'main-reviewed mathematical schema',
          'semantic_executable':exe,'executor':'character-kernel-exact' if exe else None,'evidence':p,'receipt':pin(p),
          'native_binding':'explicit literal bounded input only; no source casting','automatic_promotions':0})
    specs=[
      ('single-cycle',[512,1024,3,2],['diagonal stabilizer','monomial stabilizer','fixed H4 lines','weight4 Hodge lines'],'hodge','CycleStabilizerProfile',{'coefficient':'Q','cycle_values_evaluated':False}),
      ('mixed-jets',[1,2,3,4],['r1','r2','r3','r4'],'solid','CoherentJordanLength',{'coefficient':'Q','polynomial':'2z²-z+2','native_endomorphism_algebra_computed':False}),
      ('dynamic-moments',[16,18],['T2 Haar','circle v=u²'],'spectral','FirstTraceMoment',{'coefficient':'R','weights':[1,2,1],'both_normalized_log_limits':0}),
      ('addressed-kernels',[4,8,4,4,4,8],['diag k1','diag k2','diag k3','oblique k1','oblique k2','oblique k3'],'spectral','FiniteCharacterKernelCardinality',{'coefficient':'Z','N':4,'matrices':[[[1,0],[0,2]],[[1,1],[1,-1]]],'equal_smith_factors':[1,2]}),
      ('AC-cost-formula',['4m-1','8m^2-2m'],['cyclic-stream atoms','leftmost restored-factor atoms'],'AC','SymbolicNativeAtomCount',{'coefficient':'Z','m':'integer>=1','source':'(x,[x,y]^m y)','not_optimality':True}),
      ('native-dynamic',[42,'7^56'],['rank','pseudodeterminant'],'native','FiniteSpectralCertificate',{'coefficient':'Z','N':7,'weights':[1,2,1],'matrix':[[1,0],[2,7]]})]
    coords=[]
    for slug,values,labels,target,kind,scope in specs:
        p,r=comp[target];shape=[len(values)]
        typed={'carrier':'Theory279/'+slug,'coefficient':scope['coefficient'],'coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope}
        row={'schema':'Theory279Coordinate-v1','id':'coord-t279-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named guarded quantities, not value-only equivalence','exact':True,'guards':GUARDS,
          'authority':'main-adjudicated scoped quantity or symbolic formula','provenance':{**pin(r),'argument':pin(p),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        rid=node('coord-'+slug,kind,r,typed_coordinate=row['id']);edge('coord-'+slug,rid,'t279-'+target,r)
    pc=read(PARENT['coordinates']);cp='theory279-coordinate-delta.jsonl';raw=''.join(canonical(r)+'\n' for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory279CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory279/grammar.jsonl';raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id'] for r in old['nodes']+new['nodes']};assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for c in COLS:assert len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory279-effective-mechanisms/v1',parent=PARENT['atlas'],work=39094+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory279/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory279_live_search_current.py',
        'immutable_configuration':pin('theory279-current-config.json'),'manual_snapshot':pin('theory279-search-manual-snapshot.md'),
        'native_objects':pin('theory269-native-objects.json'),'reading_contracts':pin('theory273-reading-library-v1.json'),
        'default_review_registry':CURRENT['registry'],'supplied_native_rules':82,'supplied_native_interfaces':88,
        'literal_catalogue_objects':54,'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':39095,'last':39094+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
      new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
      final_validation={'path':'theory279-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory279-corpus.json'),'authority':'selected source scope, not whole-paper certification'})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory279/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),
      'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory279-publication.json']=json_data({'schema':'Theory279Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'new_counts':overlay['new_counts'],'work_count':len(WORKS),'coordinate_count':cm['target_count']},flush=True)

if __name__=='__main__':build()

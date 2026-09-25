"""Main-adjudicated append-only mathematical records and proposal declarations."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory270_live_search import CURRENT as PARENT
from theory271_live_search import CURRENT

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')
MAIN='theory271-main-integration.md'
GUARDS=['automatic_promotions=0; main receiver-local admission',
 'source contracts expose mathematics, not native object bindings',
 'preserve coefficients, carrier, degree, domain, branch, orientation, variance and realization',
 'retain alternate proofs and bounded negatives; no ontology frozen']
COMPONENTS=[
 ('deck','Deck-fixed intermediate weighted receiver','theory271-hodge.md','theory271-geometry-v2.json','No enumeration of exceptional surfaces.'),
 ('support','Nonzero boundary on the smaller endpoint/toric-repair support','theory271-hodge.md','theory271-geometry-independent-review.json','Construct actual coefficients and global compatible detector.'),
 ('quotient','Global residue detector and all-relations odd support quotient','theory271-corpus-review.md','theory271-corpus-review.json','Homological presentation is not a motivic total cocycle.'),
 ('solid','All-solid canonical product and countable outer exchange','theory271-solid-all-object.md','theory271-solid-independent-review.json','Fixed B/E theorem; completion and perfectoid realization remain.'),
 ('cells','Convergent cellular envelopes and projection-tower mechanism','theory271-solid.md','theory271-solid.json','Alternate general guarded route; does not construct nonzero fixed-receiver outer defect.'),
 ('AC','Maximal natural signed target stabilizer and paid repair obstruction','theory271-ac.md','theory271-ac-independent-review.json','Different costed macro calculus; no larger same-cap signed quotient.'),
 ('mellin','Branch-sector contour existence and boundary separation','theory271-mellin.md','theory271-geometry-independent-review.json','Regularized boundary values need a different receiver.'),
 ('formal','Exact support and detector Lean kernels','theory271-lean.md','theory271-lean.json','Geometric, categorical and analytic hypotheses not formalized.'),
 ('reading','Receiver/polarity/family-diverse reading portfolio','theory271-search.md','theory271-retrieval-independent-review.json','Curated63-card coverage, no global recall or executable binding.'),
 ('corpus','Pinned source reconstruction and 2026 receiver correction','theory271-corpus-2026.md','theory271-corpus.json','No automatic transport from combinatorial intersection complex to Chow.'),
 ('policy','Canonical trajectories and unchanged learning readiness','theory271-policy.md','theory271-policy.json','Independent temporal and whole-lineage holdouts missing.'),
 ('halo','Scoped exchange discharge with retained benchmark transport debt','theory271-conditioned-halo.md','theory271-conditioned-halo.json','Specified perfectoid site/descent and other benchmark inputs remain.')]
WORKS=[
 ('Baseline and exact receiver frontier','theory271-plan.md'),
 ('Fresh blind four-client halo','theory271-blind-halo.md'),
 ('Actual deck action on the reciprocal graph','theory271-hodge.md'),
 ('All-chart weighted support equation','theory271-geometry-v2.json'),
 ('Smaller endpoint and toric-repair support','theory271-hodge.md'),
 ('Global residue and inclusion quotient','theory271-corpus-review.md'),
 ('Independent geometry and analytic review','theory271-geometry-independent-review.md'),
 ('Pre-source convergent cellular envelope','theory271-solid.md'),
 ('Projection tower realizes a product defect','theory271-solid.md'),
 ('Uniform depth-two compact presentation','theory271-solid-all-object.md'),
 ('Independent-index derived AB6 exchange','theory271-solid-all-object.md'),
 ('Fixed-receiver all-solid outer closure','theory271-solid.json'),
 ('Skeptical all-object proof reconstruction','theory271-solid-independent-review.md'),
 ('Natural signed AC stabilizer classification','theory271-ac.md'),
 ('Minimal paid repair and cap separator','theory271-ac.md'),
 ('Fresh capped AC panel and all-in cost ledger','theory271-ac-accounting.json'),
 ('Independent literal AC certificate audit','theory271-ac-independent-review.md'),
 ('Complex Mellin sector and failed right boundary','theory271-mellin.md'),
 ('General exact-support Lean kernel','theory271-lean.md'),
 ('Independent receiver questions before ranker','theory271-independent-questions.json'),
 ('Pinned reading contracts and guarded surprises','theory271-search.md'),
 ('Prospective equal-budget source comparison','theory271-retrieval-run.json'),
 ('Receiver-local retrieval adjudication','theory271-retrieval-independent-review.md'),
 ('Maintained lazy operator and manual','theory271-search-manual-snapshot.md'),
 ('2026 combinatorial intersection-complex receiver correction','theory271-corpus-2026.md'),
 ('Canonical trajectories and readiness','theory271-policy.md'),
 ('Scoped benchmark exchange and remaining realization','theory271-conditioned-halo.md'),
 ('Global atlas integration and successor','theory271-main-integration.md')]
SCHEMAS=[
 ('DeckFixedSupportRefinement',['ActualGenericCycle','DeckEquivariantWeightedModel','FixedBoundarySupport'],'SmallerSupportImage','theory271-hodge.md'),
 ('UniformCompactDepthAB6Exchange',['FixedBESolidReceiver','CompactDualPresentation','IndependentDerivedAB6'],'TensorLimitExchange','theory271-solid-all-object.md'),
 ('SignedNativeTargetStabilizer',['OrderedRankTwoNativeMoveTable','SignedRowGeneratorClass'],'TargetStabilizerClassification','theory271-ac.md'),
 ('TripleGammaComplexBranchSector',['CommonTripleGammaFamily','LogSheet','OrientedVerticalContours'],'GuardedContourExistence','theory271-mellin.md'),
 ('ReviewedReceiverPortfolio',['PinnedReadingContracts','ExplicitReadingScope','BoundedReviewBudget'],'AdvisorySourcePortfolio','theory271-search.md')]

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    required={MAIN,'theory271-search-config.json','theory271-search-manual-snapshot.md','theory271-corpus.json'}
    required.update(p for _,p in WORKS)
    required.update(p for _,_,a,b,_ in COMPONENTS for p in(a,b))
    assert all((ROOT/p).is_file()for p in required),sorted(p for p in required if not(ROOT/p).is_file())
    works=[];outputs={}
    for n,(title,path)in enumerate(WORKS,38860):
        ep=f'evidence/Theory271-work-{n}-v1.json';wp=f'work-{n}.md'
        outputs[ep]=json_data({'schema':'Theory271WorkEvidence-v1','work':n,'title':title,'source':pin(path),
          'main_adjudication':pin(MAIN),'automatic_promotions':0,'authority':'recovery address, not an additional theorem'})
        outputs[wp]=(f'# Work {n} — {title}\n\nSource: [{path}]({path}). [Pinned evidence]({ep}).\n\n'
          'Retain hypotheses, mathematical authority boundaries and alternate paths.\n').encode()
        works.append({'work':n,'path':wp,'sha256':sha256(outputs[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(outputs[ep]).hexdigest()}})
    old=fast_materialize(PARENT['atlas']);og=reconstruct_grammar(PARENT['grammar']);new={c:[]for c in COLS}
    def node(slug,title,path,**kw):
        rid='t271-'+slug;new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory271',
          'carrier':path,'receiver':title,'evidence':pin(path),'fiber':{'carrier':path,'grading':'address rank, not cell degree or trace dimension'},
          'status':'main-adjudicated scoped record','semantic_executable':False,'automatic_promotions':0,**kw});return rid
    def edge(slug,a,b,path):
        new['edges'].append({'id':'t271-e-'+slug,'source':a,'target':b,'kind':slug,
          'evidence':pin(path),'guards':GUARDS,'automatic_promotions':0})
    center=node('theory','Support refinement, all-solid exchange and reviewed receiver discovery',MAIN)
    for slug,title,path,receipt,debt in COMPONENTS:
        rid=node(slug,title,path,scoped_receipt=pin(receipt));edge(slug,rid,center,path)
        new['proof_routes'].append({'id':'T271-ROUTE-'+slug,'role':'full-argument-and-retained-alternatives','carrier':path,
          'receiver':title,'evidence':pin(path),'main_adjudication':pin(MAIN),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T271-RESIDUAL-'+slug,'carrier':rid,'observer':'remaining receiver-local debt',
          'kernel':debt,'zero_means':'named native hypothesis supplied and checked','status':'open','guards':GUARDS,'automatic_promotions':0})
    for a,b,slug,path in [
      ('t270-support','t271-support','smaller-same-cycle-support','theory271-hodge.md'),
      ('t271-support','t271-deck','lossy-weighted-contraction','theory271-hodge.md'),
      ('t271-quotient','t271-support','global-inclusion-relations','theory271-corpus-review.md'),
      ('t270-envelope','t271-solid','uniform-compact-depth-removes-stage-bound','theory271-solid-all-object.md'),
      ('t271-cells','t271-solid','retained-pre-source-route','theory271-solid.md'),
      ('t271-solid','t271-halo','fixed-receiver-exchange-instance','theory271-conditioned-halo.md'),
      ('t270-AC','t271-AC','maximality-within-natural-signed-class','theory271-ac.md'),
      ('t270-mellin','t271-mellin','actual-complex-sheet-sector','theory271-mellin.md'),
      ('t271-formal','t271-support','conditional-exact-support-kernel','theory271-lean.md'),
      ('t270-retrieval','t271-reading','reviewed-anchor-recovery','theory271-search.md')]:edge(slug,a,b,path)
    for slug,parts,path in [('lost-deck',['deck','support','quotient'],'theory271-hodge.md'),
                           ('AB6',['solid','cells','halo'],'theory271-solid-all-object.md')]:
        new['higher_cells'].append({'id':'t271-cell-'+slug,'rank':2,'incidence':['t271-e-'+p for p in parts],
          'evidence':pin(path),'guards':GUARDS,'status':'scoped mechanism diagram, not an unproved equality'})
    grammar=[]
    for name,ins,out,path in SCHEMAS:
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':'Theory271['+name+']','arity':len(ins),
          'input_sorts':ins,'output_sort':out,'guards':GUARDS,'status':'main-reviewed mathematical proposal schema',
          'semantic_executable':False,'executor':None,'evidence':path,'receipt':pin(path),
          'automatic_promotions':0,'native_binding':'not constructed by declaration matching'})
    specs=[
      ('support',[16,8,32],['original_lines','original_endpoints','quotient_sections'],'support','RepairSupportCenterCounts',
       {'carrier':'fixed signed octic smooth model near t=2','not_dimensions_or_independent_cycles':True}),
      ('solid',[2],['uniform_compact_envelope_depth_upper_bound'],'solid','CompactPresentationBound',
       {'ring':'Z[t,(1+t)^-1]','receiver':'fixed solid B modules','bound_not_minimality':True}),
      ('AC',[64,8,2,6],['natural_transformations','target_fixed','native_edge_preserving','excluded_signed'],'AC','NativeStabilizerClassification',
       {'receiver':'ordered rank-two fourteen native moves','target':'literal (x,y)','class':'signed row/generator permutations'}),
      ('AC-fresh',[24,4,138796,138782],['fresh_inputs','solutions_each_arm','literal_calls','folded_calls'],'AC','FrozenCappedComparison',
       {'atoms':5,'peak':10,'work':42,'online_quota':None,'panel':'frozen24 length8 cases','timing_not_encoded':True}),
      ('formal',[6],['general_variable_theorems'],'formal','FormalKernelCount',{'scope':'additive exact-support only'})]
    coords=[];comp={s:(p,r)for s,_,p,r,_ in COMPONENTS}
    for slug,values,labels,target,kind,scope in specs:
        path,receipt=comp[target];typed={'carrier':'Theory271/'+slug,'coefficient':'Z','coordinate_type':kind,
          'values':values,'axes':[{'name':'named quantity','labels':labels}],'receiver_scope':scope};shape=[len(values)]
        r={'schema':'Theory271Coordinate-v1','id':'coord-t271-'+slug,**typed,'shape':shape,'observer':kind,
          'normalization':'named receiver and ordered quantities, never value-only equivalence','exact':True,
          'guards':GUARDS,'authority':'main-adjudicated exact scoped quantity','provenance':{**pin(receipt),'argument':pin(path),'adjudication':pin(MAIN)},
          'automatic_promotions':0,'raw_value_hash':digest_value(values),'shape_hash':digest_value(shape),'typed_value_hash':digest_value(typed)}
        r['semantic_hash']=digest_value(r);coords.append(r)
        rid=node('coord-'+slug,kind,receipt,typed_coordinate=r['id']);edge('coord-'+slug,rid,'t271-'+target,receipt)
    pc=read(PARENT['coordinates']);cp='theory271-coordinate-delta.jsonl';raw=''.join(canonical(r)+'\n'for r in coords).encode();outputs[cp]=raw
    cm={'schema':'Theory271CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),'parent_delta':pc['jsonl'],
      'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),'parent_count':pc['target_count'],'new_count':len(coords),
      'target_count':pc['target_count']+len(coords),'jsonl':cp,'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,
      'automatic_promotions':0,'main_adjudicated':True};cm['digest']=digest_value(cm);outputs[CURRENT['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory271/grammar.jsonl';raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n'for i,r in enumerate(grammar)).encode();outputs[gp]=raw
    outputs[CURRENT['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':PARENT['grammar'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']),'parent_length':len(og),'parent_target_digest':digest_value(og),
      'delta_path':gp,'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    ids={r['id']for r in old['nodes']+new['nodes']};assert all(e['source']in ids and e['target']in ids for e in new['edges'])
    for c in COLS:assert len({r['id']for r in old[c]+new[c]})==len(old[c])+len(new[c])
    overlay=deepcopy(read(PARENT['atlas'])['top_level_overlay']);overlay.update(
      identifier='Coh_poly/Theory271-receiver-support-exchange/v1',parent=PARENT['atlas'],work=38859+len(WORKS),
      grammar=CURRENT['grammar'],halo='halo-deltas/theory271/manifest.json',main_mathematics=pin(MAIN),
      active_search={'entrypoint':'apoly/atlas_search.py','backend':'apoly/theory271_live_search_current.py',
        'immutable_configuration':pin('theory271-search-config.json'),'manual_snapshot':pin('theory271-search-manual-snapshot.md'),
        'implementation_freeze':pin('theory271-retrieval-freeze.json'),'native_objects':pin('theory269-native-objects.json'),
        'reading_contracts':pin('theory271-reading-contracts.json'),'default_review_registry':CURRENT['registry'],
        'all_atlas_records_are_composable':False,'automatic_promotions':0},
      coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cp,'count':cm['target_count']},
      phase_grouped_work_records={'first':38860,'last':38859+len(WORKS),'count':len(WORKS),'records':works,'not_additional_theorems':True},
      global_frontiers=list(old.get('global_frontiers',[]))+[r['id']for r in new['residual_signatures']],
      new_counts={c:len(new[c])for c in COLS},global_counts={c:len(old[c])+len(new[c])for c in COLS},
      final_validation={'path':'theory271-validation.json','pin_deferred_to_closure':True},
      literature_contacts={'review':pin('theory271-corpus.json'),'authority':'source foundations and receiver-specific adjudication'})
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
      {'id':'T270-RESIDUAL-support','scope':'Nonzero actual boundary concentrated on endpoint/toric-repair support',
       'remaining':'surface coefficients and global motivic realization','evidence':'theory271-hodge.md'},
      {'id':'T270-RESIDUAL-envelope','scope':'All-solid product and countable outer exchange proved in fixed B/E receiver',
       'remaining':'completion defect and transport to specified perfectoid receiver; no fixed-receiver outer counterexample under hypotheses',
       'evidence':'theory271-solid-all-object.md'},
      {'id':'T270-RESIDUAL-AC','scope':'Natural signed same-cap extension excluded by native counteredges',
       'remaining':'paid macro calculus or different proved stabilizer','evidence':'theory271-ac.md'}]
    target={**overlay,**{c:old[c]+new[c]for c in COLS}};deltas={};collections={}
    for c in COLS:
        raw=''.join(canonical({'collection':c,'ordinal':len(old[c])+i,'payload':r})+'\n'for i,r in enumerate(new[c])).encode()
        p=f'atlas-deltas/theory271/atlas/{c}.jsonl';outputs[p]=raw
        deltas[c]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':len(old[c]),'delta_length':len(new[c]),'target_length':len(target[c]),'target_collection_digest':digest_value(target[c])}
    outputs[CURRENT['atlas']]=json_data({'format_version':2,'parent_manifest':PARENT['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':deltas,'collections':collections,'target_semantic_digest':digest_value(target)})
    outputs['theory271-publication.json']=json_data({'schema':'Theory271Publication-v1','parent':{k:pin(v)for k,v in PARENT.items()},
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':len(grammar),
      'coordinates_added':len(coords),'work_addresses':len(WORKS),'historical_source_role_coverage':279845,
      'automatic_promotions':0,'current':CURRENT})
    for p,data in outputs.items():assert not(ROOT/p).exists()or(ROOT/p).read_bytes()==data,p
    for p,data in outputs.items():install(p,data)
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'works':len(WORKS),'grammar':len(grammar),'coordinates':len(coords),'new':overlay['new_counts']})

if __name__=='__main__':build()

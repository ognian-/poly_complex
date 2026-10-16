from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,datetime
D=Path('campaign-code/theory424/geometry')
@lru_cache(None)
def read(p):
 p=Path(p); return json.load(gzip.open(p,'rt') if p.suffix=='.gz' else open(p))
@lru_cache(None)
def pin(p):
 p=Path(p); b=p.read_bytes(); return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,ptr):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def resolve(r):
 o=read(r['manifest']['path'])
 for a in r['json_pointer'].split('/')[1:]:o=o[int(a)] if isinstance(o,list) else o[a.replace('~1','/').replace('~0','~')]
 return o
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
TP='campaign-code/theory423/root/successor-test-portfolio-v1.json';OP='campaign-code/theory424/root/opening/geometry-portfolio-v1.json';P=read(OP);ords=P['ordinal_list'];tests={t['ordinal']:t for t in read(TP)['tests']};X=read(str(D/'family-results-v1.json'));M=X['test_families'];F=X['families']
discussion_path=P['complete_inputs']['mandatory_discussion_consumer_results']['path']
P['mandatory_discussion_consumers']=[dict(persistent_question_id=x['persistent_question_id'],consumer_test_ordinal=x['consumer_test_ordinal'],question=x['full_original_question'])for x in read(discussion_path)['rows']if x['consumer_test_ordinal']in ords]
def fr(k):return ref(D/'family-results-v1.json','/families/'+k)
records=[]
for o in ords:
 t=tests[o];fs=M[str(o)];records.append(dict(id=f't424-geometry-{o:02d}',ordinal=o,lane='geometry',record_kind='scoped-result',actual_receiver=t['actual_receiver'],statement=' '.join(F[k]['result'] for k in fs),construction=' '.join(F[k]['result'] for k in fs),family_ids=fs,evidence=list({p['path']:p for k in fs for p in F[k]['evidence']}.values()),proof=pin(D/'geometry-derivations-v1.md'),authority_class='written-proof-and-exact-computation-advisory',authority='written-proof-and-exact-computation-advisory',guards=t['current_qualified_guards']+[F[k]['falsifier'] for k in fs],remaining_operand=' '.join(F[k]['remaining'] for k in fs),next_exact_test=' '.join(F[k]['remaining'] for k in fs),source_ids=t['source_action_ordinals'],parent_commitment_ids=t['missing_registered_producer']['registered_commitment_ids'],full_current_test=ref(TP,f'/tests/{o-1}'),full_inherited_test=t.get('full_inherited_question_and_guards_ref'),completed_results_are_inputs=True,full_parent_closed=False,broader_parent_closed=False,full_original_predicate_closed=False,native_ports=0,native_composable=False,semantic_executable=False,root_adjudicated=False,automatic_promotions=0,root_adoption_required=True))
save('proposed-records-v1.json',dict(schema='Theory424GeometryProposedRecords-v1',records=records,automatic_promotions=0));rindex={r['ordinal']:i for i,r in enumerate(records)}
def rr(o):return ref(D/'proposed-records-v1.json',f'/records/{rindex[o]}')
def comp(o,qref):return dict(literal_receiver=tests[o]['actual_receiver'],exact_inherited_question_or_argument_ref=qref,current_family_probes=[fr(k) for k in M[str(o)]],historical_same_W_correction='Theory409 already constructed all six actual A2/A3 completed coordinates; current424 constructs actual double-overlap chain maps, not another identification of those stalks.',comparison_rule='Apply only the explicitly constructed subclauses in each referenced family to this unchanged literal receiver. The family residual and falsifier retain the exact missing producer; no broad predicate closes. Completed423 operands are inputs and current424 proposed subclauses supersede stale missing-input prose only after root review.',parent_commitment_ids=tests[o]['missing_registered_producer']['registered_commitment_ids'],exact_missing_registered_producer=dict(commitment_ids=tests[o]['missing_registered_producer']['registered_commitment_ids'],inputs=[F[k]['remaining']for k in M[str(o)]]),receiver_local_attempt=[dict(family=k,construction_or_rejection=F[k]['result'],exact_guard=F[k]['falsifier'])for k in M[str(o)]],original_parent_closed=False,independent_execution_credit=0)
save('per-test-passes-v1.json',dict(schema='Theory424GeometryPerTestPasses-v1',rows=[dict(ordinal=o,opening_test=ref(TP,f'/tests/{o-1}'),record=rr(o),receiver_comparison=comp(o,ref(TP,f'/tests/{o-1}/next_exact_test')),all_original_completion_predicates_preserved=True) for o in ords],automatic_promotions=0))
# Pin the exact literal source/discovery arguments and a current receiver-local comparison;
# never copy their 18MB parent ontology or count propagation as research.
sp=P['complete_inputs']['source_consumer_probes']['path'];sr=[]
for i,x in enumerate(read(sp)['rows']):
 o=x['consumer_test_ordinal']
 if o not in ords:continue
 qr=ref(sp,f'/rows/{i}');sr.append(dict(source_id=x['source_id'],consumer_test_ordinal=o,full_source_consumer_record=qr,all_primary_source_consumer_views=x.get('all_primary_source_consumer_views',[qr]),receiver_comparison=comp(o,qr),current_actual_receiver_pass=rr(o),full_original_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('source-consumer-passes-v1.json',dict(schema='Theory424GeometrySourceConsumers-v1',rows=sr,automatic_promotions=0))
dr=[]
for x in P['complete_current_discovery_consumers']:
 o=x['consumer_test_ordinal'];arg=resolve(x['complete_current_question']);dr.append(dict(discovery_id=x['discovery_id'],consumer_test_ordinal=o,complete_current_question=x['complete_current_question'],inherited_argument_sha256=hashlib.sha256(json.dumps(arg,sort_keys=True).encode()).hexdigest(),receiver_comparison=comp(o,x['complete_current_question']),current_actual_receiver_pass=rr(o),full_original_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('discovery-consumer-passes-v1.json',dict(schema='Theory424GeometryDiscoveryConsumers-v1',rows=dr,automatic_promotions=0))

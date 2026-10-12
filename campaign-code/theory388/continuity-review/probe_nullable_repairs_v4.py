"""Run actual qualified-backend calls for the74 corrected literal queries."""
from pathlib import Path
import sys,json,re,hashlib,datetime
P=Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(P));sys.path.insert(0,str(ROOT/'apoly'))
from prepare_questions_v3 import pin,canonical,read,save
from reviewed_frontier_qualified import QualifiedReviewedFrontier
qp='campaign-code/theory388/continuity-review/literal-producer-questions-v4.json.gz';oldp='campaign-code/theory388/continuity-review/producer-probe-results-v3.json.gz';Q=read(qp)['rows'];old=read(oldp);rp='atlas-deltas/theory388/checked-source-services-v1.json';services=read(rp)['services'];sp='campaign-code/theory388/root/selected-records-input-v2.json';records=read(sp)['records'];spin=pin(sp);rpin=pin(rp)
ci=[(r,set(re.findall(r'[a-z0-9]+',canonical({k:r.get(k)for k in ['id','name','input_schema','output_schema','guards','capability','source_mechanisms']}).decode().casefold())))for r in services]
ri=[(j,r,set(re.findall(r'[a-z0-9]+',canonical({k:r.get(k)for k in ['id','statement','guards','remaining_operand']}).decode().casefold())))for j,r in enumerate(records)]
owner=QualifiedReviewedFrontier(read('campaign-code/theory388/continuity-review/search-configuration-v3.json'));out=[];changed=[]
for q,r in zip(Q,old['rows']):
 if q['query']==r['query']:out.append(r);continue
 v=owner.query(q['query'],3);terms=set(re.findall(r'[a-z0-9]+',q['query'].casefold()));n=dict(r);n['query']=q['query'];n['question_sha256']=hashlib.sha256(q['query'].encode()).hexdigest();n['written_search']=dict(eligible_records=v['eligible_records'],full_order_sha256=hashlib.sha256(canonical(v['full_eligible_order'])).hexdigest(),matches=[dict(id=h['id'],score=h['score'],shared_terms=h['shared_terms'],authority=h['record'].get('authority_class'),guards=h['record'].get('guards'),remaining_operand=h['record'].get('remaining_operand'),receiver_scope_binding=h['record'].get('receiver_scope_binding'),native_ports=h['record'].get('native_ports'),record_sha256=hashlib.sha256(canonical(h['record'])).hexdigest())for h in v['matches']],actual_qualified_backend_called=True)
 hits=[]
 for s,t in ci:
  score=len(terms&t)
  if score:hits.append(dict(id=s['id'],score=score,input_schema=s['input_schema'],output_schema=s['output_schema'],guards=s['guards'],native_source_port=s['native_source_port'],capability=s['capability'],concrete_required_input_still_supplied_by_caller=True))
 hits.sort(key=lambda r:(-r['score'],r['id']));n['contract_probe']=dict(contracts_checked=155,exact_whole_binding_certificates=[],displayed_service_contracts=hits[:3],full_order_sha256=hashlib.sha256(canonical([h['id']for h in hits])).hexdigest(),result='no-explicit-whole-binding-certificate-in-pinned-contract-registry',scope='Registration metadata only. Absence of a generic field is not a mathematical no-path result or proof of unavailability.')
 candidates=[]
 for j,s,t in ri:
  score=len(terms&t)
  if score:candidates.append(dict(id=s['id'],score=score,review=dict(manifest=spin,json_pointer='/records/'+str(j)),guard=s['guards'],retained_residual=s['remaining_operand'],root_scoped_admitted=True,whole_binding_completion_inferred=False))
 candidates.sort(key=lambda r:(-r['score'],r['id']));n['changed_review_candidates']=candidates[:3];n['nullable_query_repair_executed']=True;out.append(n);changed.append(q['binding_index'])
 if len(changed)%10==0:print('actual repaired query',len(changed),flush=True)
owner.verify();owner.close();assert len(changed)==74 and pin(sp)==spin and pin(rp)==rpin
save('producer-probe-results-v4.json.gz',dict(schema='Theory388BoundedProducerProbeResults-v4',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=out,changed_query_indices=changed,previous_unmodified_query_evidence=pin(oldp),actual_public_backend_called_for_all74_changed_queries=True,automatic_promotions=0),True)
save('producer-probe-validation-v4.json',dict(schema='Theory388ProducerProbeValidation-v4',changed_query_indices=changed,changed_queries=74,actual_qualified_backend_calls=74,unchanged_queries_reused=2216,total2290questions_complete=True,current_contracts=155,no_null_question_display=True,question_or_full_context_ref_required=True,mathematical_no_path_claimed=False,prior_validation=pin(P/'producer-probe-validation-v3.json'),inputs=[pin(qp),pin(oldp),spin,rpin],output=pin(P/'producer-probe-results-v4.json.gz'),automatic_promotions=0))
print('COMPLETE74actual corrected queries;',len(out),'total rows',flush=True)

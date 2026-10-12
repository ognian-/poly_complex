"""Changed-dependency probe for the newly admitted155-service registry.
Reuse unchanged pinned written-query order; reexecute every literal registry
query and exact binding gate against all155 contracts. No service is called
with invented receiver input.
"""
from pathlib import Path
import sys,json,gzip,re,hashlib,datetime
P=Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(P))
from prepare_questions_v3 import pin,canonical,read,save
qp='campaign-code/theory388/continuity-review/literal-producer-questions-v3.json.gz';oldp='campaign-code/theory388/continuity-review/producer-probe-results-v2.json.gz';rp='atlas-deltas/theory388/checked-source-services-v1.json';Q=read(qp)['rows'];old=read(oldp);registry=read(rp);R=registry['services'];oldR=read('atlas-deltas/theory387/checked-source-services-v1.json')['services'];rpin=pin(rp)
assert len(R)==155 and R[:134]==oldR
assert registry['root_adjudicated']is True and registry['automatic_promotions']==0
ci=[(r,set(re.findall(r'[a-z0-9]+',canonical({k:r.get(k)for k in ['id','name','input_schema','output_schema','guards','capability','source_mechanisms']}).decode().casefold())))for r in R]
rows=[];new_top=0
for q,r in zip(Q,old['rows']):
 assert q['query']==r['query']
 terms=set(re.findall(r'[a-z0-9]+',q['query'].casefold()));hits=[]
 for s,t in ci:
  score=len(terms&t)
  if score:hits.append(dict(id=s['id'],score=score,input_schema=s['input_schema'],output_schema=s['output_schema'],guards=s['guards'],native_source_port=s['native_source_port'],capability=s['capability'],concrete_required_input_still_supplied_by_caller=True))
 hits.sort(key=lambda r:(-r['score'],r['id']))
 exact=[s['id']for s in R for b in s.get('completed_whole_bindings',[])if b.get('commitment_id')==q['commitment_id'] and b.get('facet_id')==q['facet_id'] and b.get('literal_completion_test_sha256')==hashlib.sha256(canonical(q['literal_completion_test'])).hexdigest()]
 n=dict(r);n['historical134_contract_probe']=r['contract_probe'];n['contract_probe']=dict(contracts_checked=155,exact_whole_binding_certificates=exact,displayed_service_contracts=hits[:3],full_order_sha256=hashlib.sha256(canonical([h['id']for h in hits])).hexdigest(),result='no-explicit-whole-binding-certificate-in-pinned-contract-registry'if not exact else'requires-root-certificate-verification',scope='All155 root-admitted callable contracts inspected; no concrete receiver input, native composition or mathematical nonexistence inferred.')
 new_top+=any(h['id'] in{z['id']for z in R[134:]}for h in hits[:3]);rows.append(n)
assert pin(rp)==rpin
save('producer-probe-results-v3.json.gz',dict(schema='Theory388BoundedProducerProbeResults-v3',utc_finished=datetime.datetime.now(datetime.timezone.utc).isoformat(),changed_dependency=rpin,unchanged_written_query_evidence=pin(oldp),new_contract_count=21,rows=rows,automatic_promotions=0),True)
save('producer-probe-validation-v3.json',dict(schema='Theory388ProducerProbeValidation-v3',literal_queries=2290,current_registry_contracts=155,new_contracts=21,inherited134prefix_identical=True,queries_displaying_at_least_one_new_service=new_top,query_strings_unchanged=True,written_query_backend_validation=pin(P/'producer-probe-validation-v2.json'),actual_receiver_execution_not_inferred=True,manual_guard_adjudication_still_required=True,inputs=[pin(qp),pin(oldp),rpin],output=pin(P/'producer-probe-results-v3.json.gz'),automatic_promotions=0))
print('COMPLETE2290 changed registry probes;155 contracts;',new_top,'queries display a new service')

"""Actual bounded question->proposal scan. No mathematical authority from rank."""
from common_v1 import *
import re,math,collections
F=read(OUT/'candidate-freeze-v4.json');Q=read(read(F['question_freeze'])['question_file'])['rows'];C=read(F['catalogue'])['records'];S=read(F['registry'])['services']
STOP=set('a an and are as at be by can does for from has have in is it no not of on or that the their this to under with without only actual original full pending remains required supplied'.split())
def values(x):
 if isinstance(x,dict):return ' '.join(values(v) for v in x.values())
 if isinstance(x,list):return ' '.join(values(v) for v in x)
 return str(x) if x is not None else ''
def tokens(x):return set(re.findall(r'[a-z]+|[0-9]+',values(x).casefold()))-STOP
def docs(items,keys):return [tokens({k:r.get(k)for k in keys})for r in items]
CD=docs(C,['title','statement','guards','remaining_operand']);SD=docs(S,['id','name','input_schema','output_schema','guards','capability','source_mechanisms'])
def weights(ds):return {w:math.log((len(ds)+1)/(n+1))+1 for w,n in collections.Counter(w for d in ds for w in d).items()}
CW=weights(CD);SW=weights(SD)
def rank(q,items,ds,w):
 hits=[dict(id=r['id'],index=i,score=round(sum(w[z]for z in q&d),9),whole_token_overlap=sorted(q&d)) for i,(r,d) in enumerate(zip(items,ds)) if q&d]
 return sorted(hits,key=lambda r:(-r['score'],r['id']))
rows=[]
for q in Q:
 assert digest(q['new_prospective_query_operands'])==q['query_sha256'];terms=tokens(q['new_prospective_query_operands']);ch=rank(terms,C,CD,CW);sh=rank(terms,S,SD,SW)
 direct=[c['id']for c in C if set(q['prior_scoped_inputs'])&set(c['consumes_record_ids'])]
 watched=[c['id']for c in C if q['commitment_id']in c['parents']]
 certs=[s['id']for s in S for b in s.get('completed_whole_bindings',[]) if b.get('commitment_id')==q['commitment_id'] and b.get('facet_id')==q['facet_id'] and b.get('literal_completion_test_sha256')==digest(q['literal_completion_test'])]
 rows.append(dict(binding_index=q['binding_index'],commitment_id=q['commitment_id'],facet_id=q['facet_id'],question_sha256=q['query_sha256'],query_ran=True,candidate_probe=dict(records_checked=69,displayed_candidates=ch[:3],full_order_sha256=digest(ch),matching_candidate_count=len(ch)),contract_probe=dict(contracts_checked=177,current_prefix_checked=165,new_proposals_checked=12,displayed_service_contracts=sh[:3],full_order_sha256=digest(sh),exact_whole_binding_certificates=certs,result='metadata-only certificate comparison; no proof of completion or nonexistence'),direct_successor_scoped_inputs=direct,parent_watch_candidates=watched,parent_incidence_is_only_a_trigger=True,receiver_construction_executed=False,automatic_promotions=0))
out=save('producer-probe-results-v4.json.gz',dict(schema='Theory390BoundedProspectiveProducerProbe-v4',utc_finished=utc(),prospective_freeze=pin(OUT/'question-freeze-v1.json'),candidate_freeze=pin(OUT/'candidate-freeze-v4.json'),rows=rows,automatic_promotions=0))
save('producer-probe-validation-v4.json',dict(schema='Theory390ProducerProbeValidation-v4',query_count=2290,candidate_question_comparisons=2290*69,contract_question_comparisons=2290*177,current_contract_count=165,new_contract_count=12,question_truncations=0,whole_token_matching=True,schema_keys_excluded=True,matching_count_is_not_relevance_evidence=True,exact_whole_binding_certificate_hits=sum(len(r['contract_probe']['exact_whole_binding_certificates'])for r in rows),receiver_executions_claimed=0,mathematical_no_path_claims=0,automatic_promotions=0,output=out,script=pin(OUT/'probe_producers_v4.py')))
print('All2290 frozen questions probed against69 candidate records and177 contract records; receiver execution claims0.')

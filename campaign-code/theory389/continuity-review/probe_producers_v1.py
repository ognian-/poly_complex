"""Actual bounded prospective queries over reviewed candidates and contracts."""
from common_v1 import *
import re,math,collections
freeze=read(P/'question-freeze-v1.json')
for p in freeze['input_pins']:
    assert pin(p['path'])==p,('changed frozen input',p['path'])
qp='campaign-code/theory389/continuity-review/literal-producer-questions-v1.json.gz'
cp='campaign-code/theory389/root/candidate-catalogue-v2.json'
rp='campaign-code/theory389/review-runtime/proposed-registry-v1.json'
Q=read(qp)['rows'];C=read(cp)['records'];S=read(rp)['services']
assert len(Q)==2290 and len(C)==74 and len(S)==165
STOP=set('a an and are as at be by can does for from has have in is it no not of on or that the their this to under with without only actual original full pending remains required supplied'.split())
def tokens(x):
    # Punctuation separates words, and numeric/letter boundaries separate CM11.
    # Tor is a complete token, never a substring of operator or factor.
    return set(re.findall(r'[a-z]+|[0-9]+',canonical(x).decode().casefold()))-STOP
candidate_docs=[tokens({k:r.get(k)for k in ['title','statement','guards','remaining_operand']}) for r in C]
service_docs=[tokens({k:r.get(k)for k in ['id','name','input_schema','output_schema','guards','capability','source_mechanisms']}) for r in S]
def idf(docs):
    counts=collections.Counter(w for d in docs for w in d)
    return {w:math.log((len(docs)+1)/(n+1))+1 for w,n in counts.items()}
cw=idf(candidate_docs);sw=idf(service_docs)
def rank(terms,items,docs,weights):
    hits=[]
    for j,(r,t) in enumerate(zip(items,docs)):
        overlap=terms&t
        if overlap:hits.append(dict(id=r['id'],index=j,score=round(sum(weights[z]for z in overlap),9),whole_token_overlap=sorted(overlap)))
    return sorted(hits,key=lambda r:(-r['score'],r['id']))
rows=[]
for q in Q:
    assert hashlib.sha256(q['query'].encode()).hexdigest()==q['full_query_sha256']
    terms=tokens(q['new_prospective_query_operands'])
    ch=rank(terms,C,candidate_docs,cw);sh=rank(terms,S,service_docs,sw)
    watched=[r['id']for r in C if q['commitment_id'] in r['parents']]
    certificates=[s['id']for s in S for b in s.get('completed_whole_bindings',[]) if b.get('commitment_id')==q['commitment_id'] and b.get('facet_id')==q['facet_id'] and b.get('literal_completion_test_sha256')==digest(q['literal_completion_test'])]
    rows.append(dict(binding_index=q['binding_index'],commitment_id=q['commitment_id'],facet_id=q['facet_id'],question_sha256=q['full_query_sha256'],query=q['query'],query_ran=True,candidate_probe=dict(records_checked=len(C),displayed_candidates=ch[:3],matching_candidate_count=len(ch),full_order_sha256=digest(ch)),contract_probe=dict(contracts_checked=len(S),displayed_service_contracts=[dict(**h,input_schema=S[h['index']]['input_schema'],output_schema=S[h['index']]['output_schema'],guards=S[h['index']]['guards'],native_source_port=S[h['index']]['native_source_port'],capability=S[h['index']]['capability'])for h in sh[:3]],full_order_sha256=digest(sh),exact_whole_binding_certificates=certificates,result='metadata-only-whole-binding-certificate-scan; mathematical completion requires literal proof'),parent_watch_candidates=watched,parent_incidence_is_only_a_trigger=True,receiver_construction_executed=False,automatic_promotions=0))
out=save('producer-probe-results-v1.json.gz',dict(schema='Theory389BoundedProducerProbeResults-v1',utc_finished=utc(),prospective_freeze=pin(P/'question-freeze-v1.json'),candidate_pool=pin(cp),proposed_registry=pin(rp),candidate_pool_authority='independently reviewed advisory candidates; no public-atlas admission inferred',service_registry_authority='proposed165-service registry; no public admission inferred by this packet',rows=rows,automatic_promotions=0))
save('producer-probe-validation-v1.json',dict(schema='Theory389ProducerProbeValidation-v1',query_count=2290,all_queries_after_question_freeze=True,full_query_truncations=0,candidate_records=74,proposed_contracts=165,candidate_question_comparisons=2290*74,service_question_comparisons=2290*165,explicit_whole_completion_metadata_hits=sum(len(r['contract_probe']['exact_whole_binding_certificates'])for r in rows),bindings_with_changed_parent_watch=sum(bool(r['parent_watch_candidates'])for r in rows),parent_incidence_is_not_receiver_transport=True,substring_Tor_matching=False,mathematical_no_path_claims=0,receiver_executions_claimed=0,output=out,script=pin(P/'probe_producers_v1.py'),automatic_promotions=0))
print('COMPLETE:2290 questions queried against74 candidates and165 proposed contracts; mathematical no-path and execution claims=0')

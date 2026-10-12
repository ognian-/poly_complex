"""Bounded prospective producer retrieval, with explicit nonpromotion boundary.

The frozen index independently reconstructs the public literal-token ordering.
Its complete ranked order is compared with the qualified backend on changed and
hostile queries; original owner verifies all file/code pins before and after.
The contract probe asks only whether an explicit whole-binding certificate is
registered, never whether mathematics exists outside the inspected registry.
"""
from pathlib import Path
import sys,time,re,hashlib,json,gzip,datetime,collections
P=Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(P))
from prepare_questions_v2 import pin,canonical,save,read
from reviewed_frontier_qualified import QualifiedReviewedFrontier
Q=read('campaign-code/theory388/continuity-review/literal-producer-questions-v2.json.gz')['rows'];cfg=read('campaign-code/theory388/continuity-review/search-configuration-v2.json');contracts=read('atlas-deltas/theory387/checked-source-services-v1.json')['services']
started=datetime.datetime.now(datetime.timezone.utc).isoformat();owner=QualifiedReviewedFrontier(cfg);library=[owner.current_view(r)for r in owner._records]
index=[(r,set(re.findall(r'[a-z0-9]+',canonical(r).decode().casefold())))for r in library]
ci=[(r,set(re.findall(r'[a-z0-9]+',canonical({k:r.get(k) for k in ['id','name','input_schema','output_schema','guards','capability','source_mechanisms']}).decode().casefold())))for r in contracts]
def query(q,limit=3):
 terms=set(re.findall(r'[a-z0-9]+',q.casefold()));out=[]
 for r,words in index:
  exact=q in[r['id'],*r['parents']];overlap=sorted(terms&words)
  if exact or overlap:out.append(dict(id=r['id'],exact_address=exact,score=1000*exact+len(overlap),shared_terms=overlap,record=r))
 out.sort(key=lambda x:(-x['score'],x['id']));return out[:limit],[r['id']for r in out]
validation=[]
# Actual public-backend calls validate changed questions and exclusion guards.
samples=[Q[i]['query'] for i in [0,29,143,389,775,1000,1500,2000,2289]]+['t388-heisenberg-varying-metric-ricci-flow','Tor generator recorder','exact-missing-producer-unmatched-388']
for n,q in enumerate(samples):
 s,order=query(q);actual=owner.query(q,3)
 assert order==actual['full_eligible_order']
 assert [{k:v for k,v in z.items()if k!='record'}for z in s]==[{k:v for k,v in z.items()if k!='record'}for z in actual['matches']]
 validation.append(dict(query=q,full_order_sha256=hashlib.sha256(canonical(order)).hexdigest(),eligible_records=len(order),displayed_ids=[x['id']for x in s],matches_public_qualified_backend=True));print('backend crosscheck',n,flush=True)
selected_path='campaign-code/theory388/root/selected-records-input-v1.json'
selected_pin=pin(selected_path); selected=read(selected_path)['records']; reviews=[]
for j,r in enumerate(selected):reviews.append(dict(record=r,ref=dict(manifest=selected_pin,json_pointer='/records/'+str(j))))
ri=[(r,set(re.findall(r'[a-z0-9]+',canonical({k:r['record'].get(k)for k in ['id','statement','guards','remaining_operand']}).decode().casefold())))for r in reviews]
out=[]
for q in Q:
 hits,order=query(q['query']);terms=set(re.findall(r'[a-z0-9]+',q['query'].casefold()))
 service_hits=[]
 for r,t in ci:
  score=len(terms&t)
  if score:service_hits.append(dict(id=r['id'],score=score,input_schema=r['input_schema'],output_schema=r['output_schema'],guards=r['guards'],native_source_port=r['native_source_port'],capability=r['capability'],concrete_required_input_still_supplied_by_caller=True))
 service_hits.sort(key=lambda r:(-r['score'],r['id']))
 changed=[]
 for r,t in ri:
  score=len(terms&t)
  if score:changed.append(dict(id=r['record']['id'],score=score,review=r['ref'],guard=r['record'].get('guards'),retained_residual=r['record'].get('remaining_operand'),root_scoped_admitted=True,whole_binding_completion_inferred=False))
 changed.sort(key=lambda r:(-r['score'],r['id']))
 # Only an explicitly certified exact pair could pass this gate. Lexical or
 # parent associations are deliberately incapable of changing the result.
 exact=[]
 for r in contracts:
  for b in r.get('completed_whole_bindings',[]):
   if b.get('commitment_id')==q['commitment_id'] and b.get('facet_id')==q['facet_id'] and b.get('literal_completion_test_sha256')==hashlib.sha256(canonical(q['literal_completion_test'])).hexdigest():exact.append(r['id'])
 bound=[dict(id=r['record']['id'],record=r['ref'],statement=r['record']['statement'],guards=r['record']['guards'],remaining_operand=r['record']['remaining_operand'],exact_whole_binding_completion=False)for r in reviews if any(b.get('commitment_id')==q['commitment_id'] and b.get('facet_id')==q['facet_id']for b in r['record']['existing_bindings'])]
 out.append(dict(root_declared_changed_binding_context=bound,binding_index=q['binding_index'],operative_incidence_index=q['operative_incidence_index'],commitment_id=q['commitment_id'],facet_id=q['facet_id'],question_sha256=hashlib.sha256(q['query'].encode()).hexdigest(),query=q['query'],written_search=dict(eligible_records=len(order),full_order_sha256=hashlib.sha256(canonical(order)).hexdigest(),matches=[dict(id=h['id'],score=h['score'],shared_terms=h['shared_terms'],authority=h['record'].get('authority_class'),guards=h['record'].get('guards'),remaining_operand=h['record'].get('remaining_operand'),receiver_scope_binding=h['record'].get('receiver_scope_binding'),native_ports=h['record'].get('native_ports'),record_sha256=hashlib.sha256(canonical(h['record'])).hexdigest())for h in hits]),contract_probe=dict(contracts_checked=len(contracts),exact_whole_binding_certificates=exact,displayed_service_contracts=service_hits[:3],result='no-explicit-whole-binding-certificate-in-pinned-contract-registry' if not exact else'requires-root-certificate-verification',scope='Contract registration only; no mathematical nonexistence and no executable input inferred from a query.'),changed_review_candidates=changed[:3],outcome='bounded-prospective-producer-search; exact missing receiver input remains pending',mathematical_input_constructed=False,source_transport_inferred=False,whole_binding_closed=False,independent_mathematical_experiment=False,automatic_promotions=0))
assert pin(selected_path)==selected_pin
owner.verify();owner.close()
save('producer-probe-results-v2.json.gz',dict(schema='Theory388BoundedProducerProbeResults-v1',utc_started=started,utc_finished=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=out,automatic_promotions=0),True)
save('producer-probe-validation-v2.json',dict(schema='Theory388ProducerProbeValidation-v1',library_records=len(library),contracts=len(contracts),candidate_review_records=len(reviews),literal_queries=len(out),backend_crosschecks=validation,index_algorithm='Exact qualified-backend ordering independently reconstructed on one fully pinned immutable snapshot; all full orders for12 actual backend calls agree.',checked_before_and_after=True,first_origin_claim=False,automatic_promotions=0,root_adjudicated=False,inputs=[pin('campaign-code/theory388/continuity-review/question-freeze-v2.json'),pin('campaign-code/theory388/continuity-review/search-configuration-v2.json'),pin('apoly/reviewed_frontier_qualified.py'),pin('atlas-deltas/theory387/checked-source-services-v1.json')]+[selected_pin],output=pin(P/'producer-probe-results-v2.json.gz')))
print('COMPLETE',len(out),'queries',len(library),'qualified written records',len(contracts),'service contracts',flush=True)

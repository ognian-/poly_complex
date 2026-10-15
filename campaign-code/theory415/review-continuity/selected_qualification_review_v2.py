"""Independent exact record/qualification application review; no producer reproving."""
from pathlib import Path
from hashlib import sha256
import json,gzip
R=Path(__file__).resolve().parents[3]; O=Path(__file__).parent; D='campaign-code/theory415/';P=str(O.relative_to(R))+'/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def rd(p):
 if isinstance(p,dict):assert pin(p['path'])=={k:p[k]for k in ('path','bytes','sha256')};p=p['path']
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def ref(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def resolve(r):
 j=rd(r['manifest'])
 for k in r['json_pointer'].split('/')[1:]:j=j[int(k)]if isinstance(j,list)else j[k]
 return j
def save(n,j):
 p=O/n;b=(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(str(p.relative_to(R)))
s=D+'root/selected-records-input-v2.json';j=rd(s); assert pin(s)['sha256']=='5c69135d61e6379580af575f6d97c6e8c8e820b80426f1a9aa8bf324b7e62d4f'
qpath=D+'root/current-producer-precedence-v3.json';qs=rd(qpath)['qualifications'];assert len(qs)==27
rows=[]
for i,r in enumerate(j['records']):
 n=i+1;assert r['ordinal']==n and r['root_adjudicated']and not r['full_parent_closed']
 assert r['automatic_promotions']==0 and type(r['automatic_promotions'])is int
 assert r['native_ports']==0 and not r['native_composable']and not r['semantic_executable']and r['no_global_formal_proof_inferred']
 assert r['actual_receiver']and r['remaining_operand']and r['next_exact_test']and r['original_completion_tests_pending']
 for rr in r['full_original_record_refs']:resolve(rr)
 indices=[k for k,q in enumerate(qs)if n in q['consumer_test_ordinals']]
 for k in indices:
  q=qs[k];assert q['qualification']in r['guards'] and 'Completed current input: '+q['completed_input']in r['guards'],(n,q['id'])
 rows.append(dict(ordinal=n,record_id=r['id'],selected_record=ref(s,'/records/'+str(i)),actual_receiver=ref(s,'/records/'+str(i)+'/actual_receiver'),complete_primary_record_refs=r['full_original_record_refs'],operative_qualification_refs=[ref(qpath,'/qualifications/'+str(k))for k in indices],authority_class=r['authority_class'],native_ports_in_written_record=0,whole_original_parent_closed=False,exact_current_next_test_preserved=True,review_scope='Selected receiver/authority/current producer qualification checked against fresh primary reviews and root adjudication; not an independent replay of each producer.',automatic_promotions=0))
r=j['records'][86];prefix='Fresh independent runtime/router review, root admission and actual installed public CLI/policy-view validation remain publication gates. ';assert r['original_candidate_remaining_operand'].startswith(prefix) and r['remaining_operand'].startswith('Fresh independent runtime/router review and the separate root component/service/evidence admissions are supplied.')
runtime=save('runtime-current-admission-qualification-v2.json',dict(schema='Theory415CurrentRuntimeAdmissionQualification-v1',selected_record=ref(s,'/records/86'),raw_remaining_operand=r['original_candidate_remaining_operand'],operative_remaining_operand=r['remaining_operand'],completed_inputs=[pin(D+'review-runtime/advisory-review-v1.json'),pin(D+'root/native-composition-admission-v1.json'),pin(D+'root/native-policy-repair-admission-v1.json'),pin(D+'root/candidate-service-contracts-v1.json'),pin(D+'root/publication-evidence-adoption-v1.json')],operative_runtime_roles=pin(D+'runtime/publication-role-map-v1.json'),completed_exact_clause='Fresh independent review and the specified root native/contract/policy admissions are supplied; raw selected remaining prose predates those separately pinned actions.',pending_gate='Actual live current public validation/activation and final campaign publication remain separate obligations; no future PASS inferred.',original_compound_predicates_still_pending=True,root_continuity_adoption_required=True,new_whole_binding_closures=0,automatic_promotions=0))
packet=save('selected-record-qualification-review-v2.json',dict(schema='Theory415IndependentSelectedRecordQualificationReview-v1',status='PASS-ROOT-VERSIONED-RUNTIME-QUALIFICATION-VERIFIED',root_selected=pin(s),rows=rows,records=89,reviewed_current_producer_qualifications=27,mathematical_adjudication=pin(D+'root/mathematical-adjudication-v3.md'),historical_scope_admission=pin(D+'root/historical-qualification-admission-v1.json'),fresh_reviews=j['fresh_reviews'],runtime_current_admission_qualification=runtime,semantic_review=pin(P+'semantic-review-v1.md'),whole_original_binding_closures=0,broad_parent_closures=0,root_adoption_required=True,automatic_promotions=0))
print(json.dumps(packet,indent=2))

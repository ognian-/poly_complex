from pathlib import Path
import json,hashlib,gzip
O=Path(__file__).resolve().parent
D=lambda n:json.loads((O/n).read_text())
def sha(v):return hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def verifyref(r):
 p=Path(r['manifest']['path']);assert hashlib.sha256(p.read_bytes()).hexdigest()==r['manifest']['sha256'];j=json.loads(p.read_bytes())
 for k in r['json_pointer'].strip('/').split('/'):
  if k:j=j[int(k)]if isinstance(j,list)else j[k]
 assert sha(j)==r['canonical_sha256'];return j
I=D('assigned-operative-incidences-v1.json');pairs=D('pair-coverage-v1.json')['records'];facets=D('facet-investigations-v1.json')['records'];parents=D('parent-feedback-v1.json')['records'];source=D('source-action-feedback-v1.json')['records'];A=D('advisory-v1.json')
assert {(x['commitment_id'],x['facet_id'])for x in I}=={(x['commitment_id'],x['facet_id'])for x in pairs}
assert len(pairs)==len(I)==420
assert len({x['facet_id']for x in I})==len(facets)==137
assert len(parents)==30 and len(source)==22
for n,(inc,row)in enumerate(zip(I,pairs)):
 assert row['exact_operative_incidence_ref']['json_pointer']==f'/{n}'
 assert row['exact_operative_incidence_ref']['canonical_sha256']==sha(inc)
 assert row['full_receiver_guard_remaining_operand_unchanged'] is True
 assert row['broad_completion_passed'] is False and row['automatic_promotions']==0
 assert all(row[k]for k in ['new_supplied_input','selected_prospective_probe','specific_attached_facet_guard_test','receiver_local_feedback','facet_specific_remaining_operands','probe_receipts'])
for row in source:assert row['source_action_remains_pending'] and row['source_hypotheses_retained'] and row['automatic_promotions']==0
for row in parents:assert not row['broader_parent_closed'] and row['question']and row['original_completion_test']
for n in ['metadata-retrieval-receipt-v1.json','corpus-retrieval-receipt-v1.json','source-verification-v1.json','power-and-actual-jets-receipt-v1.json','bar-matching-history-receipt-v1.json','integral-source-controls-receipt-v1.json','twisted-building-coefficient-receipt-v1.json','generic-full-jet-kernel-receipt-v1.json','fibre-square-full-jet-receipt-v1.json','additional-source-native-receipt-v1.json','nonlinear-eml-parity-receipt-v1.json']:
 r=D(n);assert r['status']=='PASS',(n,r['status']);assert r['automatic_promotions']==0
for r in A['coverage']+[A['proof'],A['source_verification']]:
 p=Path(r['path']);assert p.stat().st_size==r['bytes'];assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
for r in D('source-verification-v1.json')['source_files']:
 p=Path(r['path']);assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
assert all(p.stat().st_size<100_000_000 for p in O.rglob('*')if p.is_file())
R=dict(schema='Theory369IntegralHistoryAdvisoryCoverageCheck-v1',status='PASS',automatic_promotions=0,parents=30,facets=137,actual_parent_facet_pairs=420,accepted_source_actions=22,broader_parents_closed=0,source_digest_pins_verified=27,preferred_receipts_PASS=11,proof_and_full_context_pins=True,all_private_files_under100MB=True,scope='Completeness and provenance consistency checker; it does not certify all new mathematics or replace root adjudication.')
(O/'advisory-coverage-check-v1.json').write_text(json.dumps(R,sort_keys=True,indent=2)+'\n');print('PASS coverage30parents/137facets/420actualpairs/22sourceactions,27sourcepins; allbroadparentsremainpending')

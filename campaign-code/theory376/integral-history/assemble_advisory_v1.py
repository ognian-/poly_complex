"""Lossless advisory binding/source/proof crosswalk. Counts do not prove claims."""
from pathlib import Path
import collections,datetime,gzip,hashlib,json,runpy
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
def read(p):
 b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def canon(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
 p=OUT/n;assert not p.exists();b=(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b);return pin(p)

D=read(OUT/'inventory-full-v1.json.gz')
L=read(OUT/'literal-question-guard-index-v1.json.gz')
auth=runpy.run_path(str(OUT/'authored_receiver_passes_v1.py'))
parents,actions,families=(auth[k]for k in ['PARENTS','ACTIONS','FAMILIES'])
names=sorted({b['facet_id']for b in D['incidences']});assert len(names)==250
family_by_facet={}
for indices,family,argument in families:
 for i in indices:
  fid=names[i-1];assert fid not in family_by_facet
  family_by_facet[fid]=dict(family=family,new_mathematical_argument=argument)
assert set(family_by_facet)==set(names)
assert set(parents)=={b['commitment_id']for b in D['incidences']}
assert set(actions)=={a['inventory_ordinal']for a in D['source_actions']}
Q={(x['commitment_id'],x['facet_id']):x for x in L}
selected=collections.defaultdict(list)
for r in read(OUT/'actual-selected-primary-spans-v1.json.gz')['rows']:
 s=r['mechanism']
 selected[r['request_id']].append(dict(physical_ordinal=r['physical_ordinal'],
   mechanism_id=s.get('mechanism_id'),source_claim=s.get('source_claim'),
   literal_source_inputs=s.get('inputs'),literal_operation=s.get('operation'),
   literal_outputs=s.get('outputs'),literal_guards=s.get('guards'),
   literal_source_falsifier=s.get('cheap_test'),
   actual_primary_span_refs=[dict(anchor=z['anchor'],actual_pin=z.get('actual_pin'),span_sha256=z.get('span_sha256'),digest_agrees=z.get('digest_agrees'),status=z.get('status','exposed'))for z in r['primary_read_spans']],
   authority='bounded primary bytes exposed; no universal source theorem or native realization inferred'))
proofs=[pin(OUT/p)for p in ['primary-proofs-v1.md','prescribed-matrix-proof-v1.md','native-signed-affine-receipt-v1.json.gz','anisotropic-choice-receipt-v1.json','prescribed-matrix-receipt-v1.json','source-guard-probes-receipt-v1.json']]
inventory_pin=pin(OUT/'inventory-full-v1.json.gz')
source_pin=pin(OUT/'complete-source-proposals-v1.json.gz')
root_metadata=ROOT/'campaign-code/theory376/root/metadata/receipt.json'
root_written=ROOT/'campaign-code/theory376/root/written-proposals/receipt-v1.json'
assert root_metadata.exists()
assert root_written.exists(),'Root actual-written complete receipt still pending; do not seal partial coverage.'
late=('New subsequent explicit construction: every singular integer A admits a continuous T4->X3 via an annihilator-character rational translate followed by the actual radial retraction; every nonsingular A is excluded by the top cup determinant. This is prescribed-pi1 existence, not affine carrier preservation, a full native chain matrix, an EML smooth seam map or a full higher classification.')
native_relevant={'native-higher','higher-attachment','native-prism','constraint-preimage','geometric-metric','full-history','ordered-group'}
rows=[]
for i,b in enumerate(D['incidences']):
 cid,fid=b['commitment_id'],b['facet_id'];rid='binding.'+str(i);family=family_by_facet[fid]
 full_literal=Q[cid,fid]['values']
 assert full_literal,'Never count null remaining_operand as a completed facet.'
 queries={}
 for arm in ['metadata','written-proposals']:
  queries[arm]={}
  for kind,key in [('facet',fid),('parent',cid)]:
   p=ROOT/'campaign-code/theory376/root'/arm/'queries'/kind/(key+'.json.gz')
   assert p.exists(),str(p)
   queries[arm][kind]=pin(p)
 row=dict(binding_ordinal=i,commitment_id=cid,facet_id=fid,
  operative_assignment_required=True,completed_local_input_only=False,
  original_operative_row_ref=dict(manifest=inventory_pin,json_pointer=f'/incidences/{i}/original_operative_row',canonical_sha256=canon(b['original_operative_row'])),
  full_context_occurrences=[dict(original_ref=r,local_payload_ref=dict(manifest=inventory_pin,json_pointer=f'/incidences/{i}/complete_context_occurrences/{j}'),canonical_sha256=canon(c))for j,(r,c)in enumerate(zip(b['all_context_refs'],b['complete_context_occurrences']))],
  all_nonnull_literal_questions_guards_tests_and_remaining_operands=full_literal,
  new376_facet_mathematical_investigation=family,
  new376_original_parent_investigation=parents[cid],
  later_prescribed_matrix_feedback=late if family['family']in native_relevant else 'The singular-A radial map changes no supplied original operand for this binding: its exact literal source/receiver map, guards and missing producer above remain operative.',
  changed_producer_evidence=proofs,
  exact_source_investigation=dict(question_id=rid,selected_source_questions=selected[rid],
    proposal_ref=dict(manifest=source_pin,json_pointer=f'/proposals/{i}'),
    actual_receiver_requirement=full_literal,
    tested_construction_or_mismatch=family['new_mathematical_argument'],
    bounded_result='Only the explicitly scoped new native/source controls are constructed. A source mechanism without the literal original input/morphism cannot discharge this receiver.',
    registered_missing_producer_commitment=cid,
    reopening='Supply the exact literal remaining operand recorded above, or a changed watched source/producer that verifies the same coefficient/domain/branch/orientation/grading/variance/realization guards.'),
  actual_current_query_artifacts=queries,
  source_exposure_is_not_universal_theorem_review=True,
  authoritative_disposition='unadjudicated advisory; root alone may publish scoped result or explained unchanged receiver',
  original_completion_test_closed=False,automatic_promotions=0,native_ports=0)
 rows.append(row)
parents_out=[dict(**q,new376_substantive_investigation=parents[q['commitment_id']],
   later_prescribed_matrix_feedback=late,complete_original_parent_ref=dict(manifest=inventory_pin,json_pointer=f'/full_primary_parents/{i}'),
   full_original_parent_closed=False,automatic_promotions=0)for i,q in enumerate(D['questions'])]
facets_out=[dict(facet_id=fid,**family_by_facet[fid],
   explicit_parent_bindings=[dict(commitment_id=r['commitment_id'],binding_ordinal=r['binding_ordinal'])for r in rows if r['facet_id']==fid],
   every_full_context_preserved=True,original_facet_closed=False)for fid in names]
literal_actions=read(OUT/'all22-resolved-original-source-primary-spans-v1.json.gz')
actions_out=[dict(**a,new376_actual_source_investigation=actions[a['inventory_ordinal']],
  new376_original_parent_investigation=parents[a['commitment_id']],
  receiver_control_receipt=pin(OUT/'source-guard-probes-receipt-v1.json'),
  scope='Source-local derivation/explicit bounded control and literal original receiver test; no automatic original map',
  semantic_executable=False)for a in literal_actions]
artifacts=dict(bindings=save('all734-literal-binding-investigations-v1.json.gz',dict(rows=rows,automatic_promotions=0)),
 facets=save('all250-facet-investigations-v1.json',facets_out),
 parents=save('all30-original-parent-investigations-v1.json',parents_out),
 actions=save('all22-literal-action-investigations-v1.json.gz',actions_out))
assert len(rows)==734 and sum(len(r['full_context_occurrences'])for r in rows)==1880
receipt=save('complete-coverage-receipt-v1.json',dict(status='PASS-ADVISORY-CROSSWALK',
 utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 counts=dict(parents=30,facets=250,operative_bindings=734,full_context_occurrences=1880,literal_actions=22,completed_local_inputs_retained_without_replay=16),
 artifacts=artifacts,root_actual_metadata=pin(root_metadata),root_actual_written=pin(root_written),
 completed_input_indices=D['completed_local_input_indices'],
 source_exposure_count=19117,selected_occurrences_count=173,
 source_review_boundary='Complete byte/metadata exposure is not complete mathematical source certification. Explicit source arguments are limited to authored action/family cards and the proofs; all unseen source premises remain debt.',
 all_original_tests_pending=True,automatic_promotions=0,native_ports=0,all15_hard_gates_open=True,
 coverage_is_not_mathematical_completion=True,root_adjudication_required=True))
print(json.dumps(dict(status='PASS',receipt=receipt,artifacts=artifacts)))

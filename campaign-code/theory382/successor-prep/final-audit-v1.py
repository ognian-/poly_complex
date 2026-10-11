from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
O=Path(__file__).resolve().parent
D='campaign-code/theory382/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
p=read(D+'successor-prep/next-tests-v1.json')
r=read(D+'root/selected-records-input-v1.json')
c=read(D+'root/complete-receiver-coverage-v1.json')
l=read(D+'root/local-debt-lifecycle-v1.json')
a=read(D+'successor-prep/whole-view-assignment-v1.json')
assert r['root_adjudicated'] and c['root_adjudicated']
assert len(r['records'])==27 and len(c['rows'])==2298
assert l['new_completed_scoped_clauses']==27 and len(l['completed_bindings'])==86
assert not p['pending_root_inputs'] and p['automatic_promotions']==0
assert len(p['tests'])==28 and {x for t in p['tests']for x in t['consumes_record_ids']}=={x['id']for x in r['records']}
assert len({x for t in p['tests']for x in t['predecessor_test_ids']})==25
idx=[i for x in a['parent_assignments']for i in x['complete_operative_incidence_indices']]
assert len(idx)==len(set(idx))==2298
assert len(a['parent_assignments'])==63 and len(a['source_action_assignments'])==46
assert len({x['inventory_ordinal']for x in a['source_action_assignments']})==46
byid={t['id']:t for t in p['tests']}
contact=byid['original-graph-contact-cellular-map-and-volume-obstruction']
assert 'already has a continuous carrier' in contact['exact_current_guard']
assert 'based-homotopy' in contact['exact_current_guard'] and 'zero in target H1' in contact['exact_current_guard']
assert 'centralizers' in contact['experiment']
eml=byid['inverse-eml-scaled-receiver-and-explicit-signature-extension']
assert 'full stated inverse-enriched' in eml['exact_current_guard']
assert 'separately tagged mathematical extension' in eml['experiment']
cubic=byid['cubic329-new-fano-producer-after-irreducible-scroll']
assert 'geometrically irreducible' in cubic['exact_current_guard'] and 'locally finished' in cubic['exact_current_guard']
assert 'genuinely different from splitting T' in cubic['experiment']
x3=byid['x3-puncture-kernel-and-integral-dga-transfer']
assert 'strictly coalgebra' in x3['exact_current_guard'] and 'not' not in x3['exact_current_guard'].split('strictly coalgebra')[0]
k3=byid['six-line-k3-monodromy-and-product-curve-correspondence']
assert 'root-proposed' in k3['experiment'] and 'H1=0' in k3['exact_current_guard']
assert p['protected_effort']['proposed_paper_implementation_units']*4>=p['protected_effort']['proposed_substantive_effort_units']
seen={}
def walk(x):
 if isinstance(x,list):
  for y in x:walk(y)
 elif isinstance(x,dict):
  if isinstance(x.get('path'),str) and 'sha256'in x and 'bytes'in x:
   q=x['path']
   if q not in seen:seen[q]=pin(q)
   assert all(seen[q][k]==x[k]for k in ['path','bytes','sha256']),(q,'pin mismatch')
  for y in x.values():walk(y)
walk(p);walk(a)
out=dict(schema='Theory382SuccessorFinalAudit-v1',status='PASS',automatic_promotions=0,
 root_admitted_records=27,successor_tests=28,predecessor_test_lineages=25,parents=63,facets=557,
 operative_bindings=2298,literal_source_actions=46,historical_contexts=5307,completed_whole_inputs=86,
 unique_resolved_file_pins=len(seen),root_contact_repair_consumed=True,full_inverse_EML_obstruction_consumed=True,
 cubic_irreducibility_and_birationality_consumed=True,strict_X3_coalgebra_consumed=True,
 K3_product_curve_map_is_unexecuted_proposal=True,all_future_execution_claims=False,
 authority='Advisory final-pin and semantic-boundary verification; root alone adopts portfolio.',
 authoritative_inputs=[pin(D+'root/'+s)for s in ['selected-records-input-v1.json','complete-receiver-coverage-v1.json','root-residual-decisions-v1.json','local-debt-lifecycle-v1.json','mathematical-adjudication-v1.md']])
raw=(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n').encode()
f=O/'final-audit-v1.json';assert not f.exists()or f.read_bytes()==raw;f.write_bytes(raw)
print(json.dumps(out,sort_keys=True))

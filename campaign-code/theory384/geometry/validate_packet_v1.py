"""Coverage and frozen-input consistency; no mathematical admission."""
import pathlib,json,gzip,sys,hashlib,collections
P=pathlib.Path(__file__).parent
sys.path.insert(0,'campaign-code/theory381-385/continuation-prep')
from read_inventory_v1 import Adapter
A=Adapter('campaign-code/theory384/continuity-prep/adapter-input-v1.json')
def read(n):
 p=P/n;b=p.read_bytes();return json.loads(gzip.decompress(b)if n.endswith('.gz')else b)
def sha(x):return hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
D=read('full-assigned-inputs-v1.json.gz');live=A.compact_lane_payload('geometry');assert live==D
rows=read('592-binding-coverage-v1.json.gz')['rows'];facets=read('200-individual-facet-passes-v1.json')['rows'];parents=read('16-parent-passes-v1.json')['rows'];sources=read('12-literal-source-action-passes-v1.json')['rows'];c=read('candidate-records-v1.json')
pair=lambda b:(b['commitment_id'],b['facet_id'])
assert len(rows)==len({pair(b)for b in rows});assert {pair(b)for b in rows}=={pair(b)for b in D['incidences']}
lookup={pair(b):b for b in rows};direct=[]
for frozen in D['incidences']:
 b=A.binding_payload(*pair(frozen));assert b==frozen
 r=lookup[pair(b)];assert r['latest_root_residual_consumed']==b['latest_receiver']['latest_root_current_residual'];assert r['all_context_refs']==b['all_context_refs'];assert r['literal_original_operative_requirement']==b['original_operative_row'];assert r['receiver_local_application']['literal_requirement_consumed'];assert r['receiver_local_application']['prospective_probe'];assert not r['facet_closed'] and not r['full_parent_closed'];assert b['latest_receiver']['previous_campaign']==383
 direct.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],binding_payload_canonical_sha256=sha(b),latest_receiver_canonical_sha256=sha(b['latest_receiver']),context_occurrences=len(b['all_context_refs'])))
assert {f['facet_id']for f in facets}=={b['facet_id']for b in rows};assert {q['commitment_id']for q in parents}=={q['commitment_id']for q in D['questions']}
assert {q['inventory_ordinal']for q in sources}=={q['inventory_ordinal']for q in D['source_actions']}
for r in sources:assert r['exact_source_line_pins'] and r['source_action_outcome']['actual_receiver_test'] and not r['source_action_outcome']['source_action_closed']
assert A.completed_local_input_payload('geometry')==D['completed_local_inputs'];assert A.completed_scoped_clause_payload('geometry')==D['new_completed_scoped_clause_inputs']
for r in c['scoped']+c['pending']:assert r['existing_bindings'] and r['existing_facets'] and r['remaining_operand'] and r['cheapest_falsifier'] and not r['root_adjudicated']
# All explicit byte pins generated for the advisory packet must resolve unchanged.
checked=set()
def pins(x):
 if isinstance(x,dict):
  if {'path','sha256','bytes'}<=set(x) and isinstance(x['path'],str):
   p=pathlib.Path(x['path']);key=(str(p),x['sha256'])
   if key not in checked:
    raw=p.read_bytes();assert len(raw)==x['bytes'] and hashlib.sha256(raw).hexdigest()==x['sha256'],str(p);checked.add(key)
  for y in x.values():pins(y)
 elif isinstance(x,list):
  for y in x:pins(y)
for n in ['candidate-records-v1.json','family-applications-v1.json','12-literal-source-action-passes-v1.json','public-cli-receipt-v1.json','strict-cli-validation-v1.json','proposed-checked-services-v1.json','postchange-producers-v1.json','bounded-attempts-v1.json','external-primary-source-pins-v1.json']:pins(read(n))
out=dict(status='PASS',counts=dict(parents=len(parents),facets=len(facets),bindings=len(rows),source_actions=len(sources),completed_lane_inputs=len(D['completed_local_inputs']),new_completed_clause_inputs=len(D['new_completed_scoped_clause_inputs']),historical_context_occurrences=sum(len(b['all_context_refs'])for b in D['incidences']),scoped_candidate_records=len(c['scoped']),pending_candidate_records=len(c['pending']),byte_pins_checked=len(checked)),explicit_adapter_access=dict(compact_lane_payload=True,binding_payload_count=len(direct),completed_local_input_payload=True,completed_scoped_clause_payload=True,latest_receiver_previous_campaign=383),binding_payload_receipts=direct,automatic_promotions=0,mathematical_admission=False)
(P/'packet-validation-v1.json').write_text(json.dumps(out,indent=2));print('PASS',out['counts'])

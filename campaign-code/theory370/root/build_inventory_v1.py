"""Project the entire actual predecessor scope without rewriting old receivers."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
s='campaign-code/theory370/execution-scope-v1.json';scope=json.loads((R/s).read_bytes());sp=pin(s)
oldp='campaign-code/theory369/root/operative-inventory-v1.json';old=json.loads((R/oldp).read_bytes())
rows=list(old['incidences']);original={(r['commitment_id'],r['facet_id']) for r in rows}
contexts={}
for i,q in enumerate(scope['questions']):
 for j,f in enumerate(q['current_facet_receiver_interpretations']):
  key=q['commitment_id'],f['facet_id'];contexts[key]=f
  if key not in original:
   rows.append(dict(commitment_id=key[0],facet_id=key[1],
    remaining_operand=f['current_remaining_operand'],guards=f['literal_registered_guards'],
    prior_receiver=dict(manifest=sp,json_pointer=f'/questions/{i}/current_facet_receiver_interpretations/{j}',canonical_sha256=sha256(canonical(f)).hexdigest(),full_record_preserved=True)))
assert len(rows)==len({(x['commitment_id'],x['facet_id']) for x in rows})==1229
assert len({x['facet_id'] for x in rows})==290
requests=[]
for i,q in enumerate(scope['questions']):
 cid=q['commitment_id'];pending=q['root_theory369_next_action']['new_local_producers_and_missing_operands']
 requests.append(dict(request_id='parent:'+cid,kind='parent',identity=cid,
  query=q['question']+' '+str(q['current_parent_remaining_operand'])+' '+' '.join(x['pending_native_or_target'] if isinstance(x['pending_native_or_target'],str) else json.dumps(x['pending_native_or_target'],ensure_ascii=False) for x in pending),
  parent_ids=[cid],question_origin=dict(manifest=sp,json_pointer=f'/questions/{i}',canonical_sha256=sha256(canonical(q)).hexdigest()),
  original_completion_test=q['completion_test'],current_changed_receiver_debt=pending))
for fid in sorted({r['facet_id'] for r in rows}):
 bindings=[r for r in rows if r['facet_id']==fid];parents=sorted(r['commitment_id'] for r in bindings)
 f=contexts[parents[0],fid]
 query=f.get('explicit_prospective_request') or f.get('question')
 if not query:
  op=f.get('current_remaining_operand',bindings[0]['remaining_operand'])
  query=fid.replace('-',' ')+' '+(op if isinstance(op,str) else json.dumps(op,ensure_ascii=False))
 requests.append(dict(request_id='facet:'+fid,kind='facet',identity=fid,query=query,
  parent_ids=parents,receiver_origins=[r['prior_receiver'] for r in bindings],
  query_boundary='Candidate exposure only; exact receiver-local guards, proofs and target construction decide.'))
assert len(requests)==353
out=dict(schema='Theory370CompleteOperativeReceiverInventory-v1',complete_parent_scope=sp,
 original_inventory=pin(oldp),parents=63,facets=290,operative_incidences=1229,
 original1035_incidence_prefix_preserved=rows[:1035]==old['incidences'],
 all_historical_variants_and_source_actions_retained_by_pinned_scope=True,
 incidences=rows,requests=requests,actual_metadata_execution_claimed=False,
 automatic_promotions=0)
p=R/'campaign-code/theory370/root/operative-inventory-v1.json';assert not p.exists();p.write_bytes(canonical(out)+b'\n')
print(json.dumps(dict(status='PASS',parents=63,facets=290,pairs=1229,queries=353)))

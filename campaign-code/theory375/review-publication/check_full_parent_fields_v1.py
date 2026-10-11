"""Actual full literal parent-field and old-context-prefix conservation."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
inputs=[pin(p)for p in ['campaign-code/theory375/execution-scope-v1.json','planning/after-theory375/scope-v1.json']]
opening=json.loads((R/inputs[0]['path']).read_bytes());successor=json.loads((R/inputs[1]['path']).read_bytes())
old={q['commitment_id']:q for q in opening['questions']};new={q['commitment_id']:q for q in successor['questions']}
assert len(old)==len(new)==63 and set(old)==set(new)
fields=[];contexts=0
for cid,q in old.items():
 s=new[cid]
 for key,value in q.items():
  if key=='current_facet_receiver_interpretations':
   assert s[key][:len(value)]==value,(cid,key);contexts+=len(value)
  else:assert key in s and s[key]==value,(cid,key)
  fields.append(dict(commitment_id=cid,key=key,old_value_canonical_sha256=hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest(),literal_preservation='PASS'))
assert contexts==5077
assert [pin(p['path'])for p in inputs]==inputs
receipt=dict(schema='Theory375AllLiteralParentFieldConservation-v1',status='PASS',inputs=inputs,parents=63,original_direct_parent_fields_checked=len(fields),old_history_context_prefixes_checked=contexts,all_original_questions_tests_actions_guards_contexts_and_other_fields_preserved=True,parent_field_checks=fields,mathematical_authority='Literal immutable conservation only; no mathematical proof or closure.',automatic_promotions=0,authoritative_mutations=0)
p=D/'full-parent-field-conservation-v1.json';assert not p.exists();p.write_text(json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',receipt=pin(str(p.relative_to(R))),parents=63,all_direct_fields=len(fields),all_old_contexts=contexts)))

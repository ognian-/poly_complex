#!/usr/bin/env python3
"""Correct the export boundary: receipt collection, never native transition data."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[3];D=Path('campaign-code/theory439/continuity')
def pin(p):
 b=(R/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,b):
 q=R/p
 if q.exists() and q.read_bytes()!=b:raise ValueError('Immutable artifact differs: '+str(p))
 q.write_bytes(b)
rows=[json.loads(x) for x in (R/D/'trajectory-research-export-v1.jsonl').read_text().splitlines()]
for r in rows:
 diagram=r['construction_diagram'];diagram['kind']='compressed-research-receipt-collection';diagram['ordering']='The collection is ordered for reading; it does not assert native transitions or dependencies between independently computed probes.'
 for a in diagram['actions']:
  a.pop('dependency_action_ids');a.pop('input_state_digest');a['output_receipt_digest']=a.pop('output_state_digest');a['captured_native_state_transition']=False;a['question_context']=r['question_and_initial_proposal']
write(D/'trajectory-research-export-v2.jsonl',b''.join((json.dumps(r,sort_keys=True,ensure_ascii=False)+'\n').encode() for r in rows))
e=json.loads((R/D/'trajectory-evaluation-v1.json').read_text());e['research_export']=pin(D/'trajectory-research-export-v2.jsonl');e['prior_export']=pin(D/'trajectory-research-export-v1.jsonl');e['prior_evaluation']=pin(D/'trajectory-evaluation-v1.json');e['correction']='Version2 removes serialized evidence ordering as an implied dependency DAG or captured state transition. The actual pin collection is retrospective research evidence, not native state-action data. No mathematical or test counts change.';e['research_receipt_count']=e.pop('source_action_steps');write(D/'trajectory-evaluation-v2.json',(json.dumps(e,indent=2,ensure_ascii=False)+'\n').encode());print(json.dumps(pin(D/'trajectory-evaluation-v2.json')))

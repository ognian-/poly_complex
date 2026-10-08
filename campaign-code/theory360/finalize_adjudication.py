"""Append-only identity/fresh-debt refinement after independent continuity audit."""
import json,hashlib
from copy import deepcopy
from pathlib import Path
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=hashlib.sha256((R/p).read_bytes()).hexdigest())
def union(*xs):
 out=[];seen=set()
 for seq in xs:
  for x in seq:
   key=json.dumps(x,sort_keys=True)
   if key not in seen:out.append(deepcopy(x));seen.add(key)
 return out
source=read('theory360-source-context-manifest-v2.json');refs={r['source_id']:r for r in source['sources']};a=read('theory360-commitment-adjudication.json');src=read('campaign-code/theory360/corpus/selected-source-pins.json')
for row in a['rows']:
 cid=row['commitment_id'];facets=[f for f in a['new_parent_attached_facets']if cid in f['parents']]
 row['source_ids']=union(row['source_ids'],[s for f in facets for s in f.get('source_ids',[])],[s['source_id']for s in src['sources']if cid in s['parent_associations']]);assert all(s in refs for s in row['source_ids'])
 row['source_context_refs']=[refs[s]for s in row['source_ids']]
 row['historical_source_advice_exact_missing_operand']=row.pop('exact_missing_operand')
 row['historical_source_advice_concrete_new_probe']=row.pop('concrete_new_probe')
 row['exact_missing_operand']='Actual missing map/producer after integrating all current local results: '+row['remaining_full_question']
 row['concrete_new_probe']=row['next_action']
 row['current_local_debt_separate_from_historical_advice']=True
 row['proofs']=union(row['proofs'],[pin('theory360-source-context-manifest-v2.json')])
a.update(schema='Theory360FullQuestionRootAdjudication-v2',previous=pin('theory360-commitment-adjudication.json'),continuity_audit=pin('campaign-code/theory360/review/scope/adjudication-draft-audit-v2.json'),reason='Union every acceptedfacet/selectedsourceparent identity; distinguish historicalsourceadvice from current integratedlocaldebt',final_scope_conservation=True)
p=R/'theory360-commitment-adjudication-v2.json';assert not p.exists();p.write_text(json.dumps(a,indent=2,sort_keys=True)+'\n')
c=read('theory360-question-context.json');c.update(schema='Theory360RetainedQuestionContext-v2',previous=pin('theory360-question-context.json'),root_adjudication=pin(str(p.relative_to(R))))
by={r['commitment_id']:r for r in a['rows']}
for r in c['rows']:
 row=by[r['commitment_id']];r.update(source_ids=row['source_ids'],source_context=row['source_context_refs'],root_disposition_path='theory360-commitment-adjudication-v2.json')
p=R/'theory360-question-context-v2.json';assert not p.exists();p.write_text(json.dumps(c,indent=2,sort_keys=True)+'\n')
print('Refined63 source/facetidentity unions and currentdebt; preservedv1history')

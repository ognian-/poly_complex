"""Root projection of all inherited operative receivers, preserving exact origins."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,address,x):return dict(manifest=pin(p),json_pointer=address,canonical_sha256=hashlib.sha256(canonical(x)).hexdigest(),full_record_preserved=True)
p='campaign-code/theory368/postchange/root-actual-continuity-finalizer-input-v3.json'; base=json.loads((ROOT/p).read_text());r='campaign-code/theory368/postchange/root-actual-complete1035-receiver-adjudication-v2.json';extra=json.loads((ROOT/r).read_text());s='planning/after-theory368/scope-v1.json';scope=json.loads((ROOT/s).read_text());questions={q['commitment_id']:q for q in scope['questions']}; rows=[]
for i,parent in enumerate(base['parent_feedback']):
 for j,x in enumerate(parent['receiver_incidence_feedback']):
  rows.append(dict(commitment_id=parent['commitment_id'],facet_id=x['facet_id'],prior_receiver=ref(p,f'/parent_feedback/{i}/receiver_incidence_feedback/{j}',x),remaining_operand=x['remaining_operand'],guards=x['guard_analysis']))
for i,x in enumerate(extra['additional48_reviews']):
 rows.append(dict(commitment_id=x['commitment_id'],facet_id=x['facet_id'],prior_receiver=ref(r,f'/additional48_reviews/{i}',x),remaining_operand=x['full_remaining_operand'],guards=x['exact_guard_analysis']))
pairs={(x['commitment_id'],x['facet_id']) for x in rows};assert len(rows)==len(pairs)==1035;assert len({x['facet_id'] for x in rows})==228
requests=[]
for cid,q in questions.items():
 requests.append(dict(request_id='parent:'+cid,kind='parent',identity=cid,query=q['question']+' '+q['current_parent_remaining_operand'],parent_ids=[cid],question_origin=ref(s,'/questions/'+str(scope['questions'].index(q)),q),original_completion_test=q['completion_test']))
for fid in sorted({x['facet_id'] for x in rows}):
 bindings=[x for x in rows if x['facet_id']==fid]; parents=sorted({x['commitment_id'] for x in bindings});prospects=[]
 for cid in parents:
  q=questions[cid]
  for key in ['current_facet_receiver_interpretations','complete_theory368_new_discovery_questions']:
   for y in q.get(key,[]):
    if y.get('facet_id')==fid:prospects.append(y.get('explicit_prospective_request') or y.get('question'))
 query=next((q for q in prospects if q),None)
 if not query:
  # Literal changed-receiver investigation, not an inferred semantic map.
  operand=bindings[0]['remaining_operand'];query=fid.replace('-',' ')+' '+(operand if isinstance(operand,str) else json.dumps(operand,ensure_ascii=False))
 requests.append(dict(request_id='facet:'+fid,kind='facet',identity=fid,query=query,parent_ids=parents,receiver_origins=[x['prior_receiver'] for x in bindings],query_boundary='Lexical current-atlas candidate exposure only; every parent binding still needs exact receiver-local guard review'))
out=dict(schema='Theory369CompleteOperativeReceiverInventory-v1',automatic_promotions=0,complete_parent_scope=pin(s),parents=63,facets=228,operative_incidences=1035,incidences=rows,requests=requests,actual_metadata_execution_claimed=False,guards_and_all_historical_variants_retained_by_exact_origin=True)
path=ROOT/'campaign-code/theory369/root/operative-inventory-v1.json';assert not path.exists();path.write_bytes(canonical(out)+b'\n');print(json.dumps(dict(status='PASS',inventory=pin(str(path.relative_to(ROOT))),parents=63,facets=228,pairs=1035,queries=len(requests))))

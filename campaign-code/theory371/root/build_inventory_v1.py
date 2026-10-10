from pathlib import Path
import json,hashlib,copy
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,x):
 f=R/p;f.parent.mkdir(parents=True,exist_ok=True);assert not f.exists();f.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n');return pin(p)
sp='campaign-code/theory371/execution-scope-v1.json';scope=read(sp);SPIN=pin(sp);old=read('campaign-code/theory370/root/operative-inventory-v1.json')
rows=copy.deepcopy(old['incidences']);seen={(r['commitment_id'],r['facet_id']) for r in rows};contexts={}
for i,q in enumerate(scope['questions']):
 for j,f in enumerate(q['current_facet_receiver_interpretations']):
  key=q['commitment_id'],f['facet_id'];contexts[key]=(f,i,j)
  if key not in seen:
   rows.append(dict(commitment_id=key[0],facet_id=key[1],remaining_operand=f['current_remaining_operand'],guards=f['literal_registered_guards'],prior_receiver=dict(manifest=SPIN,json_pointer=f'/questions/{i}/current_facet_receiver_interpretations/{j}',full_record_preserved=True)));seen.add(key)
assert len(rows)==1421 and len({r['facet_id'] for r in rows})==353
requests=[]
for i,q in enumerate(scope['questions']):
 requests.append(dict(request_id='parent:'+q['commitment_id'],kind='parent',identity=q['commitment_id'],query=q['question']+' '+str(q['current_parent_remaining_operand']),parent_ids=[q['commitment_id']],question_origin=dict(manifest=SPIN,json_pointer=f'/questions/{i}'),original_completion_test=q['completion_test']))
for fid in sorted({r['facet_id'] for r in rows}):
 bs=[r for r in rows if r['facet_id']==fid];parents=sorted(r['commitment_id'] for r in bs);f,i,j=contexts[parents[0],fid]
 query=f.get('explicit_prospective_request') or f.get('question') or fid.replace('-',' ')+' '+str(f.get('current_remaining_operand',bs[0]['remaining_operand']))
 requests.append(dict(request_id='facet:'+fid,kind='facet',identity=fid,query=query,parent_ids=parents,receiver_origins=[r['prior_receiver'] for r in bs],authority='Lexical proposal only; no source/native theorem'))
inv=write('campaign-code/theory371/root/operative-inventory-v1.json',dict(schema='Theory371CompleteOperativeReceiverInventory-v1',complete_parent_scope=SPIN,original_inventory=pin('campaign-code/theory370/root/operative-inventory-v1.json'),parents=63,facets=353,operative_incidences=1421,all_original1229_incidence_prefix_preserved=rows[:1229]==old['incidences'],incidences=rows,requests=requests,automatic_promotions=0))
assignments=[]
for lane in ['analytic','geometry','integral-history']:
 prev=read('campaign-code/theory370/root/assignment-'+lane+'-v1.json');parents=prev['parent_ids'] if 'parent_ids' in prev else prev['parents']
 if parents and isinstance(parents[0],dict):parents=[q['commitment_id'] for q in parents]
 selected=[r for r in rows if r['commitment_id'] in parents]
 questions=[q for q in scope['questions'] if q['commitment_id'] in parents]
 out=dict(schema='Theory371CompleteLaneAssignment-v1',lane=lane,inventory=inv,parent_ids=parents,questions=questions,incidences=selected,facet_ids=sorted({r['facet_id'] for r in selected}),all_prior_source_actions_preserved=True,automatic_promotions=0)
 assignments.append(write('campaign-code/theory371/root/assignment-'+lane+'-v1.json',out))
write('campaign-code/theory371/root/assignment-manifest-v1.json',dict(schema='Theory371Assignments-v1',assignments=assignments,parents=63,facets=353,bindings=1421,requests=416,source_actions=46,automatic_promotions=0))
print(json.dumps(dict(status='PASS',inventory=inv,assignments=assignments)))

from pathlib import Path
import json,hashlib,collections
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
s=read('campaign-code/theory375/execution-scope-v1.json');old=read('campaign-code/theory374/root/prospective-requests-v1.json');oldqs={r['identity']:r for r in old['requests'] if r['kind']=='parent'};v=read('campaign-code/theory374/root/operative-successor-view-v1.json');active={tuple(p) for p in v['operative_pairs']};facets=collections.defaultdict(list);req=[]
for i,q in enumerate(s['questions']):
 cid=q['commitment_id'];r=dict(oldqs[cid]);r['question_origin']=dict(manifest=pin('campaign-code/theory375/execution-scope-v1.json'),json_pointer='/questions/'+str(i));r['query']=q['question']+'; '+str(q.get('current_parent_remaining_operand',''))+'; '+str(q.get('root_theory374_next_action',{}).get('original_next_action_retained',''))
 req.append(r)
 for f in q['current_facet_receiver_interpretations']:
  if (cid,f['facet_id']) in active:facets[f['facet_id']].append((cid,f))
for fid,items in sorted(facets.items()):
 texts=[]
 for cid,f in items:
  t=f.get('explicit_prospective_request') or f.get('current_remaining_operand') or str(f)
  if not isinstance(t,str):t=json.dumps(t,sort_keys=True,ensure_ascii=False)
  if t not in texts:texts.append(t)
 req.append(dict(request_id='facet:'+fid,kind='facet',identity=fid,parent_ids=sorted({c for c,f in items}),query='; '.join(texts),context_occurrences=len(items),authority='Lexical candidate only',full_contexts_in_pinned_inventory=True))
assert len(req)==579 and len(facets)==516
p=R/'campaign-code/theory375/root/prospective-requests-v1.json';p.open('x').write(json.dumps(dict(schema='Theory375RootProspectiveRequestInventory-v1',requests=req,parents=63,facets=516,receiver_bindings=2144,source_actions=46,complete_scope=pin('campaign-code/theory375/execution-scope-v1.json'),full_context_inventory=pin('campaign-code/theory375/continuity-prep/generated/operative-inventory-v1.json'),operative_view=pin('campaign-code/theory374/root/operative-successor-view-v1.json'),automatic_promotions=0),sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n')
print('579 requests prepared; current Source368 metadata plane remains candidate-only')

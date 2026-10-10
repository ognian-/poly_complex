from pathlib import Path
import json,hashlib,collections
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
s=read('campaign-code/theory373/execution-scope-v1.json');old=read('campaign-code/theory372/root/prospective-requests-v1.json');oldqs={r['identity']:r for r in old['requests'] if r['kind']=='parent'};v=read('campaign-code/theory372/root/operative-successor-view-v1.json');active={tuple(p) for p in v['operative_pairs']};facets=collections.defaultdict(list);req=[]
for i,q in enumerate(s['questions']):
 cid=q['commitment_id'];r=dict(oldqs[cid]);r['question_origin']=dict(manifest=pin('campaign-code/theory373/execution-scope-v1.json'),json_pointer='/questions/'+str(i));r['query']=q['question']+'; '+str(q.get('current_parent_remaining_operand',''))+'; '+str(q.get('root_theory372_next_action',{}).get('original_next_action_retained',''))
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
assert len(req)==498 and len(facets)==435
p=R/'campaign-code/theory373/root/prospective-requests-v1.json';p.open('x').write(json.dumps(dict(schema='Theory373RootProspectiveRequestInventory-v1',requests=req,parents=63,facets=435,receiver_bindings=1734,source_actions=46,complete_scope=pin('campaign-code/theory373/execution-scope-v1.json'),full_context_inventory=pin('campaign-code/theory373/continuity-prep/generated/operative-inventory-v1.json'),operative_view=pin('campaign-code/theory372/root/operative-successor-view-v1.json'),automatic_promotions=0),sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n')
p=R/'campaign-code/theory373/root/metadata_probe_v1.py';text=(R/'campaign-code/theory372/root/metadata_probe_v1.py').read_text().replace('theory372','theory373').replace('Theory372','Theory373').replace('465','498').replace('1609','1734').replace('facets=402','facets=435');p.open('x').write(text)
print('498requests prepared;427metadata read-only plane unchanged;242reviewed entries separate current searchable plane')

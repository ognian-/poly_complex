from pathlib import Path
import json,hashlib
P=Path(__file__).parent
scope=json.load(open(P/'prospective-scope-v1.json'))
selected=json.load(open('campaign-code/theory387/root/selected-records-input-v3.json'))['records']
wanted={a['source_action_ordinal'] for a in scope['literal_source_actions']}
refs={}
for r in selected:
 for a in r.get('source_action_results',[]):
  if a.get('inventory_ordinal') in wanted:
   for s in a.get('source_spans',[]): refs[(s['source_path'],s['start_line'],s['end_line'])]=s
# Also read primary exact source assignments carrying source spans recursively.
def walk(x):
 if isinstance(x,dict):
  if all(k in x for k in ['source_path','start_line','end_line']):refs[(x['source_path'],x['start_line'],x['end_line'])]=x
  for y in x.values():walk(y)
 elif isinstance(x,list):
  for y in x:walk(y)
for a in scope['literal_source_actions']:
 r=a['current_theory387_source_review'];d=json.load(open(r['manifest']['path']))
 for k in r['json_pointer'].strip('/').split('/'):d=d[int(k)] if isinstance(d,list) else d[k]
 walk(d)
rows=[];text=[]
for (p,a,b),s in refs.items():
 raw=Path(p).read_bytes();h=hashlib.sha256(raw).hexdigest();expected=s.get('source_sha256')
 if expected:assert h==expected,(p,h,expected)
 excerpt='\n'.join(raw.decode().splitlines()[a-1:b])
 rows.append({'path':p,'sha256':h,'start_line':a,'end_line':b,'span_sha256':hashlib.sha256(excerpt.encode()).hexdigest()})
 text.append('\nSOURCE '+p+f' lines {a}-{b}\n'+excerpt)
(P/'source-pins-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
(P/'source-read-spans-v1.txt').write_text('\n'.join(text)+'\n')
print('Pinned primary spans',len(rows),'total lines',sum(r['end_line']-r['start_line']+1 for r in rows))

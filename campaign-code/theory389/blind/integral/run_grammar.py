from pathlib import Path
import sys,json,hashlib,datetime
from dataclasses import asdict
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
def save(n,x):(OUT/n).write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
config=json.loads((ROOT/'theory388-search-current-v1.json').read_text())
inputs=json.loads((OUT/'input-freeze-v1.json').read_text())
paths={'campaign-code/theory389/blind/integral/run_grammar.py','apoly/federated_atlas.py','apoly/mechanism_discovery.py','apoly/persistent_federated_atlas.py'}
for start in [config['data']['grammar'],config['current_written_grammar']['path']]:
 p=start
 while p:
  g=json.loads((ROOT/p).read_text())
  if 'parent' in g:paths.add(g['parent'])
  p=g.get('parent_manifest')
save('grammar-input-supplement-v1.json',dict(created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),frozen_before_grammar_queries=True,config=pin('theory388-search-current-v1.json'),pins=[pin(p) for p in sorted(paths)],automatic_promotions=0))
from theory253_global_index import grammar_chain
summary=[]
for scope,path in [('native-baseline-declarations',config['data']['grammar']),('written-baseline-declarations',config['current_written_grammar']['path'])]:
 rows,handles=grammar_chain(ROOT,path)
 records=[]
 for typ in inputs['grammar_output_sorts']:
  matches=[r for r in rows if r.get('output_sort')==typ]
  record=dict(output_sort=typ,total_matches=len(matches),limit=8,matches=[dict(declaration=r,source=asdict(handles[r['id']]),execution_binding_admitted_by_this_command=False) for r in matches[:8]])
  records.append(record)
  summary.append(dict(scope=scope,output_sort=typ,total_matches=len(matches),ids=[r['id'] for r in matches[:8]]))
 save(scope+'-grammar-v1.json',dict(grammar_manifest=pin(path),total_rows=len(rows),queries=records,authority='exact declaration address; no native execution binding',automatic_promotions=0))
save('grammar-summary-v1.json',summary)
print(json.dumps(summary,indent=2))

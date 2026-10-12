from pathlib import Path
import json,hashlib,subprocess,sys,datetime
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def save(name,x):(OUT/name).write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()=='c430cd308d4c16f3dad60f241aeed6dc80d646c6'
config=json.loads((ROOT/'theory388-search-current-v1.json').read_text())
clients=[json.loads((ROOT/f'benchmark-clients/{c}-v31.json').read_text()) for c in ['discrete-lie','condensed-perfectoid']]
queries=[dict(id=o['id'],client=c['client_id'],query=o['expected_type'],limit=3,kind='exact-target-name-retrieval') for c in clients for o in c['hard_obligations']]
queries += [dict(id='LIE-INTEGRAL-NEAR-MATCH',client='discrete-lie',query='Heisenberg integral action coefficient',limit=3,kind='hostile-near-match'),dict(id='COND-LIMIT-NEAR-MATCH',client='condensed-perfectoid',query='perfect scalar tensor Roos exchange',limit=3,kind='hostile-near-match')]
paths={'AGENTS.md','benchmark-halo-protocol.md','theory388-search-current-v1.json','theory388-search-manual-v1.md','halo-deltas/theory388/manifest.json','benchmark-clients/manifest.json','benchmark-clients/discrete-lie-v31.json','benchmark-clients/condensed-perfectoid-v31.json','apoly/current_atlas_search_qualified.py','apoly/reviewed_frontier_qualified.py','apoly/theory368_search.py','apoly/theory253_global_index.py','apoly/checked_source_service_qualified.py','apoly/checked_source_service.py','campaign-code/theory389/blind/integral/run_blind.py'}
# Freeze every file pin that the reviewed query owner verifies before any query.
def refs(x):
 if isinstance(x,dict):
  if set(['path','sha256','bytes'])<=x.keys() and isinstance(x['path'],str) and (ROOT/x['path']).is_file():paths.add(x['path'])
  for v in x.values():refs(v)
 elif isinstance(x,list):
  for v in x:refs(v)
refs(config['reviewed_frontier'])
manifest=json.loads((ROOT/config['reviewed_frontier']['manifest']['path']).read_text())
refs(manifest)
for library in manifest['libraries']:
 refs(json.loads((ROOT/library['records']['path']).read_text()))
refs(json.loads((ROOT/config['reviewed_frontier']['current_receiver_qualifications']['path']).read_text()))
refs(config['checked_source_services'])
for k in ('current_written_atlas','current_written_grammar'):refs(config[k])
paths.update(config['data'].values())
# Pin grammar ancestry and payload files without constructing a global Source.
for start in [config['data']['grammar'],config['current_written_grammar']['path']]:
 p=start
 while p:
  paths.add(p);g=json.loads((ROOT/p).read_text())
  for key in ('delta_path','path','base_path'):
   v=g.get(key)
   if isinstance(v,str) and (ROOT/v).is_file():paths.add(v)
  p=g.get('parent_manifest')
frozen=dict(schema='Theory389BlindIntegralInputs-v1',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline_commit='c430cd308d4c16f3dad60f241aeed6dc80d646c6',blind=True,prohibited_inputs_read=False,automatic_promotions=0,query_plan=queries,grammar_output_sorts=[o['expected_type'] for c in clients for o in c['hard_obligations']],grammar_limit=8,search_mode='pinned reviewed written retrieval plus exact grammar declarations; no global native initialization',pins=[pin(p) for p in sorted(paths)],client_residuals={c['client_id']:c['normalized_residuals'] for c in clients},nonclaims=['No native execution','No benchmark gate closure','No universal absence theorem','No authority promotion'])
save('input-freeze-v1.json',frozen)
print('Frozen',len(paths),'input files',flush=True)
from reviewed_frontier_qualified import QualifiedReviewedFrontier
owner=QualifiedReviewedFrontier(config)
try:
 results=[]
 for q in queries:
  result=owner.query(q['query'],q['limit']);save(q['id']+'-query-v1.json',result)
  results.append(dict(id=q['id'],eligible=result['eligible_records'],returned=[m['id'] for m in result['matches']],native_checker_calls=result['native_checker_calls']))
  print(results[-1],flush=True)
 save('query-summary-v1.json',results)
finally:owner.close()
for p in frozen['pins']:
 assert pin(p['path'])==p,p['path']
print('All frozen inputs unchanged',flush=True)

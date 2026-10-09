from pathlib import Path
import sys,json,gzip,hashlib,datetime,time
R=Path.cwd();P=R/'campaign-code/theory364/rdic-density'
sys.path.insert(0,str(R/'apoly'))
freeze=json.loads((P/'question-proposal-freeze-v1.json').read_text())
for name in ('config','manual','blind','complete_scope','full_parent_contexts'):
 ref=freeze[name];p=R/ref['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==ref['sha256']
config=json.loads((R/freeze['config']['path']).read_text())
from theory363_live_search_current_v2 import AtlasObjectBoundSearch
rows=[];live=None;t=time.monotonic()
try:
 live=AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data'])
 for i,q in enumerate(freeze['questions']):
  result=live.source.query(q['query'],limit=4)
  env=dict(schema='Theory364ActualAdvisorySourceQuery-v1',question=q,actual_query=result,automatic_promotions=0,created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),config=freeze['config'],manual=freeze['manual'],complete_contexts=freeze['full_parent_contexts'])
  raw=json.dumps(env,sort_keys=True,separators=(',',':')).encode();f=P/'queries'/f'{i:02d}.json.gz';f.write_bytes(gzip.compress(raw,mtime=0))
  row=dict(question_id=q['id'],query=q['query'],path=str(f.relative_to(R)),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),uncompressed_sha256=hashlib.sha256(raw).hexdigest(),native_checker_calls=0,automatic_promotions=0)
  rows.append(row);(P/'queries'/'progress-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
  print('PASS',q['id'],flush=True)
 live.verify()
finally:
 if live:live.close()
(P/'current-source-query-receipt-v1.json').write_text(json.dumps(dict(schema='Theory364RDICDensityActualQueries-v1',status='PASS',runs=rows,source_closed=True,elapsed_seconds=time.monotonic()-t,constructor_choice_at_execution='none selected',automatic_promotions=0),indent=2)+'\n')
print('SOURCE CLOSED',flush=True)

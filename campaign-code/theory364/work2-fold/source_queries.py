"""Fresh current363 Source calls, frozen before constructor selection."""
import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
sys.path.insert(0,str(Path.cwd()/'apoly'))
import theory363_search_v2 as op
import theory363_live_search_current_v2 as backend
OUT=Path(__file__).resolve().parent
config,ref=op.load_config(Path('theory363-search-current-v2.json'))
f=json.loads((OUT/'question-proposal-freeze-v1.json').read_text())
live=backend.AtlasObjectBoundSearch(use_catalogue=False,config=config['data'])
rows=[]
try:
 for q in f['queries']:
  r=live.source.query(q['text'],limit=4)
  target=OUT/'query-outputs'/('query-'+q['id']+'-v1.json')
  target.write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
  rows.append(dict(id=q['id'],path=str(target),sha256=hashlib.sha256(target.read_bytes()).hexdigest(),finished_utc=datetime.now(timezone.utc).isoformat(),native_checker_calls=0,automatic_promotions=r['automatic_promotions']))
  (OUT/'query-log-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
  print(json.dumps(rows[-1]),flush=True)
finally:live.close()

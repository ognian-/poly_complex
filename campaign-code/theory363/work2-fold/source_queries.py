"""Remaining actual current362 Source queries; no native checker executions."""
import sys,json
from pathlib import Path
from datetime import datetime,timezone
sys.path.insert(0,str(Path.cwd()/'apoly'))
import theory362_search as op
import theory362_live_search_current as backend
OUT=Path(__file__).resolve().parent
config,ref=op.load_config(Path('search-current.json'))
live=backend.AtlasObjectBoundSearch(use_catalogue=False,config=config['data'])
try:
 for q in json.loads((OUT/'question-proposal-freeze-v1.json').read_text())['queries'][1:]:
  r=live.source.query(q['text'],limit=4)
  (OUT/('query-'+q['id']+'-v1.json')).write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
  print(json.dumps(dict(id=q['id'],finished_utc=datetime.now(timezone.utc).isoformat(),native_checker_calls=0,automatic_promotions=r['automatic_promotions'])),flush=True)
finally:live.close()

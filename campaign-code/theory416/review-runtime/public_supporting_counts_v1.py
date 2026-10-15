"""Read installed416 engine counts under its admitted CPython contract."""
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'apoly'),str(ROOT/'campaign-code/theory416/runtime')]
import current_atlas_search_416 as router
cfg=json.loads((ROOT/'theory416-search-current-v1.json').read_bytes())
doc=router.extension(cfg)
given=json.loads((ROOT/'campaign-code/theory416/runtime/native/public-ready-given-v1.json').read_bytes())
engine=router.component(doc).engine(given);router.verify_engine(engine,doc)
print(json.dumps(dict(component='RecorderContinuation114_416',rules=len(engine._rules),interfaces=len(engine._interfaces),
    contract=engine._rules_digest,checker_calls=0,automatic_promotions=0),sort_keys=True))

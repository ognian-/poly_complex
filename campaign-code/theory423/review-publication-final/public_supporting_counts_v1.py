"""Observe inherited417 engine through421 current module, no checker calls."""
from pathlib import Path
import json,sys
R=Path(__file__).resolve().parents[3];sys.path[:0]=[str(R/'apoly'),str(R/'campaign-code/theory417/runtime')]
import current_atlas_search_417 as router
cfg=json.loads((R/'theory423-search-current-v1.json').read_bytes());doc=router.extension(cfg)
given=json.loads((R/'campaign-code/theory417/runtime/native/public-ready-given-v2.json').read_bytes())
e=router.component(doc).engine(given);router.verify_engine(e,doc)
print(json.dumps(dict(component='PrincipalProduct417',rules=len(e._rules),interfaces=len(e._interfaces),contract=e._rules_digest,checker_calls=0,automatic_promotions=0),sort_keys=True))

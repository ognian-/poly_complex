"""Observe actual admitted engine declarations without checker execution."""
from pathlib import Path
import json,sys
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
if sys.argv[1:] == ['RecorderPrincipal']:
 import current_atlas_search_415 as router
 config,_=router.frozen.load_config(R/'search-current.json');doc=router.extension(config)
 C=router.component(doc);e=C.engine([]);router.verify_engine(e,doc)
 print(json.dumps(dict(component='RecorderPrincipal415',rules=len(e._rules),interfaces=len(e._interfaces),engine_contract_digest=e._rules_digest,checker_calls=0,automatic_promotions=0)))
elif sys.argv[1:] == ['Euler']:
 import current_atlas_search_389 as router
 from theory389_interval_native import engine
 config,_=router.frozen.load_config(R/'search-current.json');ad=router.extension(config)
 e=engine([]);router.verify_engine_admission(e,ad);e._verify()
 print(json.dumps(dict(component='Euler389',rules=len(e._rules),interfaces=len(e._interfaces),checker_calls=0,automatic_promotions=0)))
else:raise ValueError('Explicit component required')

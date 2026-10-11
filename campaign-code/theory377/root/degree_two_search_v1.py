"""Public written queries, frozen before local construction; no native inference."""
from pathlib import Path
import json, runpy, hashlib, datetime
R=Path(__file__).resolve().parents[3]
P=R/'campaign-code/theory377/root'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
seal=json.loads((R/'campaign-code/theory377/blind/seal-v1.json').read_bytes())
for ref in seal['files']:
 assert pin(ref['path'])==ref
queries=[
 'integral six period degree two cocycle stabilizer alternating form lattice descent Smith elementary divisors minimum entropy',
 'finite alternating discriminant pairing isotropic subgroup integral torus polarization object dimension full metric',
 'covariant puncture profile retained choices anisotropic pullback entropy optimum geometric deck carry'
]
freeze=dict(schema='Theory377DegreeTwoBeforeSearchFreeze-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question=pin('campaign-code/theory377/root/degree-two-question-freeze-v1.json'),configuration=pin('theory376-search-current-v1.json'),blind=pin('campaign-code/theory377/blind/seal-v1.json'),queries=queries,constructor_started=False,automatic_promotions=0)
(P/'degree-two-before-search-freeze-v1.json').open('x').write(json.dumps(freeze,indent=2)+'\n')
api=runpy.run_path(str(R/'apoly/reviewed_frontier_search.py')); owner=api['ReviewedFrontier'](json.loads((R/'theory376-search-current-v1.json').read_bytes()),root=R)
try:
 before=owner.info(); assert before['records']==506
 rows=[owner.query(q,limit=4) for q in queries]
 assert owner.info()==before
 (P/'degree-two-before-search-v1.json').open('x').write(json.dumps(dict(freeze=pin('campaign-code/theory377/root/degree-two-before-search-freeze-v1.json'),results=rows,library_records=506,automatic_promotions=0,native_execution=False),indent=2)+'\n')
 print(json.dumps([dict(query=r['query'],ids=[m['id'] for m in r['matches']]) for r in rows]))
finally:owner.close()

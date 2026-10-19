"""Activate only exact independently reviewed immutable current files."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3];P='campaign-code/theory438/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
r=json.loads((R/P/'review-runtime/public-review-v2.json').read_bytes());assert r['status'].startswith('PASS')
# Actual reviewed hashes must occur in the independent final receipt.
for p in ['theory438-search-current-v2.json','theory438-search-manual-v2.md']:
 assert pin(p)['sha256'] in json.dumps(r)
for alias,target in [('search-current.json','theory438-search-current-v2.json'),('search-manual.md','theory438-search-manual-v2.md')]:
 b=(R/target).read_bytes();tmp=R/(alias+'.theory438.tmp');tmp.write_bytes(b);tmp.replace(R/alias)
v=dict(schema='Theory438SearchActivation-v1',adjudicated_by='root',status='ACTIVATED-SCOPED',configuration=pin('theory438-search-current-v2.json'),manual=pin('theory438-search-manual-v2.md'),public_review=pin(P+'review-runtime/public-review-v2.json'),mathematical_review=pin(P+'publication/root-selection-review-v1.json'),native_execution='Versioned live-policy migration; actual cfgv1 dispatch preserved under reviewed cfgv2 metadata/routing bindings.',automatic_promotions=0)
f=R/P/'root/search-activation-v1.json';b=(json.dumps(v,indent=2)+'\n').encode();assert not f.exists() or f.read_bytes()==b;f.write_bytes(b)
print('Activated final438 v2 aliases')

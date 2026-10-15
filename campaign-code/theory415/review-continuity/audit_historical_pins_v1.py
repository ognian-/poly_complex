"""Identify stale pre-seal observations; never excuse a current operative mismatch."""
from pathlib import Path
from hashlib import sha256
import gzip,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;P=str(O.relative_to(R))+'/'
pc={}; rows=[]
def pin(p):
 if p not in pc:
  b=(R/p).read_bytes();pc[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return pc[p]
def walk(x,origin,q):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   old={k:x[k]for k in ('path','bytes','sha256')};actual=pin(old['path'])
   if old!=actual:
    assert origin==P+'opening-semantic-input-audit-v1.json'and old['path'].startswith('campaign-code/theory415/runtime/'),(origin,q,old,actual)
    rows.append(dict(observation_manifest=pin(origin),json_pointer=q,historical_declared_pin=old,current_sealed_pin=actual,historical_source_body_available=False,current_evidence_authority='Final runtime seal and current consumer manifests; draft hash observation has no independent proof/execution authority.'))
  for k,v in x.items():walk(v,origin,q+'/'+k.replace('~','~0').replace('/','~1'))
 elif isinstance(x,list):
  for i,v in enumerate(x):walk(v,origin,q+'/'+str(i))
for p in sorted(O.glob('*.json*')):
 if p.name.startswith('historical-preseal-pin-qualification'):continue
 b=p.read_bytes();walk(json.loads(gzip.decompress(b)if p.name.endswith('.gz')else b),str(p.relative_to(R)),'')
assert rows
j=dict(schema='Theory415HistoricalPresealObservationQualification-v1',status='EXACT-HISTORICAL-OBSERVATIONS-QUALIFIED',rows=rows,current_runtime_seal=pin('campaign-code/theory415/runtime/seal-v1.json'),current_input_audit=pin(P+'opening-semantic-input-audit-v2.json'),scope='Only named draft pin observations in the early input inventory are historical. All current output, selected, consumer and seal pins remain exact and mandatory.',historical_observation_manifest_preserved=True,historical_body_not_reconstructed_or_claimed=True,operative_current_pin_exceptions=0,independent_execution_credit=0,automatic_promotions=0)
p=O/'historical-preseal-pin-qualification-v1.json';b=(json.dumps(j,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print(json.dumps({'mismatches':len(rows),'paths':[r['historical_declared_pin']['path']for r in rows],'qualification':pin(str(p.relative_to(R)))},indent=2))

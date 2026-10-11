"""Shape normalization only: candidates remain unadjudicated."""
from pathlib import Path
import json,hashlib,copy
R=Path(__file__).resolve().parents[3]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
for lane in ['geometry','integral-history','analytic','root']:
 p='campaign-code/theory377/'+lane+('/candidate-records-v2.json' if lane=='geometry' else '/candidate-records-v1.json');x=json.loads((R/p).read_bytes());rows=x if isinstance(x,list) else x['records'];out=[]
 for r in rows:
  r=copy.deepcopy(r);r['original_advisory_record_kind']=r.get('record_kind');r['record_kind']='pending-question' if r.get('record_kind')=='pending-question' else 'scoped-result';r['advisory_authority_class']=r.get('authority_class',r.get('authority'));out.append(r)
 target=R/('campaign-code/theory377/root/normalized-'+lane+'-candidates-v1.json');raw=(json.dumps(dict(records=out,source=pin(p),root_adjudicated=False,automatic_promotions=0),sort_keys=True,indent=2)+'\n').encode()
 if target.exists():assert target.read_bytes()==raw
 else:target.write_bytes(raw)
print('Normalized advisory shapes; no admission')

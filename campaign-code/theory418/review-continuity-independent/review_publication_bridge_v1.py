from pathlib import Path
from hashlib import sha256
import copy,gzip,json,sys
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
H=R/'campaign-code/theory418/publication-engineering/proposed-helpers/publication-prep'
sys.path.insert(0,str(H))
import trajectory_schema_v1 as bridge
import native_receipt_projection_v1 as native
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
t=read('campaign-code/theory418/trajectory/evaluation-v1.json');result=bridge.validate(t,read,pin)
checks=[]
def reject(name,fn):
 try:fn()
 except (ValueError,AssertionError,KeyError,TypeError) as e:checks.append(dict(name=name,rejected=True,reason=str(e)));return
 raise AssertionError(name+' was accepted')
reject('zero-addition campaign cannot import prior native component',lambda:native.validate_component_probe_receipts({},read,pin,{}))
reject('absolute metadata path',lambda:bridge.canonical_path(str(R/'campaign-code/theory418/trajectory/evaluation-v1.json')))
reject('unreviewed internal dot-dot spelling',lambda:bridge.canonical_path('campaign-code/theory418/geometry/../trajectory/evaluation-v1.json'))
changed=copy.deepcopy(t);changed['policy_results']['typed-forward']['outcomes'][0]['output_digest']='f'*64
reject('changed raw output digest despite normalized paths',lambda:bridge.validate(changed,read,pin))
changed=copy.deepcopy(t);changed['policy_results']['typed-forward']['outcomes'][0]['checker_calls']=0
reject('declared callback removed while actual trace remains',lambda:bridge.validate(changed,read,pin))
out=dict(schema='Theory418IndependentPublicationBridgeReview-v1',status='PASS-ADVISORY',automatic_promotions=0,positive=result,independent_hostiles=checks,implementations=[pin(str((H/p).relative_to(R))) for p in ['trajectory_schema_v1.py','native_receipt_projection_v1.py','publication_evidence_v2.py']],scope='Review of proposed418 metadata/path/schema bridge and zero-new-native boundary. This is not public admission or a replacement for exact final publication validation.',substantive_research_effort_credit=0)
(D/'publication-bridge-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'positive':result,'hostiles':len(checks)}))

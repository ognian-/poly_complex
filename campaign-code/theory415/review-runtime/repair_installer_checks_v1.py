"""Actual installer previews in a disposable isolated authority fixture."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,shutil,subprocess
R=Path.cwd();O=Path(__file__).resolve().parent;F=O/'isolated-installer-v1'
D='campaign-code/theory415/publication-engineering/native-extension/followup'
assert not F.exists();F.mkdir()
def put(p,v):
 t=F/p;t.parent.mkdir(parents=True,exist_ok=True);t.write_text(json.dumps(v,indent=2)+'\n');return pin(p)
def pin(p):
 b=(F/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def copy(p):
 t=F/p;t.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/p,t)
rows=[]
try:
 for p in [D+'/install_reviewed_policy_v1.py',D+'/policy-installation-proposal-v1.json'] :copy(p)
 proposal=json.loads((F/(D+'/policy-installation-proposal-v1.json')).read_bytes())
 for p in [proposal['previous_installed_path_proposal'],proposal['sealed_predecessor_policy']]+[r['source']for r in proposal['copy_exact_bytes']]:copy(p['path']);assert pin(p['path'])==p
 rp='campaign-code/theory415/review-runtime/advisory-review-v1.json'
 review=dict(status='PASS-ADVISORY',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,reviewed_policy_repair_proposal=pin(D+'/policy-installation-proposal-v1.json'),fixture_only=True)
 ap='campaign-code/theory415/root/native-policy-repair-admission-v1.json'
 admission=dict(schema='Theory415NativePolicyRepairAdmission-v1',status='ADMITTED-NATIVE-POLICY-REPAIR',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,native_mathematical_admission_performed=False,proposal=review['reviewed_policy_repair_proposal'],independent_review=put(rp,review),fixture_only=True)
 def case(label,ad=None,rv=None,expect=0):
  a=deepcopy(admission if ad is None else ad)
  a['independent_review']=put(rp,review if rv is None else rv);put(ap,a)
  q=subprocess.run(['/usr/bin/python3.14','-B',D+'/install_reviewed_policy_v1.py','--adoption',ap],cwd=F,text=True,capture_output=True,timeout=30)
  rows.append(dict(case=label,returncode=q.returncode,stdout=q.stdout,stderr=q.stderr))
  assert (q.returncode==0)==(expect==0),(label,q.returncode,q.stdout,q.stderr)
 case('valid-preview')
 for label,key,value in [('candidate','status','CANDIDATE'),('no-root','root_adjudicated',False),('wrong-owner','adjudicated_by','reviewer'),('admission-boolean-zero','automatic_promotions',False),('claims-mathematical-admission','native_mathematical_admission_performed',True)]:
  x=deepcopy(admission);x[key]=value;case(label,ad=x,expect=1)
 for label,key,value in [('nonindependent-review','independent_of_primary',False),('root-admitted-review','root_adjudicated',True),('failing-review','status','PENDING'),('wrong-repair-binding','reviewed_policy_repair_proposal',proposal['sealed_predecessor_policy'])]:
  x=deepcopy(review);x[key]=value;case(label,rv=x,expect=1)
 # This narrow existing-schema weakness does not affect the actual reviewed
 # receipt, which has genuine integer zero. Do not claim generic strictness.
 x=deepcopy(review);x['automatic_promotions']=False;case('review-boolean-zero-accepted-scope-limit',rv=x)
 p=F/'apoly/policy_bound_search_415.py';p.parent.mkdir(exist_ok=True);p.write_text('not the reviewed policy\n')
 case('different-existing-target',expect=1)
 assert not(F/'apoly/current_atlas_search_415.py').exists()
 out=dict(schema='Theory415IndependentRepairInstallerReview-v1',status='PASS-WITH-EXACT-RECEIPT-CONDITION',cases=rows,installer_preview_only=True,root_live_admission=False,
 conditions=['Actual independent review must contain genuine integer automatic_promotions=0, verified directly by root and the original strict publication adapter. The repair installer alone tests equality with zero and accepts False; no generic strict JSON-type rejection is claimed for that one field.'],automatic_promotions=0)
 (O/'repair-installer-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps(dict(status=out['status'],cases=len(rows))))
finally:shutil.rmtree(F)

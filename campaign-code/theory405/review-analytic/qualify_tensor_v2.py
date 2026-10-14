"""Append the operative adapter revision without rewriting prior review seals."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib
D=Path(__file__).parent;M=Path('campaign-code/theory405/root/marking')
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def cp(x):
 p=pin(x['path']);assert p['bytes']==x['bytes']and p['sha256']==x['sha256']
def write(n,x):
 p=D/n;assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
c=read(M/'tensor-service-candidate-v2.json')
for x in [c['entrypoint'],c['proof'],c['tests']]+c['dependencies']:cp(x)
cases=[]
for r in read(M/'tensor-service-validation-v2.json')['cases']:
 cp(r['input']);cp(r['output']);o=read(r['output']['path'])
 if o['status']=='checked':
  residual=o['original_tensor_class_residual'];assert len(residual)==16 and all(len(x)==4 for x in residual)
  assert all(Q(v)==0 for row in residual for v in row)
  old=read(M/f"tensor-{r['case']}-output-v1.json")
  assert o['signed_ideal_cycles']==old['signed_ideal_cycles'] and o['geometric_endomorphism']==old['geometric_endomorphism']
 cases.append(dict(case=r['case'],status=o['status'],pins_verified=True,explicit_original_residual_verified=o['status']=='checked'))
write('tensor-adapter-review-v2.json',dict(schema='Theory405RestrictedOriginalTensorReview-v2',automatic_promotions=0,status='ADVISORY-ACCEPT',
 previous=pin(D/'tensor-adapter-review-v1.json'),operative_implementation=c['entrypoint'],operative_candidate=pin(M/'tensor-service-candidate-v2.json'),
 revision_review='The v2 code reconstructs B from actual backend a,b using Ct S(aI+bSigma)^t, rejects nonzero original residual and returns all64 residual entries. This is the independently verified inverse formula. Pinned dependency bytes remain identical.',
 controls=cases,substantive_rejections=0,native_composable=False,full_original134_adapter=False,authority='Written and exact computational review, not Lean or new source theorem.'))
q=read(D/'reviewed-qualifications-v1.json');q['schema']='Theory405IndependentReviewedQualifications-v2';q['previous']=pin(D/'reviewed-qualifications-v1.json')
r=q['qualifications'][-1];r['record_source']=pin(M/'proposed-records-v3.json');r['service']=pin(M/'service-candidate-v2.json');r['restricted_tensor_service']=pin(M/'tensor-service-candidate-v2.json');r['restricted_tensor_admission']=pin(D/'tensor-adapter-review-v2.json')
r['disposition']='ADVISORY-ACCEPT-ACTUAL-ORIGINAL-PROJECTOR-C-AND-RESTRICTED-IDEALS'
r['independently_reconstructed']+=['Original64 tensor-to-Hodge endomorphism and inverse residual','Sigma equivariance of original C','Restricted original input to unchanged signed ideal backend']
write('reviewed-qualifications-v2.json',q)
write('advisory-packet-v3.json',dict(schema='Theory405SkepticalMarkingAnalyticAdvisory-v3',automatic_promotions=0,status='COMPLETE',
 previous=pin(D/'advisory-packet-v2.json'),qualifications=pin(D/'reviewed-qualifications-v2.json'),operative_tensor_review=pin(D/'tensor-adapter-review-v2.json'),
 disposition='Recommend guarded admission of25 analytic records, original-marking projector/C and operative restricted tensor ideal adapterv2; no broad parent or native admission.',
 substantive_rejections=0,low_severity_wording_qualifications=2,source_actions=42,source_consumer_pairs=92,
 unchanged=['Named divisor-to-Pham comparison','Full original134 adapter','Full compact gluing','Family marking','Broader analytic receiver obligations'],
 root_authority_only=True))
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v3.json']
write('seal-v3.json',dict(schema='Theory405SkepticalReviewSeal-v3',automatic_promotions=0,previous=pin(D/'seal-v2.json'),files=files,count=len(files),status='SEALED'))
print(json.dumps(dict(status='PASS',files=len(files),operative_packet=pin(D/'advisory-packet-v3.json'),operative_seal=pin(D/'seal-v3.json'))))

"""Explicit role-owner and independent-review fixtures, no root authority."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,sys
D=Path(__file__).resolve().parent;R=D.parents[3]
sys.path.insert(0,str(R/'campaign-code/theory415/publication-prep'));sys.path.insert(0,str(D/'proposed-publication-prep'))
import publication_evidence_v2 as e
objects={};blobs={}
def put(path,obj):objects[path]=deepcopy(obj);blobs[path]=(json.dumps(obj,sort_keys=True)+'\n').encode();return pin(path)
def pin(path):
 b=blobs[path];return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):return deepcopy(objects[path])
roles={k:put(p.replace('/review-runtime/','/runtime/'),{'fixture_role':k})for k,p in e.ROLES.items()}
mapping_path='campaign-code/theory415/runtime/publication-role-map-v1.json'
mapping=dict(root_adjudicated=False,automatic_promotions=0,roles={k:v for k,v in roles.items()if k!='root_contracts'})
mref=put(mapping_path,mapping)
review_path='campaign-code/theory415/review-runtime/advisory-review-v1.json'
review=dict(status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,independent_of_primary=True,reviewed_publication_role_map=mref)
rref=put(review_path,review)
implementation='campaign-code/theory415/publication-prep/publication_evidence_v2.py';put(implementation,{'fixture_implementation':True})
a=dict(schema='Theory415PublicationEvidenceAdoption-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,arithmetic_or_execution_changed=False,new_mathematical_authority=False,roles=roles,role_owners={k:'root'if k=='root_contracts'else'runtime'for k in roles},runtime_role_map=mref,independent_runtime_review=rref,implementation=pin(implementation))
put(e.ADOPTION,a);assert e.load_adoption(read,pin)==a
controls=[]
def reject(label,adoption,review_obj=review,map_obj=mapping):
 put(mapping_path,map_obj);put(review_path,review_obj);put(e.ADOPTION,adoption)
 try:e.load_adoption(read,pin)
 except (ValueError,KeyError,TypeError,AssertionError):controls.append(label);return
 raise AssertionError('Unexpected acceptance '+label)
for key,value in [('role_owners',{}),('independent_runtime_review',None),('runtime_role_map',None)]:
 changed=deepcopy(a);changed[key]=value;reject(key,changed)
changed=deepcopy(a);changed['role_owners']['native']='root';reject('wrong-role-owner',changed)
changed=deepcopy(a);changed['roles']['native']=put('campaign-code/theory415/runtime/arbitrary-v1.json',{});reject('arbitrary-receipt-stem',changed)
for key,value in [('status','CANDIDATE'),('root_adjudicated',True),('independent_of_primary',False),('automatic_promotions',False),('reviewed_publication_role_map',None)]:
 changed=deepcopy(review);changed[key]=value;newref=put(review_path,changed);ad=deepcopy(a);ad['independent_runtime_review']=newref;reject('independent-'+key,ad,changed)
changed=deepcopy(mapping);changed['roles'].pop('native');m=put(mapping_path,changed);rv=deepcopy(review);rv['reviewed_publication_role_map']=m;r=put(review_path,rv);ad=deepcopy(a);ad.update(runtime_role_map=m,independent_runtime_review=r);reject('dropped-role',ad,rv,changed)
print(json.dumps(dict(schema='Theory415ExplicitRuntimeRoleOwnerChecks-v1',status='PASS-ADVISORY',positive_exact_runtime_role_map=True,independent_review_bound_to_exact_map=True,hostile_controls=controls,fixtures_are_not_root_admission=True,automatic_promotions=0),indent=2,sort_keys=True))

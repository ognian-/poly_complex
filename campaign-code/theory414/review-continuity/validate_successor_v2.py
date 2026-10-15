"""Independent exact-difference validation of substantive runtime successor correction."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;P=str(O.relative_to(R))+'/'
def canon(j):return(json.dumps(j,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def rd(p):
 if isinstance(p,dict):assert pin(p['path'])==p;p=p['path']
 return json.loads((R/p).read_bytes())
old=rd(P+'advisory-packet-v1.json');new=rd(P+'advisory-packet-v2.json');seal=rd(P+'seal-v1.json');base=rd(P+'independent-validation-v1.json');assert base['status']=='PASS'and base['pinned_inputs_stable']
for p in seal['artifacts']+seal['inputs']:assert pin(p['path'])==p,('v1 artifact changed',p['path'])
for k in old:
 if k not in ['schema','successor_test_portfolio','successor_preservation','validation','serialization_audit']:assert new[k]==old[k],k
C=rd(new['root_selected'])['records'];p1=rd(old['successor_test_portfolio']);p2=rd(new['successor_test_portfolio']);assert len(p2['tests'])==89
allowed87={'next_exact_test','current_record_next_exact_test_is_historical_after_current_closure','changed_contract_validation_note'}
for i,(t1,t2,c)in enumerate(zip(p1['tests'],p2['tests'],C)):
 assert t2['ordinal']==c['ordinal']==i+1 and t2['next_exact_test']==c['next_exact_test']
 if i!=86:assert t1==t2
 else:
  for k in set(t1)|set(t2):
   if k not in allowed87:assert t1.get(k)==t2.get(k),k
  assert not t2['current_record_next_exact_test_is_historical_after_current_closure']and t2['changed_contract_validation_note']
for k in p1:
 if k not in ['schema','tests']:assert p1[k]==p2[k],k
pr1=rd(old['successor_preservation']);pr2=rd(new['successor_preservation']);assert pr2['successor_portfolio']==new['successor_test_portfolio']
for k in pr1:
 if k not in ['schema','successor_portfolio']:assert pr1[k]==pr2[k],k
for p in [new['successor_test_portfolio'],new['successor_preservation'],new['validation'],new['serialization_audit'],new['runtime_successor_qualification']]:assert pin(p['path'])==p and p['bytes']<100_000_000
out=dict(schema='Theory414IndependentContinuitySuccessorValidation-v2',status='PASS',full_conservation_validation=pin(P+'independent-validation-v1.json'),unchanged_frozen_v1_seal=pin(P+'seal-v1.json'),operative_advisory=pin(P+'advisory-packet-v2.json'),operative_successor=new['successor_test_portfolio'],all89_operative_next_exact_tests_equal_current_selected=True,only_changed_test_ordinal=87,all_original_binding_source_discovery_consumer_maps_identical=True,completed_inputs=155,pending_bindings=2275,pending_facets=558,current_discovery_groups=767,current_discovery_consumers=4022,source_identities=144,source_consumers=761,successor_opened=False,automatic_promotions=0)
p=O/'independent-validation-v2.json';b=canon(out);assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
files=[f for f in O.iterdir()if f.is_file()and f.name!='seal-v2.json'];assert max(f.stat().st_size for f in files)<100_000_000
s=dict(schema='Theory414ContinuityAdvisorySeal-v2',status='PASS-SEALED-ADVISORY',advisory=pin(P+'advisory-packet-v2.json'),independent_validation=pin(P+'independent-validation-v2.json'),previous_seal=pin(P+'seal-v1.json'),artifacts=[pin(str(f.relative_to(R)))for f in sorted(files)],artifact_count=len(files),max_artifact_bytes=max(f.stat().st_size for f in files),root_adjudicated=False,root_adoption_required=True,whole_binding_closures=12,successor_campaign=415,successor_opened=False,automatic_promotions=0)
p=O/'seal-v2.json';b=canon(s);assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print(json.dumps(dict(status='PASS',advisory=s['advisory'],seal=pin(P+'seal-v2.json'),artifacts=len(files)),indent=2))

#!/usr/bin/env python3
"""Actual root contracts/admission and actual sealed candidate role compatibility.

No public invocation is inferred. Re-pinned hostile objects are memory-only.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,gzip,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
sys.path.insert(0,str(R/D/'publication-prep'))
import publication_evidence_v2 as evidence
import native_admission_v4 as native
import native_receipt_projection_v1 as projection
import campaign_context_v2 as context
reads={};pins={}
def read(p):
 if p not in reads:
  b=(R/p).read_bytes();reads[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return deepcopy(reads[p])
def pin(p):
 if p not in pins:
  b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return deepcopy(pins[p])
def put(p,j):
 assert p.startswith(O);(R/p).write_text(json.dumps(j,sort_keys=True,indent=2)+'\n');return pin(p)
checks=[]
def accept(n,fn):
 v=fn();checks.append(dict(name=n,expectation='accept',passed=True));return v
def reject(n,fn):
 try:fn()
 except(ValueError,AssertionError,KeyError,TypeError)as e:checks.append(dict(name=n,expectation='reject',passed=True,error=str(e)))
 else:raise AssertionError('Hostile accepted: '+n)
rolepath=D+'runtime/publication-role-map-v4.json';roles=read(rolepath)['roles'];rootpath=D+'root/candidate-service-contracts-v1.json';roles['root_contracts']=pin(rootpath)
na=D+'root/native-composition-admission-v1.json'
a=dict(roles=roles,native_composition_admission=pin(na),runtime_role_map=pin(rolepath),independent_runtime_review=pin(D+'review-runtime/advisory-review-v1.json'))
a['role_owners']={k:('root'if k=='root_contracts'else'trajectory'if k in('canonical','evaluation','qualification','scope','model_card')else'runtime')for k in roles}
runtime=read(roles['runtime']['path']);n=read(roles['native']['path'])
cap=accept('actual root-adopted opening support and immutable prefixes',lambda:context.load_capture(R))
accept('actual exact root service contract and four-key417candidate proposal',lambda:evidence.service_contract_bridge(read,pin,a,runtime,roles['root_contracts']))
actual_native=accept('actual root native55dependencies and distinct reviewroles',lambda:native.validate_native(dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=pin(na)),read,pin))
accept('actual full11role paths',lambda:evidence.validate_evidence_roles(a,pin))
accept('actual native bridge with byte-identical opening snapshots and root admission',lambda:evidence.native_bridge(read,pin,a,runtime,n,cap))
traj=accept('actual trajectory role bundle compatible with actual native admission',lambda:evidence.trajectory_publication_view(read,pin,a))
registry=read(runtime['proposed_service_registry']['path']);old=read(cap['checked_service_prefix']['path']);services=read(rootpath)['services']
assert registry['services'][:len(old['services'])]==old['services'] and registry['services'][len(old['services']):]==services
assert len({r['id']for r in registry['services']})==len(registry['services'])==281
checks.append(dict(name='actual276service prefix preserved byte-data-exact and5unique suffixes',expectation='accept',passed=True))
# Every fixture uses exact actual bytes except the named object; ref hashes are
# recalculated to reach semantics rather than merely rejecting stale pins.
def service_mutation(which,fn):
 v={};aa=deepcopy(a);rr=deepcopy(runtime);p={'root':rootpath,'proposal':roles['reviewed_contracts']['path'],'runtime':roles['runtime']['path'],'registry':runtime['proposed_service_registry']['path']}[which]
 j=read(p);fn(j);v[p]=j
 def vp(path):
  if path not in v:return pin(path)
  b=json.dumps(v[path],sort_keys=True).encode();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
 def vr(path):return deepcopy(v[path])if path in v else read(path)
 if which=='registry':
  rr['proposed_service_registry']=vp(p);v[roles['runtime']['path']]=rr
 if which=='runtime':rr=j
 if which in('registry','runtime'):aa['roles']['runtime']=vp(roles['runtime']['path'])
 if which=='proposal':
  aa['roles']['reviewed_contracts']=vp(p);rr['reviewed_contracts']=vp(p);v[roles['runtime']['path']]=rr;aa['roles']['runtime']=vp(roles['runtime']['path'])
  root=read(rootpath);root['selection_input']=vp(p);v[rootpath]=root;aa['roles']['root_contracts']=vp(rootpath)
 if which=='root':aa['roles']['root_contracts']=vp(rootpath)
 return evidence.service_contract_bridge(vr,vp,aa,rr,aa['roles']['root_contracts'])
for which,key,value in [('root','root_adjudicated',False),('root','mathematics_changed',True),('root','selection_input',pin(na)),('root','automatic_promotions',False),('proposal','schema','Theory417CandidateServiceContractProposals-v1'),('proposal','root_adjudicated',True),('proposal','automatic_promotions',False),('proposal','native_admission_performed',True),('runtime','public_admission_performed',True),('runtime','registry_mutated',True),('runtime','admitted_native_ports',False),('runtime','inherited_service_count',False),('runtime','inherited_service_count',275),('runtime','total_services',282),('runtime','new_services',4)]:reject(which+'/'+key,lambda w=which,k=key,v=value:service_mutation(w,lambda j:j.__setitem__(k,v)))
reject('actual root adopted services changed',lambda:service_mutation('root',lambda j:j['services'][0].__setitem__('name','forged')))
reject('candidate registry suffix changed',lambda:service_mutation('registry',lambda j:j['services'][-1].__setitem__('name','forged')))
reject('candidate registry suffix removed',lambda:service_mutation('registry',lambda j:j['services'].pop()))
# Empty native admission cannot be inferred from candidate metadata.
reject('actual native admission hidden by zero native declaration',lambda:native.validate_native(dict(new_native_rules=0,new_native_interfaces=0,native_composition_admission=pin(na)),read,pin))
r=dict(schema='Theory417IndependentActualAdoptionReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,actual_root_support=pin(D+'root/publication-support-v1.json'),actual_root_services=pin(rootpath),actual_root_native_admission=pin(na),actual_runtime_role_map=pin(rolepath),candidate_runtime=roles['runtime'],candidate_service_proposal=roles['reviewed_contracts'],checks=checks,positive_checks=sum(c['expectation']=='accept'for c in checks),hostile_checks=sum(c['expectation']=='reject'for c in checks),native_dependencies=len(actual_native['dependencies']),candidate_services=281,inherited_service_prefix=276,new_services=5,native_counts=evidence.expected_native_counts(a,read,pin,cap),trajectory_summary=traj[2],helpers=[pin(D+'publication-prep/'+p)for p in('publication_evidence_v2.py','native_admission_v4.py','native_receipt_projection_v1.py','campaign_context_v1.py','campaign_context_v2.py','trajectory_schema_v1.py')],audit_program=pin(O+'audit_actual_adoptions_v1.py'),candidate_flags_preserved=True,actual_public_invocation_verified=False,legacy_candidate_metadata_semantics='The sealed runtime public_admission_performed=false, admitted_native_ports=0 and contract root_admission_pending=true describe their captured candidate stage. Separate actual root admission is present; public execution requires its own exact receipts.',remaining=['Actual public native/source changed-valid and hostile invocation','Actual final atlas/grammar/registry/config/manual and exact service prefix','Literal binding closure and actual successor/official checks'],substantive_research_effort=0,protected_paper_to_execution_effort=0)
put(O+'actual-adoption-review-v1.json',r)
print(json.dumps({k:r[k]for k in('status','positive_checks','hostile_checks','native_dependencies','native_counts','trajectory_summary')}))

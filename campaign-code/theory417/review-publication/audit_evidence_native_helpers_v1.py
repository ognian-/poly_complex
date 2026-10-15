#!/usr/bin/env python3
"""Actual sealed candidate evidence, explicit in-memory root-admission fixtures.

No fixture exists in the root namespace on disk; acceptance tests cannot admit
native composition or services. This tests serializer and authority boundaries.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,gzip,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
sys.path.insert(0,str(R/D/'publication-prep'))
import native_admission_v4 as native
import publication_evidence_v2 as evidence
import native_receipt_projection_v1 as projection

def raw(p):return(R/p).read_bytes()
def read(p):
 b=raw(p);return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=raw(p);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def enc(j):return json.dumps(j,sort_keys=True).encode()
def put(p,j):
 assert p.startswith(O);(R/p).write_text(json.dumps(j,sort_keys=True,indent=2)+'\n');return pin(p)
checks=[]
def accept(n,fn):
 v=fn();checks.append(dict(name=n,expectation='accept',passed=True));return v
def reject(n,fn):
 try:fn()
 except(ValueError,AssertionError,KeyError,TypeError)as e:checks.append(dict(name=n,expectation='reject',passed=True,error=str(e)))
 else:raise AssertionError('Hostile accepted: '+n)
rolemap=read(D+'runtime/publication-role-map-v4.json');n=read(rolemap['roles']['native']['path']);nr=read(n['native_component_self_review']['path'])

def fixture():
 blobs={native.ENTRYPOINT:b'EXPLICIT NONEXECUTED PUBLIC ROUTER FIXTURE',native.POLICY:b'EXPLICIT NONEXECUTED POLICY FIXTURE',native.IMPLEMENTATION:raw(native.CANDIDATE_IMPLEMENTATION)}
 virtual={}
 def vp(p):
  if p in virtual:b=enc(virtual[p])
  elif p in blobs:b=blobs[p]
  else:return pin(p)
  return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 def vr(p):return deepcopy(virtual[p])if p in virtual else read(p)
 rootcontract=D+'root/candidate-service-contracts-v1.json';virtual[rootcontract]={'fixture':True}
 roles=deepcopy(rolemap['roles']);roles['root_contracts']=vp(rootcontract)
 owners={k:('root'if k=='root_contracts'else'trajectory'if k in('canonical','evaluation','qualification','scope','model_card')else'runtime')for k in roles}
 adoption=dict(roles=roles,role_owners=owners,runtime_role_map=pin(D+'runtime/publication-role-map-v4.json'),independent_runtime_review=pin(D+'review-runtime/advisory-review-v1.json'))
 dependencies=set(native.REQUIRED_DEPENDENCIES)
 for case in nr['cases']:dependencies.update(read(case['execution']['path'])['plan']['source_pins'])
 dependencies.update(read(n['private_router_execution']['path'])['envelope']['plan']['source_pins'])
 reviewrefs=[pin(D+'review-marking/advisory-packet-v1.json'),pin(D+'review-runtime/advisory-review-v1.json')]
 rr=O+'in-memory-public-router-review-v1.json';virtual[rr]=dict(fixture=True,public_execution_performed=False);reviewrefs.append(vp(rr))
 admission=dict(schema='Theory417NativeCompositionAdmission-v1',status='ADMITTED-NATIVE-COMPOSITION',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,component=native.COMPONENT,entrypoint=native.ENTRYPOINT,component_entrypoint=native.IMPLEMENTATION,rules=[r[0]for r in native.RULE_BINDINGS],interfaces=[native.INTERFACE],raw_types=native.RAWS,engine_contract_digest=native.ENGINE_CONTRACT,dependencies=[vp(p)for p in sorted(dependencies)],evidence=reviewrefs,mathematical_review=reviewrefs[0],runtime_review=reviewrefs[1],public_router_review=reviewrefs[2])
 ap=D+'root/native-composition-admission-v1.json';virtual[ap]=admission
 adoption['native_composition_admission']=vp(ap)
 contract=dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=vp(ap))
 return blobs,virtual,vp,vr,adoption,admission,contract
blobs,virtual,vp,vr,adoption,admission,contract=fixture()
accept('all11 actual role owners with explicit root-contract fixture',lambda:evidence.validate_evidence_roles(adoption,vp))
accept('actual independent runtime map and supplemental native contracts',lambda:evidence.validate_independent_runtime_role_map(adoption,vr,vp))
accept('in-memory native admission with actual candidate source/dependency evidence',lambda:native.validate_native(contract,vr,vp))
probes=accept('actual12candidate receipts and router cost projection under explicit admission fixture',lambda:projection.validate_component_probe_receipts(n,vr,vp,adoption))
declarations=accept('exact native declaration2rule/1interface serialization',lambda:native.native_declarations(contract,admission))
assert [len(x)for x in declarations]==[2,1]
base=read('theory416-search-current-v1.json');counts=accept('actual inherited Source/Euler/415/416 aggregate',lambda:native.native_counts_from_config(base,vr,vp))
assert(counts['native_rules'],counts['native_interfaces'],counts['current_entrypoint_rule_union'],counts['current_entrypoint_interface_union'])==(427,439,434,442)
capture=dict(counts,current_entrypoint=base['entrypoint'])
cfg=accept('explicit in-memory serialization preserves exact inherited extensions',lambda:native.install_configuration(deepcopy(base),contract,admission,capture,vr,vp))
assert native.native_counts_from_config(cfg,vr,vp)['current_entrypoint_rule_union']==436

def mutate_roles(fn):
 j=deepcopy(adoption);fn(j);return evidence.validate_evidence_roles(j,vp)
for name,fn in [('missing native contract role',lambda j:j['roles'].pop('native_contracts')),('extra arbitrary role',lambda j:j['roles'].__setitem__('extra',j['roles']['native'])),('root role candidate owner',lambda j:j['role_owners'].__setitem__('root_contracts','runtime')),('native role trajectory owner',lambda j:j['role_owners'].__setitem__('native','trajectory')),('role stale hash',lambda j:j['roles']['native'].__setitem__('sha256','0'*64)),('detached role alias path',lambda j:j['roles']['native'].__setitem__('path',D+'runtime/../runtime/native-api-review-v1.json'))]:reject(name,lambda fn=fn:mutate_roles(fn))

def admission_change(fn=None,cfn=None,bfn=None):
 blobs,virt,vp2,vr2,ad,am,co=fixture()
 if fn:fn(am)
 if bfn:bfn(blobs)
 co['native_composition_admission']=vp2(co['native_composition_admission']['path'])
 if cfn:cfn(co)
 return native.validate_native(co,vr2,vp2)
for key,value in [('root_adjudicated',False),('adjudicated_by','runtime'),('automatic_promotions',False),('component','RecorderContinuation114_416'),('entrypoint','apoly/current_atlas_search_416.py'),('component_entrypoint',native.CANDIDATE_IMPLEMENTATION),('engine_contract_digest','0'*64),('rules',[]),('raw_types',[]),('interfaces',[])]:reject('native/'+key,lambda k=key,v=value:admission_change(lambda j:j.__setitem__(k,v)))
reject('missing native dependency',lambda:admission_change(lambda j:j['dependencies'].pop()))
reject('duplicate native dependency',lambda:admission_change(lambda j:j['dependencies'].append(j['dependencies'][0])))
reject('runtime role reused as independent math',lambda:admission_change(lambda j:j.__setitem__('mathematical_review',j['runtime_review'])))
reject('public review missing from evidence',lambda:admission_change(lambda j:j['evidence'].pop()))
reject('new native counts Boolean',lambda:admission_change(cfn=lambda j:j.__setitem__('new_native_rules',True)))
reject('native2/1 hidden under zero declaration',lambda:admission_change(cfn=lambda j:j.update(new_native_rules=0,new_native_interfaces=0)))
reject('root code differs from exact candidate',lambda:admission_change(bfn=lambda b:b.__setitem__(native.IMPLEMENTATION,b[native.IMPLEMENTATION]+b'changed')))

def config_mutation(fn):
 j=deepcopy(cfg);fn(j);return native.installed_configuration_counts(j,contract,admission,capture,vr,vp)
for name,fn in [('Source count changed',lambda j:j['runtime_revision'].__setitem__('native_rules',428)),('inherited component metadata changed',lambda j:j['native_recorder_continuation_extension'].__setitem__('current_entrypoint_rule_union',999)),('current aggregate wrong',lambda j:j[native.CONFIG_KEY].__setitem__('current_entrypoint_rule_union',435)),('native current owner replaced Source',lambda j:j[native.CONFIG_KEY].__setitem__('replaces_source_owner',True)),('cross-component cast introduced',lambda j:j[native.CONFIG_KEY].__setitem__('cross_component_casts',1)),('Boolean new count',lambda j:j[native.CONFIG_KEY].__setitem__('new_native_interfaces',True)),('unreviewed extra native extension',lambda j:j.__setitem__('native_fake_extension',{}))]:reject(name,lambda fn=fn:config_mutation(fn))
cap=read(D+'publication-engineering/opening-capture-advisory-v1.json')
accept('actual frozen configuration content equivalent with distinct exact paths',lambda:evidence.same_frozen_content(n['frozen_configuration'],cap['current_search'],pin,'configuration'))
reject('frozen manual cannot substitute configuration',lambda:evidence.same_frozen_content(n['frozen_manual'],cap['current_search'],pin,'configuration'))
r=dict(schema='Theory417IndependentEvidenceNativeHelperReview-v1',status='PASS-ADVISORY-WITH-EXPLICIT-FIXTURES',automatic_promotions=0,root_adjudicated=False,actual_root_admission=False,actual_public_execution=False,fixture_kind=__doc__,checks=checks,positive_checks=sum(c['expectation']=='accept'for c in checks),hostile_checks=sum(c['expectation']=='reject'for c in checks),actual_private_receipt_summary=probes,actual_runtime_role_map=pin(D+'runtime/publication-role-map-v4.json'),independent_runtime_review=pin(D+'review-runtime/advisory-review-v1.json'),actual_inherited_counts={k:counts[k]for k in('native_rules','native_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')},helpers=[pin(D+'publication-prep/'+p)for p in('native_admission_v4.py','native_receipt_projection_v1.py','publication_evidence_v2.py')],audit_program=pin(O+'audit_evidence_native_helpers_v1.py'),pending=['Actual root admission and adopted public wrappers','Actual public dry runs/native invocation including changed and hostile receivers','Actual serialized checked-service276prefix/281total and native436/443 records'],substantive_research_effort=0,protected_paper_to_execution_effort=0)
put(O+'evidence-native-helper-review-v1.json',r)
print(json.dumps({k:r[k]for k in('status','positive_checks','hostile_checks','actual_private_receipt_summary')}))

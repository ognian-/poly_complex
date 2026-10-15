"""Fresh independent runtime/publication schema bridge review, no adoption or writes outside review."""
from pathlib import Path
from hashlib import sha256
import json,sys,copy,ast,gzip
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;E=R/'campaign-code/theory420/publication-engineering';S=E/'proposed-helpers-v2';sys.path[:0]=[str(S/'publication-prep'),str(S/'publication-engineering')]
def pin(p):
 p=str(p);b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
from trajectory_schema_v1 import validate
from publication_evidence_v2 import validate_evidence_roles,validate_independent_runtime_role_map,runtime_publication_view,native_publication_view,service_contract_bridge
from native_admission_v5 import native_counts_from_config,validate_native,installed_configuration_counts
checks=[]
def ok(label,value=True):assert value,label;checks.append(dict(check=label,result='PASS'))
def reject(label,fn):
 try:fn()
 except(ValueError,KeyError,AssertionError,TypeError):ok(label)
 else:raise AssertionError('Hostile accepted: '+label)
m=read('campaign-code/theory420/publication-engineering/publication-helper-stage-map-v3.json');ok('37 frozen helper pins',len(m['files'])==37 and all(pin(f['staged']['path'])==f['staged']for f in m['files']))
for f in m['files']:ast.parse((R/f['staged']['path']).read_text())
ok('all staged Python parses')
t=read('campaign-code/theory420/trajectory/evaluation-v1.json');observed=validate(t,read,pin);ok('actual raw trajectory recomputation',observed['actual_policy_checker_calls']==13 and observed['canonical_trajectory_states']==5 and observed['symbolic_trajectory_traces']==10 and observed['operational_equal_family_ESS']==4 and observed['training_ESS']==0)
for label,mut in [
 ('primitive recorder budget tampering',lambda x:x['equal_primitive_budget_vector'].update(recorder_microsteps=425761)),
 ('primitive validation budget tampering',lambda x:x['equal_primitive_budget_vector'].update(checkpoint_validation_source_steps=4)),
 ('reported recorder work tampering',lambda x:x['recorder_work'][0].update(recorder_microsteps=0)),
 ('reported checkpoint work tampering',lambda x:x['recorder_work'][1].update(checkpoint_validation_source_steps=4)),
 ('family sample inflation',lambda x:x.update(effective_sample_size_equal_family_weight=10)),
 ('training promotion',lambda x:x.update(training_effective_sample_size=1)),
 ('call count mutation',lambda x:x['metrics'][0].update(total_checker_calls=7)),
 ('spurious readiness',lambda x:x.update(readiness='OPEN: sufficient data'))]:
 x=copy.deepcopy(t);mut(x);reject(label,lambda x=x:validate(x,read,pin))
role=read('campaign-code/theory420/runtime/publication-role-map-v1.json');rootpath='campaign-code/theory420/root/candidate-service-contracts-v1.json';proposal=read(role['roles']['reviewed_contracts']['path']);root=dict(proposal,root_adjudicated=True,root_admission_pending=True,mathematics_changed=False,selection_input=role['roles']['reviewed_contracts']);rb=(json.dumps(root,sort_keys=True)+'\n').encode();rp=dict(path=rootpath,bytes=len(rb),sha256=sha256(rb).hexdigest())
vr=lambda p:root if p==rootpath else read(p);vp=lambda p:rp if p==rootpath else pin(p)
adopt=dict(roles=dict(role['roles'],root_contracts=rp),role_owners={k:v['path'].split('/')[2]for k,v in dict(role['roles'],root_contracts=rp).items()},runtime_role_map=pin('campaign-code/theory420/runtime/publication-role-map-v1.json'),independent_runtime_review=pin('campaign-code/theory420/review-runtime/advisory-review-v1.json'))
validate_evidence_roles(adopt,vp);validate_independent_runtime_role_map(adopt,vr,vp);ok('nine raw roles plus explicit root contract fixture')
for label,mut in [('extra fabricated role',lambda x:x['roles'].update(native=rp)),('wrong role owner',lambda x:x['role_owners'].update(runtime='root')),('changed role pin',lambda x:x['roles']['evaluation'].update(bytes=0))]:
 x=copy.deepcopy(adopt);mut(x);reject(label,lambda x=x:validate_evidence_roles(x,vp))
x=copy.deepcopy(adopt);x['independent_runtime_review']=pin('campaign-code/theory420/runtime/advisory-v1.json');reject('author advisory cannot stand in for independent review',lambda:validate_independent_runtime_role_map(x,vr,vp))
runtime=runtime_publication_view(vr,vp,adopt);ok('explicit runtime view without new execution',runtime['view_is_execution_receipt']is False and runtime['total_services']==293 and runtime['new_services']==4)
service_contract_bridge(vr,vp,adopt,runtime,rp);ok('exact four service contract bridge')
x=copy.deepcopy(runtime);x['total_services']=999;reject('changed runtime derived view',lambda:service_contract_bridge(vr,vp,adopt,x,rp))
cfg=read('theory419-search-current-v1.json');counts=native_counts_from_config(cfg,read,pin);capture=dict(counts,native_rules=427,native_interfaces=439,current_entrypoint=cfg['entrypoint'],current_search=pin('theory419-search-current-v1.json'),current_manual=pin('theory419-search-manual-v1.md'))
native=native_publication_view(vr,vp,adopt,capture);ok('native counts derived without replay',native['view_is_execution_receipt']is False and native['old_native_engine_replayed']is False and native['current_entrypoint_rule_union']==436 and native['current_entrypoint_interface_union']==443 and native['new_native_rules']==native['new_native_interfaces']==0)
validate_native(dict(new_native_rules=0,new_native_interfaces=0),read,pin);ok('no native admission key for zero additions')
reject('null admission is not absent',lambda:validate_native(dict(new_native_rules=0,new_native_interfaces=0,native_composition_admission=None),read,pin))
x=copy.deepcopy(cfg);x['entrypoint']='apoly/current_atlas_search_420.py';reject('fabricated420 native frontend',lambda:installed_configuration_counts(x,dict(new_native_rules=0,new_native_interfaces=0),None,capture,read,pin))
out=dict(schema='Theory420IndependentPublicationSchemaReview-v1',status='PASS-ADVISORY',independent_of_primary=True,root_adjudicated=False,automatic_promotions=0,stage_map=pin('campaign-code/theory420/publication-engineering/publication-helper-stage-map-v3.json'),checks=checks,raw_runtime_role_map=pin('campaign-code/theory420/runtime/publication-role-map-v1.json'),raw_trajectory=pin('campaign-code/theory420/trajectory/evaluation-v1.json'),resolved_review_finding='Primitive budget and per-branch reported-work consistency were absent in an intermediate draft. Final37-filev3 stage now rejects both and preserves prior stages by exact pins.',authority='Independent schema/boundary validation only. Virtual root contract fixture is explicitly non-authoritative; no public activation or root adoption performed.',limits=['Actual publication preview/apply and post-activation public calls remain root responsibilities.','The current four contracts remain separately callable and native=false.','No shared result-cache, atomic multi-file snapshot, learned or RL authority added.'])
(D/'publication-schema-review-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status=out['status'],checks=len(checks))))

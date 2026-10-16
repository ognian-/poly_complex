"""Bounded421 changed-interface tests; no public or root execution inferred."""
from pathlib import Path
from hashlib import sha256
import json,gzip,sys,copy,ast
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent;S=E/'proposed-helpers-v2';sys.path[:0]=[str(S/'publication-prep'),str(S/'publication-engineering')]
from native_admission_v5 import validate_native,native_counts_from_config,installed_configuration_counts
from trajectory_schema_v1 import validate as trajectory
from campaign_authorization_v1 import validate_batch_authorization

def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def rejects(fn):
 try:fn()
 except(ValueError,KeyError,AssertionError):return True
 raise AssertionError('Hostile accepted')
results={}
files=list(S.rglob('*.py'));assert len(files)==37
for p in files:ast.parse(p.read_text())
results['all37_helpers_parse']=True
for p in ['native_admission_history_415_v1.py','native_admission_history_416_v1.py','native_admission_history_417_v1.py']:assert(S/'publication-prep'/p).read_bytes()==(R/'campaign-code/theory420/publication-prep'/p).read_bytes()
assert(S/'publication-engineering/compact_ledger_events_v1.py').read_bytes()==(R/'campaign-code/theory420/publication-engineering/compact_ledger_events_v1.py').read_bytes();results['native_history_and_lossless_encoder_byte_identical']=True
assert validate_native(dict(new_native_rules=0,new_native_interfaces=0),read,pin)is None
results['zero_native_absent_key_accepted']=True;results['zero_native_null_key_rejected']=rejects(lambda:validate_native(dict(new_native_rules=0,new_native_interfaces=0,native_composition_admission=None),read,pin));results['nonzero_unadmitted_native_rejected']=rejects(lambda:validate_native(dict(new_native_rules=2,new_native_interfaces=1),read,pin))
cfg=read('theory420-search-current-v1.json');counts=native_counts_from_config(cfg,read,pin);assert(counts['current_entrypoint_rule_union'],counts['current_entrypoint_interface_union'])==(436,443)
capture=dict(counts,native_rules=427,native_interfaces=439,current_entrypoint=cfg['entrypoint'],current_search=pin('theory420-search-current-v1.json'),current_manual=pin('theory420-search-manual-v1.md'))
installed_configuration_counts(cfg,dict(new_native_rules=0,new_native_interfaces=0),None,capture,read,pin);results['actual417_frontend_preserved']=True
bad=copy.deepcopy(cfg);bad['entrypoint']='apoly/current_atlas_search_421.py';results['fake421_frontend_rejected']=rejects(lambda:installed_configuration_counts(bad,dict(new_native_rules=0,new_native_interfaces=0),None,capture,read,pin))
b=read('theory421-baseline.json');scope=read('campaign-code/theory421/root/execution-scope-v1.json');validate_batch_authorization(scope,b,b);results['same418_422goal_index4']=True;x=copy.deepcopy(b);x['campaign_index']=3;results['wrong_batch_index_rejected']=rejects(lambda:validate_batch_authorization(scope,x,b))
t=read('campaign-code/theory421/trajectory/evaluation-v1.json');results['actual24episode14call_typed_validation']=trajectory(t,read,pin)
for field,value in [('raw_episodes',23),('training_effective_sample_size',1),('independent_lineages',5),('effective_sample_size_equal_family_weight',24),('equal_budget_per_episode',3)]:
 x=copy.deepcopy(t);x[field]=value;results['reject_'+field]=rejects(lambda x=x:trajectory(x,read,pin))
x=copy.deepcopy(t);x['metrics']['typed-receiver-first']['checker_calls']+=1;results['wrong_actual_checker_count_rejected']=rejects(lambda:trajectory(x,read,pin))
x=copy.deepcopy(t);x['readiness']['RL']=True;results['unadmitted_RL_rejected']=rejects(lambda:trajectory(x,read,pin))
# Root override producer refs are exact; no source packet mutation or auto ID fix.
o=read('campaign-code/theory421/root/current-record-overrides-v1.json')
for row in o['rows']:
 ref=row['original_candidate'];assert ref['manifest']==pin(ref['manifest']['path']);i=int(ref['json_pointer'].split('/')[-1]);c=read(ref['manifest']['path'])['records'][i];assert c['ordinal']==row['ordinal']
results['explicit_root_override_source_refs_valid']=len(o['rows'])
from publication_evidence_v2 import runtime_publication_view,native_publication_view,service_contract_bridge,validate_evidence_roles
roles=read('campaign-code/theory421/runtime/publication-role-map-v1.json')['roles'];proposal=read(roles['reviewed_contracts']['path']);rootpath='campaign-code/theory421/root/candidate-service-contracts-v1.json'
rootcontract=dict(proposal,root_adjudicated=True,root_admission_pending=True,mathematics_changed=False,selection_input=roles['reviewed_contracts']);vraw=(json.dumps(rootcontract,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();rootref=dict(path=rootpath,bytes=len(vraw),sha256=sha256(vraw).hexdigest())
vr=lambda p:rootcontract if p==rootpath else read(p);vp=lambda p:rootref if p==rootpath else pin(p)
adoption=dict(roles=dict(roles,root_contracts=rootref));adoption['role_owners']={k:v['path'].split('/')[2]for k,v in adoption['roles'].items()};validate_evidence_roles(adoption,vp)
runtime=runtime_publication_view(vr,vp,adoption,capture);native=native_publication_view(vr,vp,adoption,capture);service_contract_bridge(vr,vp,adoption,runtime,rootref)
assert runtime['total_services']==298 and runtime['new_services']==5 and runtime['view_is_execution_receipt']is False and native['view_is_execution_receipt']is False
results['actual9raw_roles_5services_50cases_explicit_views']=True
import finish_campaign_v7 as finish
finish.read,finish.pin=vr,vp
public=dict(automatic_promotions=0,inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=436,current_entrypoint_interface_union=443,new_native_rules=0,new_native_interfaces=0,local_PrincipalProduct417_supporting_engine_rules=24,local_PrincipalProduct417_supporting_engine_interfaces=33)
qualified=finish.runtime_with_native_counts(runtime,native,public,capture,adoption);assert qualified['total_services']==298;results['actual_closure_bridge_five_services']=True
bad=copy.deepcopy(public);bad['current_entrypoint_rule_union']=437;results['changed_public_native_count_rejected']=rejects(lambda:finish.runtime_with_native_counts(runtime,native,bad,capture,adoption))
report=dict(schema='Theory421PublicationBoundaryValidation-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,tests=results,limits='Actual current trajectory reconstruction and inherited native configuration tests. Actual runtime bridge tested with explicit virtual root/public fixtures. Fresh independent runtime review, actual public execution, root admission and whole closure remain required.',mathematical_execution_credit=0)
p=E/'publication-boundary-validation-v3.json';p.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(report,indent=2))

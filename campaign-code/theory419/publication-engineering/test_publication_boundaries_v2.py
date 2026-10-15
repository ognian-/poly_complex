"""Exercise changed419 interfaces on actual packets and deliberately hostile fixtures."""
from pathlib import Path
from hashlib import sha256
import json,gzip,sys,copy,ast,importlib.util
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent;S=E/'proposed-helpers-v2'
sys.path[:0]=[str(S/'publication-prep'),str(S/'publication-engineering')]
from native_admission_v5 import validate_native,native_counts_from_config,installed_configuration_counts
from trajectory_schema_v1 import validate as trajectory,compared_output
from campaign_authorization_v1 import validate_batch_authorization

def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def rejects(fn):
 try:fn()
 except(ValueError,KeyError,AssertionError):return True
 raise AssertionError('Hostile fixture accepted')
results={}
for p in S.rglob('*.py'):ast.parse(p.read_text())
results['all37_helpers_parse']=True
for p in ['native_admission_history_415_v1.py','native_admission_history_416_v1.py','native_admission_history_417_v1.py']:
 assert(S/'publication-prep'/p).read_bytes()==(R/'campaign-code/theory418/publication-prep'/p).read_bytes()
assert(S/'publication-engineering/compact_ledger_events_v1.py').read_bytes()==(R/'campaign-code/theory414/publication-engineering/compact_ledger_events_v1.py').read_bytes()
results['native_history_and_lossless_encoder_byte_identical']=True
assert validate_native(dict(new_native_rules=0,new_native_interfaces=0),read,pin)is None
results['zero_native_absent_key_accepted']=True
results['zero_native_null_key_rejected']=rejects(lambda:validate_native(dict(new_native_rules=0,new_native_interfaces=0,native_composition_admission=None),read,pin))
results['nonzero_unadmitted_native_rejected']=rejects(lambda:validate_native(dict(new_native_rules=2,new_native_interfaces=1),read,pin))
cfg=read('theory418-search-current-v1.json');counts=native_counts_from_config(cfg,read,pin);assert counts['current_entrypoint_rule_union']==436 and counts['current_entrypoint_interface_union']==443
capture=dict(counts,current_entrypoint=cfg['entrypoint']);contract=dict(new_native_rules=0,new_native_interfaces=0);installed_configuration_counts(cfg,contract,None,capture,read,pin)
results['retained_actual417_frontends_all_four_components']=True
bad=copy.deepcopy(cfg);bad['entrypoint']='apoly/current_atlas_search_419.py';results['fabricated419_frontend_rejected']=rejects(lambda:installed_configuration_counts(bad,contract,None,capture,read,pin))
b=read('theory419-baseline.json');scope=read('campaign-code/theory419/root/execution-scope-v1.json');validate_batch_authorization(scope,b,b);results['same418_422goal_index2']=True
x=copy.deepcopy(b);x['campaign_index']=3;results['wrong_batch_index_rejected']=rejects(lambda:validate_batch_authorization(scope,x,b))
t=read('campaign-code/theory419/runtime/trajectory/evaluation-v1.json');result=trajectory(t,read,pin);results['actual48_trace_integrated_validation']=result
for field,value in [('raw_traces',47),('training_effective_sample_size',1),('learned_gain_claim',True),('cross_family_primitive_equivalence',True)]:
 x=copy.deepcopy(t);x[field]=value;results['reject_'+field]=rejects(lambda x=x:trajectory(x,read,pin))
results['unreviewed_tmp_projection_rejected']=rejects(lambda:compared_output(dict(output=dict(dependencies=[dict(path='/tmp/poly-t419-source-snapshot-bad/repository/other.py',sha256='0'*64)])),pin))
# Exercise the actual closure entry point with real six-service/native packets.
# The root service-adoption and eventual public count report are explicit virtual
# fixtures only. They are never written as root evidence or counted as execution.
import finish_campaign_v7 as finish
roles=read('campaign-code/theory419/runtime/publication-role-map-v1.json')['roles'];proposal=read(roles['reviewed_contracts']['path'])
rootpath='campaign-code/theory419/root/candidate-service-contracts-v1.json'
rootcontract=dict(proposal,root_adjudicated=True,root_admission_pending=True,mathematics_changed=False,selection_input=roles['reviewed_contracts'])
raw=(json.dumps(rootcontract,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();rootref=dict(path=rootpath,bytes=len(raw),sha256=sha256(raw).hexdigest())
vr=lambda p:rootcontract if p==rootpath else read(p)
vp=lambda p:rootref if p==rootpath else pin(p)
adoption=dict(roles=dict(roles,root_contracts=rootref))
runtime=read(roles['runtime']['path']);native=read(roles['native']['path'])
capture.update(current_search=pin('theory418-search-current-v1.json'),current_manual=pin('theory418-search-manual-v1.md'))
public=dict(automatic_promotions=0,inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=436,current_entrypoint_interface_union=443,new_native_rules=0,new_native_interfaces=0,local_PrincipalProduct417_supporting_engine_rules=24,local_PrincipalProduct417_supporting_engine_interfaces=33)
finish.read,finish.pin=vr,vp
qualified=finish.runtime_with_native_counts(runtime,native,public,capture,adoption)
assert qualified['total_services']==289 and qualified['new_native_rules']==qualified['new_native_interfaces']==0
results['actual_closure_runtime_native_bridge_six_services']=True
bad=copy.deepcopy(public);bad['current_entrypoint_rule_union']=437
results['closure_changed_public_native_count_rejected']=rejects(lambda:finish.runtime_with_native_counts(runtime,native,bad,capture,adoption))
assert 't419-corrected-noninteger-mellin-checked-v1'not in(S/'publication-engineering/finish_campaign_v7.py').read_text()
results['historical418_special_projection_removed']=True
report=dict(schema='Theory419PublicationBoundaryValidation-v2' ,status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,tests=results,limits='Current actual trajectory schema and native/history/goal identity boundaries only. Root selection, current continuity and adoption are deliberately absent; full publication preview remains required.',mathematical_execution_credit=0)
p=E/'publication-boundary-validation-v2.json';p.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(report,indent=2))

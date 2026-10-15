"""Exercise changed419 interfaces on actual packets and deliberately hostile fixtures."""
from pathlib import Path
from hashlib import sha256
import json,gzip,sys,copy,ast,importlib.util
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent;S=E/'proposed-helpers-v1'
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
report=dict(schema='Theory419PublicationBoundaryValidation-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,tests=results,limits='Current actual trajectory schema and native/history/goal identity boundaries only. Root selection, current continuity and adoption are deliberately absent; full publication preview remains required.',mathematical_execution_credit=0)
p=E/'publication-boundary-validation-v1.json';p.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(report,indent=2))

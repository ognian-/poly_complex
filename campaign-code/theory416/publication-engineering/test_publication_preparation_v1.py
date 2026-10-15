"""Bounded changed-helper tests; no publication, Git, source replay or root writes."""
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
from copy import deepcopy
import ast,gzip,json,sys

R=Path(__file__).resolve().parents[3]
D='campaign-code/theory416/'
E=D+'publication-engineering/'
sys.path.insert(0,str(R/D/'publication-prep'))
import campaign_context_v1 as context
import campaign_context_v2 as aggregate_context
import campaign_authorization_v1 as auth
import native_admission_v3 as native
import ledger_encoding_admission_v1 as encoding
import finish_campaign_v6 as closure
from native_receipt_projection_v1 import validate_component_probe_receipts
from publication_evidence_v2 import ROLES,validate_evidence_roles

@lru_cache(None)
def read(path):
 raw=(R/path).read_bytes();return json.loads(gzip.decompress(raw)if path.endswith('.gz')else raw)
@lru_cache(None)
def pin(path):
 raw=(R/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def main():
 controls=[];parsed=[]
 def reject(label,fn):
  try:fn()
  except (ValueError,KeyError,FileNotFoundError,AssertionError):controls.append(label);return
  raise AssertionError('Unexpected acceptance: '+label)
 for directory in ('publication-prep','publication-engineering'):
  for path in (R/D/directory).glob('*.py'):
   ast.parse(path.read_bytes(),str(path));parsed.append(str(path.relative_to(R)))
 assert pin(D+'publication-prep/native_admission_history_415_v1.py')['sha256']==pin('campaign-code/theory415/publication-prep/native_admission_v2.py')['sha256']
 assert pin(E+'compact_ledger_events_v1.py')['sha256']==pin('campaign-code/theory414/publication-engineering/compact_ledger_events_v1.py')['sha256']
 baseline=read('theory416-baseline.json');scope=read(D+'root/execution-scope-v1.json');capture=read(E+'opening-capture-advisory-v1.json')
 assert context.validate_baseline(baseline,capture)
 assert auth.validate_batch_authorization(scope,capture,baseline)['campaign_index']==3
 support=deepcopy(read(E+'publication-support-proposal-v1.json'));support.update(root_adjudicated=True,adjudicated_by='root')
 original=context.load_support;context.load_support=lambda root=R:deepcopy(support)
 try:loaded=aggregate_context.load_capture()
 finally:context.load_support=original
 assert loaded['counts']==capture['counts']
 assert (loaded['counts']['parents'],loaded['counts']['bindings'],loaded['counts']['completed_inputs'],loaded['counts']['contexts'],loaded['counts']['mandatory_tests'])==(63,2275,155,5353,89)
 assert (loaded['native_rules'],loaded['native_interfaces'],loaded['current_entrypoint_rule_union'],loaded['current_entrypoint_interface_union'])==(427,439,432,441)
 for key,value in [('authorized_campaigns',[415,416,417,418]),('campaign_index',2),('requested_campaign_count',True)]:
  changed=deepcopy(scope);changed[key]=value
  reject('batch-'+key,lambda:auth.validate_batch_authorization(changed,capture,baseline))
 admission=deepcopy(read(E+'ledger-encoding-admission-proposal-v1.json'));admission.update(root_adjudicated=True,adjudicated_by='root')
 fixtures={encoding.ADMISSION:admission};raw_fixtures={}
 def fixture_read(path):return deepcopy(fixtures[path])if path in fixtures else deepcopy(read(path))
 def fixture_pin(path):
  if path in raw_fixtures:raw=raw_fixtures[path]
  elif path in fixtures:raw=json.dumps(fixtures[path],sort_keys=True).encode()
  else:return pin(path)
  return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
 role_adoption=dict(roles={},role_owners={})
 for role,default in ROLES.items():
  owner='root'if role=='root_contracts'else('trajectory'if role in ('evaluation','qualification','scope','model_card','canonical')else'runtime')
  path=default.replace('/review-runtime/trajectory/','/trajectory/')if owner=='trajectory'else default.replace('/review-runtime/','/'+owner+'/')
  path=path.replace('-v1.','-v7.')
  raw_fixtures[path]=b'explicit versioned role fixture'
  role_adoption['roles'][role]=fixture_pin(path);role_adoption['role_owners'][role]=owner
 assert validate_evidence_roles(role_adoption,fixture_pin)==role_adoption['roles']
 for role,owner in [('root_contracts','runtime'),('native','trajectory'),('evaluation','root')]:
  changed=deepcopy(role_adoption);changed['role_owners'][role]=owner
  reject('role-owner-'+role,lambda:validate_evidence_roles(changed,fixture_pin))
 changed=deepcopy(role_adoption);changed['roles']['native']=changed['roles']['runtime']
 reject('role-stem-substitution',lambda:validate_evidence_roles(changed,fixture_pin))
 changed=deepcopy(role_adoption);changed['roles']['runtime']['sha256']='0'*64
 reject('role-pin-substitution',lambda:validate_evidence_roles(changed,fixture_pin))
 prefix=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes()[:scope['opening_prefix']['bytes']]
 assert encoding.validate_ledger_encoding_admission(fixture_read,fixture_pin,prefix)==fixture_pin(encoding.ADMISSION)
 for key,value in [('root_adjudicated',False),('adjudicated_by','subagent'),('automatic_promotions',False),('old_prefix_rewritten',True),('official_checker_changed',True),('mathematical_authority_expansion',True),('actual_append_validation_required',False),('full_proposal_preserved',False)]:
  fixtures[encoding.ADMISSION]=dict(admission,**{key:value})
  reject('ledger-'+key,lambda:encoding.validate_ledger_encoding_admission(fixture_read,fixture_pin,prefix))
 fixtures[encoding.ADMISSION]=admission
 reject('ledger-prefix',lambda:encoding.validate_ledger_encoding_admission(fixture_read,fixture_pin,prefix+b'\n'))
 # A root admission exists only in this fixture. Final public files are not
 # created, and none of these results are public invocation evidence.
 raw_fixtures[native.IMPLEMENTATION]=(R/native.CANDIDATE_IMPLEMENTATION).read_bytes()
 raw_fixtures[native.ENTRYPOINT]=b'fixture public frontend\n'
 raw_fixtures[native.POLICY]=b'fixture public policy\n'
 proposed=deepcopy(read(D+'runtime/native/candidate-admission-v2.json'))
 proposed.update(status='ADMITTED-NATIVE-COMPOSITION',root_adjudicated=True,adjudicated_by='root',component_entrypoint=native.IMPLEMENTATION)
 proposed['dependencies']=[fixture_pin(p)for p in sorted({x['path']for x in proposed['dependencies']}|native.REQUIRED_DEPENDENCIES)]
 review_paths=[D+'review-analytic/advisory-packet-v1.json',D+'runtime/native-review-v2.json',D+'runtime/router-guard-audit-v2.json']
 proposed['evidence']=[fixture_pin(p)for p in review_paths]
 for key,path in zip(('mathematical_review','runtime_review','public_router_review'),review_paths):proposed[key]=fixture_pin(path)
 role=D+'root/native-composition-admission-v1.json';fixtures[role]=proposed
 contract=dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=fixture_pin(role))
 assert native.validate_native(contract,fixture_read,fixture_pin)==proposed
 rules,interfaces=native.native_declarations(contract,proposed)
 assert len(rules)==2 and len(interfaces)==1 and all(x['registration_campaign']==416 for x in rules+interfaces)
 oldcfg=deepcopy(read('theory415-search-current-v1.json'))
 cfg=native.install_configuration(deepcopy(oldcfg),contract,proposed,loaded,fixture_read,fixture_pin)
 counts=native.native_counts_from_config(cfg,fixture_read,fixture_pin)
 assert (counts['current_entrypoint_rule_union'],counts['current_entrypoint_interface_union'])==(434,442)
 assert all(cfg[k]==oldcfg[k]for k in native.INHERITED_KEYS)
 assert cfg['runtime_revision']==oldcfg['runtime_revision']
 for key,value in [('root_adjudicated',False),('automatic_promotions',False),('status','CANDIDATE-NATIVE-COMPOSITION'),('component','RecorderPrincipal415'),('component_entrypoint',native.CANDIDATE_IMPLEMENTATION),('engine_contract_digest','0'*64),('raw_types',['ResumedIntegerProduct416'])]:
  changed=deepcopy(proposed);changed[key]=value;fixtures[role]=changed
  hostile=dict(contract,native_composition_admission=fixture_pin(role))
  reject('native-'+key,lambda:native.validate_native(hostile,fixture_read,fixture_pin))
 fixtures[role]=proposed
 for key in native.INHERITED_KEYS:
  changed=deepcopy(cfg);changed[key]['rules'][0]='renamed-historical-rule'
  reject('native-history-'+key,lambda:native.installed_configuration_counts(changed,contract,proposed,loaded,fixture_read,fixture_pin))
 changed=deepcopy(cfg);changed[native.CONFIG_KEY]['current_entrypoint_rule_union']=432
 reject('native-stale-union',lambda:native.native_counts_from_config(changed,fixture_read,fixture_pin))
 changed=deepcopy(cfg);changed['native_unknown_extension']={}
 reject('native-unknown-extension',lambda:native.native_counts_from_config(changed,fixture_read,fixture_pin))
 review=read(D+'runtime/native-review-v2.json')
 native_view=dict(native_component_self_review=fixture_pin(D+'runtime/native-review-v2.json'),private_router_execution=fixture_pin(D+'runtime/native/private-router-execution-v2.json.gz'),actual_native_checker_calls=18,supporting_engine_component=native.COMPONENT,engine_contract_digest=native.ENGINE_CONTRACT,local_supporting_engine_rules=24,local_supporting_engine_interfaces=33)
 receipt_view=validate_component_probe_receipts(native_view,fixture_read,fixture_pin,contract)
 assert receipt_view['checker_calls']==18 and receipt_view['private_component_cases']==13
 reject('native-receipt-count',lambda:validate_component_probe_receipts(dict(native_view,actual_native_checker_calls=17),fixture_read,fixture_pin,contract))
 clean=dict(campaign=416,successor_campaign=417,clean_tree=True,actual_clean_receipt_verified=True,complete_successor_verified=True,documentary_receipt_committed=True,baseline_is_ancestor=True,synthesis_is_ancestor=True,head='a'*40,upstream_head='a'*40,remote_head='a'*40,automatic_promotions=0)
 assert closure.final_state_assertions(clean)['eligible_for_tool_goal_completion']is False
 for key,value in [('campaign',415),('successor_campaign',416),('clean_tree',False),('actual_clean_receipt_verified',False),('complete_successor_verified',False),('documentary_receipt_committed',False),('baseline_is_ancestor',False),('synthesis_is_ancestor',False),('remote_head','b'*40),('automatic_promotions',False)]:
  reject('final-'+key,lambda key=key,value=value:closure.final_state_assertions(dict(clean,**{key:value})))
 return dict(schema='Theory416PublicationPreparationValidation-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,mathematical_execution_credit=0,source_execution_credit=0,python_files_parsed=len(parsed),opening_counts=loaded['counts'],first_work_number=loaded['first_work_number'],inherited_native_union=[432,441],fixture_additional_native_union=[434,442],fixture_receipt_projection=receipt_view,hostile_controls=controls,root_admission_fixtures_not_persisted=True,actual_publication_performed=False,actual_ledger_append_validated=False,official_checker_invoked=False,git_invoked=False)

if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))

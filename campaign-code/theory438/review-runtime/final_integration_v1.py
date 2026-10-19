"""Independent final configured integration; no alias or admission mutation."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import argparse,gzip,importlib.util,json,shlex,subprocess
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;BASE=ROOT/'campaign-code/theory438/policy-migration'
s=importlib.util.spec_from_file_location('finalintegration438',BASE/'policy_bound_search_438_v3.py');p=importlib.util.module_from_spec(s);s.loader.exec_module(p);m=p.migration_validator()
ap=argparse.ArgumentParser();ap.add_argument('--config',default='theory438-search-current-v1.json');ap.add_argument('--view',required=True);ap.add_argument('--reuse',default=str(ROOT.parent/'poly_complex-theory438-policy-live-v1'));ap.add_argument('--prepare',action='store_true');args=ap.parse_args()
CONFIG=args.config;VIEW=p.location(args.view);rows=[]
config=json.loads((ROOT/CONFIG).read_text());config_pin=m.pin(CONFIG)
root_admission=json.loads(m.checked(config['root_publication_admission']));selected=json.loads(m.checked(root_admission['selected_records']))['records'];record_ids=[r['id'] for r in selected]
registry=json.loads(m.checked(config['checked_source_services']['manifest']));baseline=json.loads(m.checked(config['previous_documentation_configuration']));old_registry=json.loads(m.checked(baseline['checked_source_services']['manifest']))
assert registry['services'][:len(old_registry['services'])]==old_registry['services'];new_services=registry['services'][len(old_registry['services']):];assert len(new_services)==4
expected_records=4351+len(selected);assert len(registry['services'])==439
if args.prepare:
 source=p.verify(args.reuse);source_hash=source['configuration_sha256'];helper=config['policy_bound_native_search']['preparation_helper'];m.checked(helper)
 command=['python3','-B',helper['path'],'--config',CONFIG,'--directory',str(VIEW),'--reuse',args.reuse]
 process=subprocess.run(command,cwd=ROOT,text=True,capture_output=True);assert process.returncode==0,process.stderr
 preparation=json.loads(process.stdout);(HERE/'final-integration-view-v1.json').write_text(json.dumps(dict(argv=command,metadata=preparation),sort_keys=True,indent=2)+'\n')
else:
 preparation=p.verify(VIEW);source_hash=p.verify(preparation['reuse_source'])['configuration_sha256']
assert preparation==p.verify(VIEW);assert preparation['configuration']==CONFIG and preparation['configuration_sha256']==config_pin['sha256']
assert 'independent_private_review_only' not in preparation
assert preparation['reuse_source_configuration_sha256']==source_hash
for ref in preparation['readonly_intake_cache_pins']:
 m.checked(ref);assert p.digest(VIEW/ref['path'])==ref['sha256']
rows.append(dict(name='actual-helper-v2-view-provenance',status='PASS',configuration=config_pin,helper=config['policy_bound_native_search']['preparation_helper'],source_configuration_sha256=source_hash,private_marker_absent=True))

def save(name,value):
 path=HERE/f'final-integration-{name}-v1.json.gz';path.write_bytes(gzip.compress(json.dumps(value,sort_keys=True).encode(),mtime=0));return m.pin(path)
def complete(name,value,extra=None):
 rows.append(dict(name=name,status='PASS',evidence=save(name,value),**(extra or {})));print(name,'PASS',flush=True)
def cli(command,expected=0):
 process=subprocess.run(command,cwd=ROOT,text=True,capture_output=True,timeout=420)
 assert process.returncode==expected,(command,process.returncode,process.stdout,process.stderr)
 return dict(argv=command,returncode=process.returncode,stdout=json.loads(process.stdout),stderr=process.stderr)
def wrapper_cli(arguments):
 command=shlex.split(config['policy_bound_native_search']['run'].replace('SIBLING_DIRECTORY',str(VIEW)));assert command.pop()=='COMMAND';return cli(command+arguments)
def native(arguments):
 out,code=p.run(VIEW,arguments);assert code==0,out['stderr'];assert out['view']['configuration']==CONFIG and out['review_mode']=='root-admitted';return out

# This changed configuration has new Source context and written-frontier pins.
# Start one full combined call while independent CLI discovery/service checks run.
with ThreadPoolExecutor(max_workers=4) as pool:
 full_query=pool.submit(wrapper_cli,['query',record_ids[0],'--limit','2'])
 info=cli(['python3','-B','apoly/reviewed_frontier_qualified_435.py','--config',CONFIG,'info']);assert info['stdout']['records']==expected_records;assert set(record_ids)<=set(info['stdout']['ids']);complete('reviewed-info',info)
 for identifier in record_ids:
  out=cli(['python3','-B','apoly/reviewed_frontier_qualified_435.py','--config',CONFIG,'get',identifier]);result=out['stdout'];assert result['found'] is True and result['record']['id']==identifier and result['library_records']==expected_records;assert result['record']['full_parent_closed'] is False;assert result['record']['guards'];complete('get-'+identifier,out)
 reviewed_query=cli(['python3','-B','apoly/current_atlas_search_qualified_435.py','--config',CONFIG,'query',record_ids[-1],'--reviewed-only','--limit','2']);assert reviewed_query['stdout']['result']['reviewed_frontier']['matches'][0]['id']==record_ids[-1];complete('reviewed-only-query',reviewed_query)
 service_jobs=[]
 for service in new_services:
  for label,ref,expected in [('positive',service['positive'],0),('changed',service['changed'],0),('hostile',service['hostiles'][0],2)]:
   m.checked(ref);command=['python3','apoly/checked_source_service_context_429.py','--config',CONFIG,'execute',service['id'],'--input',ref['path']];service_jobs.append((service,label,pool.submit(cli,command,expected)))
 for service,label,future in service_jobs:
  out=future.result();value=out['stdout'];assert value['service']==service['id'] and value['status']==('checked' if label in ('positive','changed') else 'guard-rejected');assert value['admitted_service_context']['guards']==service['guards'];assert value['admitted_service_context']['child_output_preserved'] is True;assert value['atlas_mutated'] is False and value['native_source_port'] is False;complete(service['id']+'-'+label,out)
 repaired=cli(['python3','apoly/checked_source_service_context_429.py','--config',CONFIG,'execute','t421-octic-marked-recipe-checked-v1','--input','campaign-code/theory421/runtime/requests/octic-marked-recipe-changed-v1.json']);assert repaired['stdout']['status']=='checked';assert repaired['stdout']['service']=='t421-octic-marked-recipe-checked-v1';complete('inherited421-manual-recipe',repaired)
 wrapped_info=native(['info']);assert wrapped_info['result']['result']['reviewed_frontier']['records']==expected_records;complete('wrapped-info',wrapped_info)
 given=json.loads((HERE/'input-415-given-v1.json').read_text());given[0]['value'].update(left=17,right=11);given_path=HERE/'final-integration-native-given-v1.json';given_path.write_text(json.dumps(given,sort_keys=True,indent=2)+'\n');hostile=deepcopy(given);hostile[0]['value']['left']=True;hostile_path=HERE/'final-integration-native-hostile-v1.json';hostile_path.write_text(json.dumps(hostile,sort_keys=True,indent=2)+'\n')
 command=['native','--request',str(HERE.relative_to(ROOT)/'input-415-request-v1.json'),'--given',str(given_path.relative_to(ROOT)),'--goal',str(HERE.relative_to(ROOT)/'input-415-goal-v1.json'),'--execute','--checker-budget','2','--max-steps','2','--reviewer','Theory438-final-config-independent-review','--evidence','campaign-code/theory438/review-runtime/final-policy-review-v1.json']
 out=native(command);assert out['result']['result']['result']['status']=='constructed';assert out['result']['result']['result']['certificate']['result']['value']['product']==187;complete('native-changed-17-times-11',out)
 command[command.index('--given')+1]=str(hostile_path.relative_to(ROOT));out=native(command);assert out['result']['result']['result']['status']=='no-certificate';complete('native-boolean-hostile',out)
 prefix='campaign-code/theory389/root/native-probes/changed-';out=native(['native','--given',prefix+'given-v1.json','--request',prefix+'request-v1.json','--goal',prefix+'goal-v1.json','--execute','--reviewer','Theory438-final-config-independent-review','--evidence','campaign-code/theory438/review-runtime/final-policy-review-v1.json','--checker-budget','3','--max-steps','3']);assert out['execution_route']=='Source-Euler389-historical-policy-view' and out['result']['result']['result']['status']=='constructed';complete('historical-euler',out)
 full=full_query.result();value=full['stdout'];assert value['view']['configuration']==CONFIG and value['execution_route']=='Source435-combined-current-records-historical-policy-view';result=value['result']['result'];assert 'raw_source_result' in result and result['reviewed_frontier']['matches'][0]['id']==record_ids[0];complete('full-combined-source-query',full)
assert m.pin(CONFIG)==config_pin and p.verify(VIEW)==preparation
for ref in preparation['readonly_intake_cache_pins']:m.checked(ref);assert p.digest(VIEW/ref['path'])==ref['sha256']
report=dict(schema='Theory438FinalMathematicalConfigurationReview-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,configuration=config_pin,manual=m.pin(config['immutable_manual']),root_publication_admission=config['root_publication_admission'],metadata_admission=config['current_native_policy_metadata_admission'],policy_runtime_template=config['runtime_configuration_template'],tests=rows,new_records=len(selected),total_records=expected_records,new_services=len(new_services),total_services=len(registry['services']),inherited_service_contracts_unchanged=len(old_registry['services']),helper_v2_provenance_verified=True,full_source_and_reviewed_query_executed=True,new_native_rules=0,new_native_interfaces=0,aliases_mutated=False,authority='Actual final configured discovery, finite service dispatch, native execution and historical routes; mathematical authority remains root-local and campaign closure is separate.')
(HERE/'public-review-v1.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=report['status'],tests=len(rows),configuration=config_pin)),flush=True)

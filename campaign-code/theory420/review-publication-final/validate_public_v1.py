"""Fresh Theory420 published configuration/manual/routing validation.

Run only after root activation. This lane does not redo or promote the unchanged
mathematics. Outputs preserve actual requests, exit statuses and nested results.
The single literal policy view is prepared once, then never edited or removed.
"""
from pathlib import Path
from hashlib import sha256
import argparse,gzip,json,os,re,shlex,subprocess,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
CONFIG='theory420-search-current-v1.json';MANUAL='theory420-search-manual-v1.md'
MI='campaign-code/theory420/root/manual-input-v2.md';CP=MP=None
CANDIDATES='campaign-code/theory420/runtime/candidate-service-contract-proposals-v1.json'

def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,why):
 if not ok:raise ValueError(why)
def freeze(p,b):
 need(p.resolve().is_relative_to(D),'Reviewer write boundary');need(len(b)<100_000_000,'Artifact size');p.parent.mkdir(parents=True,exist_ok=True)
 need(not p.exists()or p.read_bytes()==b,'Immutable output changed: '+str(p));p.write_bytes(b)
def put(p,x):freeze(p,(json.dumps(x,sort_keys=True,indent=2,allow_nan=False)+'\n').encode())
def commands(t):return [l.strip()for b in re.findall(r'```(?:bash|sh)\n(.*?)```',t,re.S)for l in b.replace('\\\n',' ').splitlines()if l.strip()and not l.lstrip().startswith('#')]
def prepare():
 lines=commands((R/MI).read_text());need(len(lines)==12,'Manual command count changed; inspect before running')
 route=['python3','apoly/policy_bound_search_417.py','run','--directory','../poly_complex-theory420-search-view','--'];extras=[]
 services=read(CANDIDATES)['services'];inputs=[]
 for s in services:
  positive=s['positive'];need(pin(positive['path'])==positive,'Positive request changed');inputs.append(positive)
  extras.append(dict(name='positive-'+s['family'],command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute',s['id'],'--input',positive['path']],kind='service',service_id=s['id'],case_class='positive',expected_returncode=0))
  p='campaign-code/theory420/runtime/requests/'+s['family']+'-wrong-receiver-v1.json';inputs.append(pin(p))
  extras.append(dict(name='hostile-'+s['family'],command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute',s['id'],'--input',p],kind='service',service_id=s['id'],case_class='hostile',expected_returncode=2))
 p='campaign-code/theory420/runtime/requests/fair-recorder-partial-v1.json';inputs.append(pin(p))
 extras.append(dict(name='partial-fair-recorder',command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute','t420-fair-recorder-checked-v1','--input',p],kind='service',service_id='t420-fair-recorder-checked-v1',case_class='partial',expected_returncode=0))
 suite_path='campaign-code/theory417/runtime/native/frozen-cases-v2.json';suite=read(suite_path)['cases']
 tail=['--request','campaign-code/theory417/runtime/native/public-ready-request-v2.json','--goal','campaign-code/theory417/runtime/native/public-ready-goal-v2.json','--execute','--reviewer','Theory420-independent-public-review','--evidence',str((D/'plan-v1.json').relative_to(R)),'--max-steps','2']
 for name,kind in [('quartic-factor1','positive'),('degree10-factor2','changed'),('callback-one','partial'),('changed-factor-ideal','hostile')]:
  case=next(c for c in suite if c['name']==name);path=D/'inputs'/f'{name}.json';put(path,case['given']);inputs.append(pin(path))
  extras.append(dict(name='native-'+name,command=route+['native','--given',str(path.relative_to(R)),*tail,'--checker-budget',str(case['checker_budget'])],kind='native',case_class=kind,expected_status=case['expected_status'],expected_returncode=0))
 extras.extend([dict(name='policy-config-override',command=route+['--c=other.json','info'],kind='guard',expected_returncode=2),dict(name='current-record-inventory',command=['python3','-B',str((D/'public_inventory_v1.py').relative_to(R))],kind='inventory',expected_returncode=0),dict(name='installed-support-counts',command=['/usr/bin/python3.14','-I','-B',str((D/'public_supporting_counts_v1.py').relative_to(R))],kind='support',expected_returncode=0)])
 for s in services:
  need(pin(s['changed']['path'])==s['changed'],'Changed service input differs');inputs.append(s['changed'])
 plan=dict(schema='Theory420IndependentPublicPlan-v1',status='PREPARED-NOT-EXECUTED',root_activation_required=True,automatic_promotions=0,implementation=pin(__file__),manual_input=pin(MI),candidate_contracts=pin(CANDIDATES),native_suite=pin(suite_path),input_pins=inputs,helpers=[pin(D/'public_inventory_v1.py'),pin(D/'public_supporting_counts_v1.py')],manual_commands=[dict(name=f'manual-{i+1:02}',literal=l,command=shlex.split(l),expected_returncode=0)for i,l in enumerate(lines)],literal_fenced_commands=len(lines),extra_cases=extras,substantive_research_effort=0,protected_paper_to_execution_effort=0,scope='Changed configuration/manual/routing regression only; no unchanged mathematical replay credit.',reason_for_inherited_native_invocations='Changed current configuration plus explicit final closure gate. Single documented view preparation occurs after root activation, before official closure checks.',expected_counts=dict(services=293,retained_service_prefix=289,total_written=3554,scoped_results=3309,pending_questions=245,selected_records=89,Source_rules=427,Source_interfaces=439,native_union_rules=436,native_union_interfaces=443,supporting_rules=24,supporting_interfaces=33,new_native_rules=0,new_native_interfaces=0))
 put(D/'plan-v1.json',plan);print(json.dumps(dict(status='PREPARED-NOT-EXECUTED',plan=pin(D/'plan-v1.json'))))
def stable():
 need(pin(CONFIG)==CP and pin(MANUAL)==MP,'Frozen public config/manual changed');need((R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes(),'Config alias not active');need((R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Manual alias not active')
def invoke(case):
 stable();cmd=case['command'];rp=D/'outputs'/(case['name']+'-receipt.json');inputs={f:pin(cmd[cmd.index(f)+1])for f in('--input','--given','--request','--goal')if f in cmd}
 if rp.exists():
  row=read(rp);need(row['command']==cmd and row['configuration']==CP and row['manual']==MP and row['command_input_pins']==inputs,'Resume receipt mismatch');need(pin(row['output']['path'])==row['output']and pin(row['stderr']['path'])==row['stderr'],'Resume output changed');out=gzip.decompress((R/row['output']['path']).read_bytes());err=gzip.decompress((R/row['stderr']['path']).read_bytes())
 else:
  start=time.monotonic()
  try:p=subprocess.run(cmd,cwd=R,capture_output=True,timeout=600,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'));code=p.returncode;out=p.stdout;err=p.stderr;timedout=False
  except subprocess.TimeoutExpired as ex:code=-124;out=ex.stdout or b'';err=ex.stderr or b'';timedout=True
  op=D/'outputs'/(case['name']+'-stdout.json.gz');ep=D/'outputs'/(case['name']+'-stderr.txt.gz');freeze(op,gzip.compress(out,mtime=0));freeze(ep,gzip.compress(err,mtime=0))
  row=dict(name=case['name'],command=cmd,literal_command=case.get('literal'),configuration=CP,manual=MP,command_input_pins=inputs,returncode=code,expected_returncode=case['expected_returncode'],output=pin(op),stderr=pin(ep),elapsed_seconds=round(time.monotonic()-start,4),timed_out=timedout,passed=code==case['expected_returncode'],automatic_promotions=0);put(rp,row)
 need(row['passed'],case['name']+' failed: '+err[:1200].decode(errors='replace')+' '+out[:500].decode(errors='replace'));stable();print('PUBLIC',case['name'],'exit',row['returncode'],flush=True)
 return row,json.loads(out or err)
def unwrap(out):return out['result']if out.get('schema')=='PolicyBoundSearchResult-v2'else out
def run():
 global CP,MP
 plan=read(D/'plan-v1.json');need(plan['implementation']==pin(__file__)and plan['manual_input']==pin(MI),'Plan code/manual changed');need(plan['candidate_contracts']==pin(CANDIDATES),'Candidate contracts changed')
 for p in plan['helpers']+plan['input_pins']+[plan['native_suite']]:need(pin(p['path'])==p,'Plan dependency changed: '+p['path'])
 CP=pin(CONFIG);MP=pin(MANUAL);stable();need((R/MANUAL).read_bytes()==(R/MI).read_bytes(),'Published manual differs');cfg=read(CONFIG);need(cfg['entrypoint']=='apoly/current_atlas_search_417.py','Wrong current entrypoint')
 registry=read(cfg['checked_source_services']['manifest']['path']);reg=registry['services'];old_registry=read('atlas-deltas/theory419/checked-source-services-v1.json');old=old_registry['services'];by={s['id']:s for s in read(CANDIDATES)['services']}
 need(len(reg)==293 and len(old)==289 and reg[:289]==old and {s['id']for s in reg[289:]}==set(by),'Registry append boundary')
 need(registry['receiver_qualifications']==old_registry['receiver_qualifications']and registry['required_qualification_service_ids']==old_registry['required_qualification_service_ids'],'Inherited service qualifications changed')
 for s in reg[289:]:need({k:v for k,v in s.items()if k!='authority'}=={k:v for k,v in by[s['id']].items()if k!='authority'},'Admitted service changed beyond authority')
 manual=[];extra=[];checked=[];native=[];info=inventory=support=discovery=None;queries=[];corpus=[]
 def service(row,out,sid,kind):
  need(out['automatic_promotions']==0,'Dispatcher authority');inner=out.get('output',{})
  if row['returncode']==0:
   expected='checked-partial'if kind=='partial'else'checked';need(out['status']==expected,'Dispatcher service status')
   need(inner['schema']==by[sid]['output_schema']and inner['automatic_promotions']==0 and inner['native_composable']is False and by[sid]['native_source_port']is False,'Service output authority/schema')
   expected_inner='budget-stop-reachable-checkpoint'if kind=='partial'else'PASS'
   need(inner['status']==expected_inner,'Nested service status')
   if kind=='partial':need(inner['producer_status']=='BUDGET_EXHAUSTED'and bool(inner['checkpoint']),'Missing useful partial checkpoint')
  else:need(out['status']in('rejected','guard-rejected'),'Hostile not rejected')
  return dict(row,service_id=sid,case_class=kind,input=pin(row['command'][row['command'].index('--input')+1]),dispatcher_status=out['status'],nested_status=inner.get('status'))
 for case in plan['manual_commands']:
  row,out=invoke(case);manual.append(row);cmd=case['command']
  if 'apoly/policy_bound_search_417.py'in cmd:
   if 'prepare'in cmd:
    need(out['only_substitution']=='AGENTS.md','Unexpected prepared view substitution');print('POLICY_VIEW_FROZEN_READY_FOR_OFFICIAL_SCANS',flush=True)
   elif 'info'in cmd:info=(row,out)
   elif '--reviewed-only'in cmd:
    ident=cmd[cmd.index('query')+1];matches=unwrap(out)['result']['reviewed_frontier']['matches'];need(matches and matches[0]['id']==ident and matches[0]['exact_address']is True,'Exact reviewed lookup failed');queries.append(dict(row,record_id=ident))
  elif 'apoly/checked_source_service_qualified.py'in cmd:
   if 'execute'in cmd:checked.append(service(row,out,cmd[cmd.index('execute')+1],'changed'))
   else:need(set(by)=={s['id']for s in out['matches']},'New service discovery missing/extra');need(all(s==next(r for r in reg if r['id']==s['id'])for s in out['matches']),'Discovery changed contract');discovery=row
  elif 'apoly/corpus_card_search.py'in cmd:
   need(out.get('automatic_promotions')==0,'Corpus authority');corpus.append(row)
 for case in plan['extra_cases']:
  row,out=invoke(case);extra.append(row);kind=case['kind']
  if kind=='service':checked.append(service(row,out,case['service_id'],case['case_class']))
  elif kind=='native':
   need(out['current_native_admission_checked_before_and_after']is True,'Native admission boundary');inner=unwrap(out)['result']['result'];need(inner['status']==case['expected_status'],'Native status differs')
   if case['case_class']=='partial':need(bool(inner['partial_constructions']),'Missing useful partial')
   native.append(dict(row,case_class=case['case_class'],terminal_status=inner['status'],actual_checker_calls=inner['checker_calls'],execution_route=out['execution_route']))
  elif kind=='guard':need(out['status']=='rejected','Policy override accepted')
  elif kind=='inventory':need(out['status']=='PASS'and out['selected_count']==89 and out['exact_binding_sets_preserved'],'Inventory mismatch');inventory=(row,out)
  elif kind=='support':need((out['rules'],out['interfaces'],out['checker_calls'])==(24,33,0),'Supporting counts differ');support=(row,out)
 need(all(x is not None for x in(info,inventory,support,discovery))and len(corpus)==2,'Missing public observations')
 observed=unwrap(info[1])['result'];ext=observed['native_principal_product_extension'];need((ext['inherited_Source_rules'],ext['inherited_Source_interfaces'],ext['current_entrypoint_rule_union'],ext['current_entrypoint_interface_union'])==(427,439,436,443),'Native union counts')
 pub=read('theory420-scoped-math-publication-v1.json');counts=inventory[1]['library_counts'];need(counts==dict(total=3554,scoped_results=3309,pending_questions=245),'Unexpected actual library counts');need(counts==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending']),'Publication/library counts differ');need(observed['reviewed_frontier']['records']==counts['total'],'Info library count differs');need((pub['new_native_rules'],pub['new_native_interfaces'])==(0,0),'Unexpected native additions');stable()
 result=dict(schema='Theory420ActualCurrentPublicReview-v1',status='PASS',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,current_configuration=CP,current_manual=MP,literal_fenced_commands=len(manual),manual_commands=manual,checked_invocations=checked,checked_services_discovered=len(reg),reviewed_library=counts,current_info=info[0],service_discovery=discovery,native_entrypoint=cfg['entrypoint'],inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=436,current_entrypoint_interface_union=443,new_native_rules=0,new_native_interfaces=0,local_PrincipalProduct417_supporting_engine_rules=24,local_PrincipalProduct417_supporting_engine_interfaces=33,native_invocations=native,supporting_engine_observation=support[0],selected_record_observation=inventory[0],selected_records=inventory[1]['selected_records'],selected_record_count=89,exact_selected_API_queries=inventory[1]['exact_selected_API_queries'],current_receiver_qualification_count=inventory[1]['current_receiver_qualification_count'],all_selected_current_records_and_guards_equal=True,exact289_service_prefix_preserved=True,inherited_service_qualifications_preserved=True,exact_successor_binding_sets_preserved=True,reviewed_query_observations=queries,corpus_observations=corpus,extra_invocations=extra,plan=pin(D/'plan-v1.json'),implementation=pin(__file__),actual_literal_policy_prepare_and_run=True,policy_view_preparations=1,aliases_mutated=False,atlas_mutated=False,substantive_research_effort=0,protected_paper_to_execution_effort=0,limitations=['Changed public configuration/manual/routing validation supplies no new mathematical proof or training sample.','Four new services are separately callable checked instances, with no new native rules or interfaces.','Postactivation native invocations are bounded regression controls for changed routing; inherited mathematics is not promoted again.','Root campaign closure and enclosing goal closure remain separate.'])
 put(D/'review-v1.json',result);print(json.dumps(dict(status='PASS',review=pin(D/'review-v1.json'),manual_commands=len(manual),service_calls=len(checked),native_calls=len(native))))
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('action',choices=['prepare','run']);a.add_argument('--root-activated',action='store_true');args=a.parse_args()
 if args.action=='prepare':prepare()
 else:need(args.root_activated,'Explicit root activation required');run()

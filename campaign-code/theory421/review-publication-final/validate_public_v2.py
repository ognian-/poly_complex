"""Fresh Theory421 public wiring validation, executed only after root activation.

Complete direct inventory avoids replaying 89 identical address queries. Literal
manual commands and bounded changed controls validate the actual current route.
"""
from pathlib import Path
from hashlib import sha256
import argparse,gzip,json,os,re,shlex,shutil,subprocess,time
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
CONFIG='theory421-search-current-v1.json';MANUAL='theory421-search-manual-v1.md';CP=MP=None
CANDIDATES='campaign-code/theory421/runtime/candidate-service-contract-proposals-v2.json'
REVIEW='campaign-code/theory421/review-runtime/advisory-review-v1.json'

def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,why):
 if not ok:raise ValueError(why)
def freeze(p,b):
 need(p.resolve().is_relative_to(D),'Reviewer write boundary');need(len(b)<100_000_000,'Artifact size');p.parent.mkdir(parents=True,exist_ok=True)
 need(not p.exists()or p.read_bytes()==b,'Immutable output changed: '+str(p))
 if not p.exists():p.write_bytes(b)
def put(p,x):freeze(p,(json.dumps(x,sort_keys=True,indent=2,allow_nan=False)+'\n').encode())
def commands(t):return [l.strip()for b in re.findall(r'```(?:bash|sh)\n(.*?)```',t,re.S)for l in b.replace('\\\n',' ').splitlines()if l.strip()and not l.lstrip().startswith('#')]
def prepare(manual_input):
 lines=commands((R/manual_input).read_text());need(lines,'No literal manual commands')
 route=['python3','apoly/policy_bound_search_417.py','run','--directory','../poly_complex-theory421-search-view','--'];extras=[];inputs=[]
 services=read(CANDIDATES)['services'];need(len(services)==5,'Exactly five current contracts required')
 for s in services:
  family=s['family']
  for kind,p in [('positive',s['positive']['path']),('hostile','campaign-code/theory421/review-runtime/requests/'+family+'-hostile.json')]:
   inputs.append(pin(p));extras.append(dict(name=kind+'-'+family,command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute',s['id'],'--input',p],kind='service',service_id=s['id'],case_class=kind,expected_returncode=0 if kind=='positive'else 2))
  if family!='fractional-selected-laplace':
   p='campaign-code/theory421/review-runtime/requests/'+family+'-changed.json';inputs.append(pin(p));extras.append(dict(name='independent-changed-'+family,command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute',s['id'],'--input',p],kind='service',service_id=s['id'],case_class='changed',expected_returncode=0))
  need(pin(s['positive']['path'])==s['positive']and pin(s['changed']['path'])==s['changed'],'Contract request pin differs');inputs.append(s['changed'])
 p='campaign-code/theory421/review-runtime/requests/fractional-selected-laplace-changed.json';inputs.append(pin(p))
 extras.append(dict(name='safe-quadrature-refusal',command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute','t421-fractional-selected-laplace-checked-v1','--input',p],kind='service',service_id='t421-fractional-selected-laplace-checked-v1',case_class='operational-refusal',expected_returncode=2))
 suite_path='campaign-code/theory417/runtime/native/frozen-cases-v2.json';suite=read(suite_path)['cases']
 tail=['--request','campaign-code/theory417/runtime/native/public-ready-request-v2.json','--goal','campaign-code/theory417/runtime/native/public-ready-goal-v2.json','--execute','--reviewer','Theory421-independent-public-review','--evidence',str((D/'plan-v1.json').relative_to(R)),'--max-steps','2']
 for name,kind in [('quartic-factor1','positive'),('degree10-factor2','changed'),('callback-one','partial'),('changed-factor-ideal','hostile')]:
  case=next(c for c in suite if c['name']==name);path=D/'inputs'/f'{name}.json';put(path,case['given']);inputs.append(pin(path))
  extras.append(dict(name='native-'+name,command=route+['native','--given',str(path.relative_to(R)),*tail,'--checker-budget',str(case['checker_budget'])],kind='native',case_class=kind,expected_status=case['expected_status'],expected_returncode=0))
 extras.extend([dict(name='policy-config-override',command=route+['--c=other.json','info'],kind='guard',expected_returncode=2),dict(name='current-record-inventory',command=['python3','-B',str((D/'public_inventory_v1.py').relative_to(R))],kind='inventory',expected_returncode=0),dict(name='installed-support-counts',command=['/usr/bin/python3.14','-I','-B',str((D/'public_supporting_counts_v1.py').relative_to(R))],kind='support',expected_returncode=0)])
 checked_lines=[shlex.split(l)for l in lines if 'apoly/checked_source_service_qualified.py'in l and ' execute 'in l]
 need({c[c.index('execute')+1]for c in checked_lines}=={s['id']for s in services},'Literal manual must exercise all five current services')
 for cmd in [shlex.split(l)for l in lines]:
  for flag in ('--input','--given','--request','--goal'):
   if flag in cmd:inputs.append(pin(cmd[cmd.index(flag)+1]))
 plan=dict(schema='Theory421IndependentPublicPlan-v1',status='PREPARED-NOT-EXECUTED',root_activation_required=True,automatic_promotions=0,implementation=pin(__file__),manual_input=pin(manual_input),candidate_contracts=pin(CANDIDATES),independent_runtime_review=pin(REVIEW),native_suite=pin(suite_path),input_pins=inputs,helpers=[pin(D/'public_inventory_v1.py'),pin(D/'public_supporting_counts_v1.py')],manual_commands=[dict(name=f'manual-{i+1:02}',literal=l,command=shlex.split(l),expected_returncode=0)for i,l in enumerate(lines)],literal_fenced_commands=len(lines),extra_cases=extras,substantive_research_effort=0,protected_paper_to_execution_effort=0,scope='Fresh changed public configuration/manual/routing validation only. No new mathematical evidence or source-execution effort credit.',inventory_policy='Check all89 selected records and current guard envelopes directly; actual API queries are only the representative literal manual commands.',reason_for_inherited_native_invocations='Changed current configuration and explicit closure gate. Exactly one documented policy-view preparation after root activation.',expected_counts=dict(services=298,retained_service_prefix=293,selected_records=89,Source_rules=427,Source_interfaces=439,native_union_rules=436,native_union_interfaces=443,supporting_rules=24,supporting_interfaces=33,new_native_rules=0,new_native_interfaces=0))
 put(D/'plan-v1.json',plan);print(json.dumps(dict(status=plan['status'],plan=pin(D/'plan-v2.json'))))
def stable():
 need(pin(CONFIG)==CP and pin(MANUAL)==MP,'Frozen public configuration/manual changed');need((R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes(),'Config alias not active');need((R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Manual alias not active')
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
def cleanup_view():
 view=R.parent/'poly_complex-theory421-search-view';receipt=D/'policy-view-cleanup-v1.json'
 if receipt.exists():
  value=read(receipt);need(value['removed']is True and not view.exists(),'Disposable view unexpectedly exists after cleanup');return pin(receipt)
 need(view.is_dir()and not view.is_symlink()and view.parent.resolve()==R.parent.resolve()and view.resolve()!=R,'Exact disposable sibling view required')
 meta=(view/'.policy-search-view.json').read_bytes();m=json.loads(meta)
 need(m['repository']==str(R)and Path(m['directory']).resolve()==view.resolve()and m['configuration']==CONFIG and m['configuration_sha256']==CP['sha256'],'Disposable view metadata differs')
 preparation=read(D/'outputs/manual-01-receipt.json');actual=json.loads(gzip.decompress((R/preparation['output']['path']).read_bytes()))
 need(actual==m and preparation['passed']is True,'View was not created by this review')
 current_policy=pin('AGENTS.md');shutil.rmtree(view);need(not view.exists()and pin('AGENTS.md')==current_policy,'View cleanup changed live policy');stable()
 put(receipt,dict(schema='Theory421DisposablePublicViewCleanup-v1',status='PASS',automatic_promotions=0,directory=str(view),created_by=pin(D/'outputs/manual-01-receipt.json'),metadata_sha256=sha256(meta).hexdigest(),removed=True,live_policy_unchanged=True,public_config_manual_unchanged=True,reason='The literal current manual requires removing the disposable hardlink view before official closure scans. Shared files were never edited.'))
 return pin(receipt)
def run():
 global CP,MP
 plan=read(D/'plan-v2.json');need(plan['implementation']==pin(__file__)and plan['manual_input']==pin(plan['manual_input']['path']),'Plan code/manual changed');need(plan['candidate_contracts']==pin(CANDIDATES)and plan['independent_runtime_review']==pin(REVIEW),'Contract/review changed')
 for p in plan['helpers']+plan['input_pins']+[plan['native_suite']]:need(pin(p['path'])==p,'Plan dependency changed: '+p['path'])
 CP=pin(CONFIG);MP=pin(MANUAL);stable();need((R/MANUAL).read_bytes()==(R/plan['manual_input']['path']).read_bytes(),'Published manual differs from planned input');cfg=read(CONFIG);need(cfg['entrypoint']=='apoly/current_atlas_search_417.py','Wrong current entrypoint')
 registry=read(cfg['checked_source_services']['manifest']['path']);reg=registry['services'];old_registry=read('atlas-deltas/theory420/checked-source-services-v1.json');old=old_registry['services'];by={s['id']:s for s in read(CANDIDATES)['services']}
 need(len(reg)==298 and len(old)==293 and reg[:293]==old and {s['id']for s in reg[293:]}==set(by),'Registry append boundary')
 need(registry['receiver_qualifications']==old_registry['receiver_qualifications']and registry['required_qualification_service_ids']==old_registry['required_qualification_service_ids'],'Inherited service qualifications changed')
 for s in reg[293:]:need({k:v for k,v in s.items()if k!='authority'}=={k:v for k,v in by[s['id']].items()if k!='authority'},'Admitted service changed beyond authority')
 manual=[];extra=[];checked=[];native=[];info=inventory=support=discovery=None;queries=[];corpus=[]
 def service(row,out,sid,kind):
  need(out['automatic_promotions']==0,'Dispatcher authority');inner=out.get('output',{})
  if row['returncode']==0:
   need(out['status']=='checked','Dispatcher service status');need(inner['schema']==by[sid]['output_schema']and inner['automatic_promotions']==0 and inner['native_composable']is False and by[sid]['native_source_port']is False,'Service output authority/schema');need(inner['status']=='PASS','Nested service status')
  else:
   need(out['status']in('rejected','guard-rejected'),'Refusal not rejected')
   if kind=='operational-refusal':
    need(inner.get('status')=='GUARD_REJECTED'and 'bounded precision refusal'in inner.get('reason',''),'Safe quadrature refusal must preserve actual operational reason')
    need('interval'not in inner and 'certificate'not in inner,'Refused quadrature emitted a certificate')
  return dict(row,service_id=sid,case_class=kind,input=pin(row['command'][row['command'].index('--input')+1]),dispatcher_status=out['status'],nested_status=inner.get('status'))
 need('prepare'in plan['manual_commands'][0]['command'],'Literal view preparation must precede dependent commands')
 first=invoke(plan['manual_commands'][0])
 with ThreadPoolExecutor(max_workers=3)as pool:manual_results=[first,*pool.map(invoke,plan['manual_commands'][1:])]
 for case,(row,out)in zip(plan['manual_commands'],manual_results):
  manual.append(row);cmd=case['command']
  if 'apoly/policy_bound_search_417.py'in cmd:
   if 'prepare'in cmd:need(out['only_substitution']=='AGENTS.md','Unexpected prepared view substitution');print('POLICY_VIEW_READY_NO_OFFICIAL_SCAN_UNTIL_REVIEW_FINISHED',flush=True)
   elif 'info'in cmd:info=(row,out)
   elif '--reviewed-only'in cmd:
    ident=cmd[cmd.index('query')+1];matches=unwrap(out)['result']['reviewed_frontier']['matches'];need(matches and matches[0]['id']==ident and matches[0]['exact_address']is True,'Exact reviewed lookup failed');queries.append(dict(row,record_id=ident))
  elif 'apoly/checked_source_service_qualified.py'in cmd:
   if 'execute'in cmd:checked.append(service(row,out,cmd[cmd.index('execute')+1],'changed'))
   else:need(set(by)=={s['id']for s in out['matches']},'New service discovery missing/extra');need(all(s==next(r for r in reg if r['id']==s['id'])for s in out['matches']),'Discovery changed contract');discovery=row
  elif 'apoly/corpus_card_search.py'in cmd:need(out.get('automatic_promotions')==0,'Corpus authority');corpus.append(row)
 # Independent subprocesses are parallel; the sole filesystem-view preparation
 # above has finished. No mutation or shared output name occurs in this batch.
 with ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(invoke,plan['extra_cases']))
 for case,(row,out)in zip(plan['extra_cases'],results):
  extra.append(row);kind=case['kind']
  if kind=='service':checked.append(service(row,out,case['service_id'],case['case_class']))
  elif kind=='native':
   need(out['current_native_admission_checked_before_and_after']is True,'Native admission boundary');inner=unwrap(out)['result']['result'];need(inner['status']==case['expected_status'],'Native status differs')
   if case['case_class']=='partial':need(bool(inner['partial_constructions']),'Missing useful native partial')
   native.append(dict(row,case_class=case['case_class'],terminal_status=inner['status'],actual_checker_calls=inner['checker_calls'],execution_route=out['execution_route']))
  elif kind=='guard':need(out['status']=='rejected','Policy override accepted')
  elif kind=='inventory':need(out['status']=='PASS'and out['selected_count']==89 and out['exact_binding_sets_preserved'],'Inventory mismatch');inventory=(row,out)
  elif kind=='support':need((out['rules'],out['interfaces'],out['checker_calls'])==(24,33,0),'Supporting counts differ');support=(row,out)
 need(all(x is not None for x in(info,inventory,support,discovery))and len(corpus)==2 and queries,'Missing public observations')
 for sid in by:need({'positive','changed','hostile'}<={r['case_class']for r in checked if r['service_id']==sid},'Missing service positive/changed/hostile coverage: '+sid)
 need(sum(r['case_class']=='operational-refusal'for r in checked)==1,'Actual safe refusal missing')
 observed=unwrap(info[1])['result'];ext=observed['native_principal_product_extension'];need((ext['inherited_Source_rules'],ext['inherited_Source_interfaces'],ext['current_entrypoint_rule_union'],ext['current_entrypoint_interface_union'])==(427,439,436,443),'Native union counts')
 pub=read('theory421-scoped-math-publication-v1.json');counts=inventory[1]['library_counts'];need(counts==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending']),'Publication/library counts differ');need(observed['reviewed_frontier']['records']==counts['total'],'Info/library count differs');need((pub['new_native_rules'],pub['new_native_interfaces'])==(0,0),'Unexpected native additions');stable()
 cleanup=cleanup_view()
 result=dict(schema='Theory421ActualCurrentPublicReview-v1',status='PASS',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,current_configuration=CP,current_manual=MP,literal_fenced_commands=len(manual),manual_commands=manual,checked_invocations=checked,checked_services_discovered=len(reg),reviewed_library=counts,current_info=info[0],service_discovery=discovery,native_entrypoint=cfg['entrypoint'],inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=436,current_entrypoint_interface_union=443,new_native_rules=0,new_native_interfaces=0,local_PrincipalProduct417_supporting_engine_rules=24,local_PrincipalProduct417_supporting_engine_interfaces=33,native_invocations=native,supporting_engine_observation=support[0],selected_record_observation=inventory[0],selected_records=inventory[1]['selected_records'],selected_record_count=89,exact_selected_API_queries=len(queries),all89_current_records_directly_verified=True,current_receiver_qualification_count=inventory[1]['current_receiver_qualification_count'],all_selected_current_records_and_guards_equal=True,exact293_service_prefix_preserved=True,inherited_service_qualifications_preserved=True,exact_successor_binding_sets_preserved=True,reviewed_query_observations=queries,corpus_observations=corpus,extra_invocations=extra,plan=pin(D/'plan-v2.json'),implementation=pin(__file__),independent_candidate_runtime_review=pin(REVIEW),actual_literal_policy_prepare_and_run=True,policy_view_preparations=1,policy_view_cleanup=cleanup,policy_view_removed_after_validation=True,aliases_mutated=False,atlas_mutated=False,substantive_research_effort=0,protected_paper_to_execution_effort=0,limitations=['Changed public configuration/manual/routing validation supplies no new mathematical proof or training sample.','Five current services are separately callable checked instances, with no new native rules or interfaces. Other selected record callable metadata is not inferred to be registry admission.','The fractional service remains operationally partial even inside its parameter box; the actual bounded-quadrature refusal has no interval certificate.','Postactivation native calls are bounded controls for changed wiring; inherited mathematics is not promoted again.','Direct complete inventory verifies all89 records; only representative exact-address query calls are claimed.','Root campaign closure and the five-campaign goal closure remain separate.'])
 put(D/'review-v1.json',result);print(json.dumps(dict(status='PASS',review=pin(D/'review-v1.json'),manual_commands=len(manual),service_calls=len(checked),native_calls=len(native),representative_queries=len(queries))))
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('action',choices=['prepare','run']);a.add_argument('--manual-input');a.add_argument('--root-activated',action='store_true');args=a.parse_args()
 if args.action=='prepare':need(bool(args.manual_input),'Exact manual input path required');prepare(args.manual_input)
 else:need(args.root_activated,'Explicit root activation required');run()

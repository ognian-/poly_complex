"""Actual Theory396 publication checks; artifacts stay here except one explicit isolated policy view."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import argparse,gzip,json,os,re,shlex,signal,subprocess,sys,time
R=Path(__file__).resolve().parents[3]
def pin(path):
 p=Path(path);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):
 p=Path(path);return json.loads((p if p.is_absolute() else R/p).read_text())
A=Path(__file__).resolve().parent
CONFIG='theory396-search-current-v1.json'
MANUAL='theory396-search-manual-v1.md'
SELECTED='campaign-code/theory396/root/selected-records-input-v3.json'
ENV=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')

def need(ok,why):
 if not ok:raise ValueError(why)
def save(name,value,raw=False):
 p=A/name;p.parent.mkdir(parents=True,exist_ok=True)
 data=value if raw else (json.dumps(value,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
 need(len(data)<100_000_000,'Artifact byte cap')
 if p.exists():need(p.read_bytes()==data,'Immutable output changed: '+name)
 else:p.write_bytes(data)
 return pin(p)
def commands(text):
 result=[]
 for block in re.findall(r'```(?:bash|sh|shell)\n(.*?)```',text,re.S):
  for raw in block.splitlines():
   line=raw.strip()
   if not line or line.startswith('#'):continue
   argv=shlex.split(line)
   need(argv[0]in ['python3','./campaign-code/theory361/run-python.sh']and not any(s in argv for s in ['|','||','&&',';','>','<']),'Unreviewed shell syntax')
   result.append(dict(command=line,actual_argv=argv))
 return result
def prepare():
 manual='campaign-code/theory396/root/manual-input-v1.md'
 selected=read(SELECTED)['records'];need(len(selected)==74,'Expected74 selected clauses')
 frozen=commands((R/manual).read_text());need(len(frozen)==13,'Expected13 literal manual commands')
 native=[]
 given=read('campaign-code/theory389/root/native-probes/positive-given-v1.json')
 request=read('campaign-code/theory389/root/native-probes/positive-request-v1.json')
 goal=read('campaign-code/theory389/root/native-probes/positive-goal-v1.json')
 for kind,budget,status in [('positive',3,'constructed'),('changed',3,'constructed'),('partial',2,'budget-stop'),('hostile',3,'no-certificate')]:
  data=json.loads(json.dumps(given))
  if kind=='changed':data[0]['value']['a'],data[0]['value']['b']=data[0]['value']['b'],data[0]['value']['a']
  if kind=='hostile':data[0]['value']['a']='0'
  native.append(dict(case_class=kind,checker_budget=budget,expected_status=status,given=save('native-'+kind+'-given-v1.json',data),request=save('native-'+kind+'-request-v1.json',request),goal=save('native-'+kind+'-goal-v1.json',goal)))
 plan=dict(schema='Theory396ActivationPlan-v1',status='PREPARED-NOT-EXECUTED',manual_draft=pin(manual),selected=pin(SELECTED),commands=frozen,native_cases=native,exact_query_ordinals=[74,63,71,2,23,7],exact_query_ids=[next(r['id']for r in selected if r['ordinal']==n)for n in [74,63,71,2,23,7]],all_selected_discovery_and_record_integrity=True,authorized_policy_view_directory=str(R.parent/'poly-complex-theory396-runtime-activation-v1'),automatic_promotions=0)
 plan['selected_at_plan_is_historical']=True;plan['execution_selected_role']='selected_records in root/input-versions-v1.json';save('prepared-plan-v2.json',plan);print('Prepared13 manual commands,6 exact anchors,4 native controls; activation required.')

def run(name,argv,expected=0):
 path=A/(name+'-output-v1.json.gz')
 if path.exists():
  start=read(str((A/'start-v1.json').relative_to(R)))
  need(pin(CONFIG)==start['configuration']and pin(MANUAL)==start['manual'],'Same activated run snapshots changed')
  saved=json.loads(gzip.decompress(path.read_bytes()));need(saved['command']==argv and saved['returncode']==expected,'Same-run raw invocation differs')
 else:
  start_time=time.monotonic();p=subprocess.Popen(argv,cwd=R,env=ENV,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
  try:out,err=p.communicate(timeout=300)
  except subprocess.TimeoutExpired:
   os.killpg(p.pid,signal.SIGTERM)
   try:out,err=p.communicate(timeout=3)
   except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);out,err=p.communicate()
   save(name+'-timeout-v1.json',dict(command=argv,timeout_seconds=300,stdout=out,stderr=err,mathematical_no_path_claim=False,automatic_promotions=0));raise
  saved=dict(command=argv,returncode=p.returncode,stdout=out,stderr=err,seconds=time.monotonic()-start_time)
  save(name+'-output-v1.json.gz',gzip.compress((json.dumps(saved,sort_keys=True,indent=2)+'\n').encode(),mtime=0),True)
 row=dict(name=name,command=argv,returncode=saved['returncode'],expected_returncode=expected,output=pin(path),passed=saved['returncode']==expected)
 need(row['passed'],'Actual CLI exit differs: '+name+': '+saved['stderr'][:400])
 value=json.loads(saved['stdout']if saved['stdout'].strip()else saved['stderr'])
 print(name,'PASS',flush=True);return row,value

def execute():
 global SELECTED
 plan=read(str((A/'prepared-plan-v2.json').relative_to(R)))
 for name in ['manual_draft','selected']:need(pin(plan[name]['path'])==plan[name],'Frozen historical plan input changed')
 role_map=read('campaign-code/theory396/root/input-versions-v1.json')
 need(role_map['root_adjudicated']is True and role_map['automatic_promotions']==0,'Final root input map required')
 selected_role=role_map['inputs']['selected_records'];need(pin(selected_role['path'])==selected_role,'Current selected role pin changed')
 SELECTED=selected_role['path']
 need((R/CONFIG).is_file()and(R/MANUAL).is_file(),'Theory396 publication not present')
 cfg=read(CONFIG);pub=read('theory396-scoped-math-publication-v1.json')
 need((R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes()and(R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Actual396 aliases not activated')
 need(cfg['immutable_configuration']==CONFIG and cfg['immutable_manual']==MANUAL,'Current version mismatch')
 need(commands((R/MANUAL).read_text())==plan['commands'],'Published literal manual changed')
 sys.path.insert(0,str(R/'apoly'))
 import checked_source_service as core
 import checked_source_service_qualified as dispatcher
 loaded=dispatcher.load(str(R/'search-current.json'));services,_,spec,quals=loaded
 old=read('atlas-deltas/theory395/checked-source-services-v1.json')['services']
 need(len(services)==195 and services[:192]==old,'Published service prefix changed')
 candidate_rows=read('campaign-code/theory396/root/candidate-service-contracts-v3.json')['services']
 for current,candidate in zip(services[192:],candidate_rows):
  need(set(current)==set(candidate),'Unexpected new service contract field change')
  need(all(current[k]==candidate[k]for k in candidate if k!='authority'),'Checked implementation/guard contract changed')
  need(current['authority']=='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.','Current service authority display differs from root decision')
 selected=read(SELECTED)['records'];byid={r['id']:r for r in selected}
 need(len(selected)==74 and [next(r['id']for r in selected if r['ordinal']==n)for n in plan['exact_query_ordinals']]==plan['exact_query_ids'],'Current selection changed planned query identities')
 start=save('start-v1.json',dict(configuration=pin(CONFIG),manual=pin(MANUAL),entrypoint=pin(cfg['entrypoint']),wrapper=pin('apoly/policy_bound_search_393.py'),registry=spec['manifest'],admission=spec['admission'],selected=pin(SELECTED),publication=pin('theory396-scoped-math-publication-v1.json'),current_data={k:pin(v)for k,v in cfg['data'].items()},automatic_promotions=0))
 def manual(task):
  i,command=task;row,value=run('manual-'+str(i),command['actual_argv'])
  row.update(command=command['command'],actual_argv=command['actual_argv'],literal_fenced_command=True)
  need(value.get('automatic_promotions')==0,'Manual output authority')
  if 'configuration'in value:need(value['configuration']['sha256']==pin(CONFIG)['sha256'],'Manual alias config differs')
  if 'statement_proposal_v1.py'in command['command']:
   need(value['proposal_only']is True and value['native_execution']is False and value['all_current_qualifications_retained']is True,'Statement helper boundary')
   row.update(current_helper_recipe=True,full_qualified_records_retained=True,proposal_only=True)
  return row,value
 with ThreadPoolExecutor(max_workers=2)as pool:manual_values=list(pool.map(manual,enumerate(plan['commands'])))
 manuals=[r for r,v in manual_values]
 info_row,info=manual_values[0];need(info['command']=='info'and info['data']==cfg['data'],'Current info mode/data')
 frontier=info['result']['reviewed_frontier'];nativeinfo=info['result']['native_composition_extension']
 library=json.loads(core.read_pin(cfg['reviewed_frontier']['manifest']))
 records=[r for lib in library['libraries']for r in json.loads(core.read_pin(lib['records']))['records']]
 counts=dict(total=len(records),scoped_results=sum(r['record_kind']=='scoped-result'for r in records),pending_questions=sum(r['record_kind']=='pending-question'for r in records))
 need(counts==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending']),'Library counts differ')
 need(counts==dict(total=1505,scoped_results=1260,pending_questions=245),'Expected396 totals')
 need(frontier['records']==1505 and set(frontier['ids'])=={r['id']for r in records},'Current info inventory incomplete')
 record_byid={r['id']:r for r in records};need(set(byid)<=set(record_byid),'Missing selected IDs')
 for ident,expected in byid.items():
  rec=record_byid[ident]
  for key in ['statement','actual_receiver','remaining_operand','guards','authority_class','full_parent_closed','native_composable']:need(rec[key]==expected[key],'Published selected field differs: '+ident+':'+key)
 need([nativeinfo[k]for k in ['inherited_rules','inherited_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union']]==[427,439,430,440],'Native route counts changed')
 base=['./campaign-code/theory361/run-python.sh',cfg['entrypoint']]
 queries=[]
 for ordinal,ident in zip(plan['exact_query_ordinals'],plan['exact_query_ids']):
  row,value=run('exact-record-'+str(ordinal),base+['query',ident,'--reviewed-only','--limit','1'])
  match=value['result']['reviewed_frontier']['matches'][0]
  need(match['id']==ident and match['exact_address']is True,'Exact current ID query failed')
  for key in ['statement','actual_receiver','remaining_operand','guards','authority_class']:need(match['record'][key]==byid[ident][key],'Current query field mismatch')
  row.update(query=ident,ordinal=ordinal,corrected_current_record=True);queries.append(row)
 listrow,discovered=run('service-discovery',['python3','apoly/checked_source_service_qualified.py','list'])
 need({r['id']for r in discovered['matches']}=={r['id']for r in services},'Service discovery inventory differs')
 checked=[]
 for service in services[192:]:
  for kind in ['positive','changed','hostile']:
   ref=service[kind+'_example'];row,value=run('service-'+service['id']+'-'+kind,['python3','apoly/checked_source_service_qualified.py','execute',service['id'],'--input',ref['path']],2 if kind=='hostile'else 0)
   need(value['service']==service['id']and value['schema']=='CheckedSourceServiceInvocation-v2'and value['status']==('guard-rejected'if kind=='hostile'else'checked'),'Published service outcome')
   need(value['configuration']['sha256']==pin(CONFIG)['sha256']and value['automatic_promotions']==0 and value['native_source_port']is False,'Service config/authority')
   row.update(service_id=service['id'],case_class=kind,input=ref);checked.append(row)
 native=[]
 for c in plan['native_cases']:
  argv=base+['native','--given',c['given']['path'],'--request',c['request']['path'],'--goal',c['goal']['path'],'--execute','--reviewer','Theory396-runtime-integration-review','--evidence',start['path'],'--checker-budget',str(c['checker_budget']),'--max-steps','3']
  row,value=run('native-'+c['case_class'],argv);res=value['result']['result']
  need(res['status']==c['expected_status']and res['checker_calls']<=c['checker_budget'],'Native result/budget mismatch')
  if c['case_class']=='partial':need(res['checker_calls']==2 and res['result']is None and res['certificate']is None and len(res['partial_constructions'])==2,'Partial construction guard')
  if c['case_class']=='hostile':need(res['checker_calls']==1 and res['result']is None,'Native hostile shape guard')
  row.update(case_class=c['case_class'],input=c['given'],checker_calls=res['checker_calls'],result_status=res['status']);native.append(row)
 view=plan['authorized_policy_view_directory']
 viewsetup,prepared=run('policy-view-prepare',['python3','apoly/policy_bound_search_393.py','prepare','--directory',view,'--config',CONFIG])
 viewrow,observed=run('policy-view-info',['python3','apoly/policy_bound_search_393.py','run','--directory',view,'--','info'])
 need(observed['view']==prepared and observed['historical_verifiers_unmodified']is True and observed['returncode']==0,'Policy-view before/after verification failed')
 need(observed['result']['configuration']['sha256']==pin(CONFIG)['sha256'],'Policy-view current routing changed')
 initial=read(str((A/'start-v1.json').relative_to(R)))
 for key in ['configuration','manual','entrypoint','wrapper','registry','admission','selected','publication']:need(pin(initial[key]['path'])==initial[key],'Changed activation pin: '+key)
 need(dispatcher.load(str(R/'search-current.json'))==loaded,'Service policy changed during execution')
 need((R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes()and(R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Current aliases changed')
 report=dict(schema='Theory396ActualCurrentPublicReview-v1',status='PASS',authority='Actual postactivation public CLI checks by the same independent runtime/trajectory reviewer in a subsequent integration role; root owns mathematical admission and this is not a fresh blind mathematical review.',current_configuration=initial['configuration'],current_manual=initial['manual'],current_data=cfg['data'],native_entrypoint=cfg['entrypoint'],current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,inherited_Source_rules=427,inherited_Source_interfaces=439,local_Euler_supporting_engine_rules=25,local_Euler_supporting_engine_interfaces=33,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,checked_services_discovered=195,reviewed_library=counts,all_selected_ids_discovered=True,all_selected_records_equal_admitted_fields=True,all_selected_ids_exactly_retrieved=False,exact_cli_query_ordinals=[74,63,71,2,23,7],checked_invocations=checked,native_invocations=native,manual_commands=manuals,literal_fenced_commands=len(manuals),retrieval_invocations=queries,current_info=info_row,service_discovery=listrow,authorized_policy_view=dict(directory=view,setup=viewsetup,info=viewrow,only_substitution='AGENTS.md',scope='Actual396 info routing with unchanged historical verifier; no Source proof replay.'),start_pins=start,current_selected_role=selected_role,role_map=pin('campaign-code/theory396/root/input-versions-v1.json'),planning_selected_historical=plan['selected'],selected=pin(SELECTED),publication=pin('theory396-scoped-math-publication-v1.json'),implementation=pin(__file__),automatic_promotions=0,aliases_mutated=False,implementations_mutated=False,goal_scope_achieved=False,limitations=['Exact CLI search was sampled at the six current guard-sensitive anchors; all74 published selected records were compared field-for-field and discovered by actual info.','All13 literal fenced manual recipes executed under actual396 aliases; no inherited command result was substituted.','Native Euler controls test current routing and budget/guard handling without replaying unrelated historical mathematics.','195 separately callable services do not alter native430/440 or close any benchmark gate.'])
 save('review-v1.json',report)
 pins=[pin(p)for p in sorted(A.rglob('*'))if p.is_file()and '__pycache__'not in p.parts and p.name!='seal-v1.json']
 save('seal-v1.json',dict(schema='Theory396PublicActivationSeal-v1',files=pins,status='PASS',automatic_promotions=0))
 print('PASS actual396 activation:',len(manuals),'manual recipes,9 service cases,4 native controls,6 exact current guard queries,1505 written records.')

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--prepare',action='store_true');ap.add_argument('--execute',action='store_true');args=ap.parse_args()
 need(args.prepare!=args.execute,'Choose prepare or execute');prepare()if args.prepare else execute()

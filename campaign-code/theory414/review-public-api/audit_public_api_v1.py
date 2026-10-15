"""Actual postactivation414 API/manual checks, writing only reviewer receipts.

Adapted from the413 audit for the changed default configuration, eight admitted
services and lossless ledger reader. Execution waits for root activation.
"""
from pathlib import Path
from hashlib import sha256
import collections,gzip,json,os,re,shlex,subprocess,sys,time

D=Path(__file__).resolve().parent;ROOT=D.parents[2];C='campaign-code/theory414/'
CONFIG='theory414-search-current-v1.json';MANUAL='theory414-search-manual-v1.md';OUT=D/'public-api-output-v1'
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():assert p.read_bytes()==b,'Frozen '+str(p)
 else:p.write_bytes(b)
def dump(p,x):freeze(p,(json.dumps(x,indent=2,sort_keys=True)+'\n').encode())
def need(ok,msg):
 if not ok:raise AssertionError(msg)
def stable():
 need(pin(CONFIG)==cfgpin and pin(MANUAL)==manualpin,'frozen current snapshots changed')
 need((ROOT/'search-current.json').read_bytes()==(ROOT/CONFIG).read_bytes()and(ROOT/'search-manual.md').read_bytes()==(ROOT/MANUAL).read_bytes(),'live aliases differ')
def invoke(name,command,expected=0,timeout=120,**metadata):
 stable();rp=OUT/(name+'-receipt.json')
 inputs={flag:pin(command[command.index(flag)+1])for flag in ['--input','--given','--request','--goal']if flag in command}
 registry=pin(cfg['checked_source_services']['manifest']['path'])
 if rp.exists():
  r=read(rp);need(r['command']==command and r['configuration']==cfgpin and r['returncode']==expected and r.get('manual')==manualpin and r.get('command_input_pins')==inputs and r.get('registry')==registry,'cached exact receipt differs')
  for k in ['output','stderr']:need(pin(r[k]['path'])==r[k],'receipt pin differs')
  ob=gzip.decompress((ROOT/r['output']['path']).read_bytes());eb=gzip.decompress((ROOT/r['stderr']['path']).read_bytes())
 else:
  t=time.monotonic();p=subprocess.run(command,cwd=ROOT,capture_output=True,timeout=timeout,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'));elapsed=time.monotonic()-t;ob,eb=p.stdout,p.stderr
  of,ef=OUT/(name+'-stdout.gz'),OUT/(name+'-stderr.gz');freeze(of,gzip.compress(ob,mtime=0));freeze(ef,gzip.compress(eb,mtime=0))
  r=dict(name=name,command=command,configuration=cfgpin,manual=manualpin,command_input_pins=inputs,registry=registry,returncode=p.returncode,expected_returncode=expected,output=pin(of),stderr=pin(ef),elapsed_seconds=elapsed,passed=p.returncode==expected,automatic_promotions=0,environment_override={'PYTHONDONTWRITEBYTECODE':'1'},**metadata);dump(rp,r)
 need(r['returncode']==expected,(name,r['returncode'],eb[:600]));stable();print(name,r['returncode'],flush=True)
 return r,json.loads(ob or eb)

if __name__=='__main__':
 need(sys.argv[1:]==['--activated'], 'Await explicit root activation confirmation; pass --activated only afterward')
 cfgpin=pin(CONFIG);manualpin=pin(MANUAL);cfg=read(CONFIG);stable();pub=read('theory414-scoped-math-publication-v1.json');selection=read(C+'root/selected-records-input-v2.json')['records']
 contracts=read(C+'review-runtime/candidate-service-contract-proposals-v1.json')['services'];byid={s['id']:s for s in contracts};reg=read(cfg['checked_source_services']['manifest']['path']);old=read(read('theory413-search-current-v1.json')['checked_source_services']['manifest']['path'])
 need(len(old['services'])==255 and reg['services'][:255]==old['services']and len(reg['services'])==263,'registry append');admitted_authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
 root_services=read(C+'root/candidate-service-contracts-v1.json')['services'];expected_services=[dict(r,authority=admitted_authority)for r in root_services];need(reg['services'][255:]==expected_services,'exact root-admitted service suffix with sole authorized authority change')
 text=(ROOT/MANUAL).read_text();commands=[]
 for block in re.findall(r'```bash\n(.*?)\n```',text,re.S):
  joined=block.replace('\\\n',' ')
  commands += [line.strip()for line in joined.splitlines()if line.strip()and not line.lstrip().startswith('#')]
 need(len(commands)>0,'literal recipes absent');plan=dict(schema='Theory414IndependentPublicProbePlan-v1',automatic_promotions=0,configuration=cfgpin,manual=manualpin,literal_commands=commands,service_ids=list(byid),native_case_classes=['positive','changed','partial','hostile'],scope='Changed414 configuration routing and actual new services; no unchanged mathematical proof credit.')
 dump(D/'public-probe-plan-v1.json',plan);manual=[];calls=[];info=None;discovery=None;ledger_receipt=None;default_info=None
 def servicecheck(receipt,result,s,kind):
  expected=2 if kind=='hostile'else 0;need(result['status']==('guard-rejected'if expected else'checked')and result['automatic_promotions']==0,'public dispatcher status')
  need(result['service']==s['id']and result['native_source_port']is False and result['atlas_mutated']is False,'service authority');need(result['configuration']['sha256']==cfgpin['sha256'],'service configuration')
  if expected==0:need(result['output']['schema']==s['output_schema'] and result['output']['automatic_promotions']==0,'nested actual result')
  return dict(receipt,service_id=s['id'],case_class=kind,input=pin(receipt['command'][receipt['command'].index('--input')+1]))
 for i,line in enumerate(commands):
  command=shlex.split(line);r,out=invoke('manual-'+str(i),command,timeout=360,literal_command=line,literal_fenced_command=True);manual.append(r)
  if 'info' in command:
   info=(r,out)
   if '--config' not in command:
    need(out['result']['reviewed_frontier']['records']==3020,'actual default configuration library')
    default_info=r
  if 'checked_source_service_qualified.py'in' '.join(command):
   if 'execute'in command:
    sid=command[command.index('execute')+1];calls.append(servicecheck(r,out,byid[sid],'positive'))
   else:discovery=(r,out);need({s['id']for s in out['matches']}==set(byid),'exact eight new service discovery')
  if '--reviewed-only'in command:
   ident=command[command.index('query')+1];need(out['result']['reviewed_frontier']['matches'][0]['id']==ident,'manual literal address')
  if 'compact_ledger_events_v1.py' in ' '.join(command):
   need(command[command.index('--sequence')+1]=='3862','documented414 first attempt sequence')
   proposal=read(C+'root/ledger-append-proposal-v1.json')
   expected=next(e for e in proposal['events'] if e['sequence']==3862)
   need(out==expected and out['event']=='attempt' and out['automatic_promotions']==0,'actual manual event expands to exact original full row')
   ledger_receipt=dict(r,full_proposal=pin(C+'root/ledger-append-proposal-v1.json'),sequence=3862,exact_expanded_event_matches=True)
 need(ledger_receipt is not None,'lossless ledger literal recipe missing')
 need(default_info is not None,'literal actual default configuration info recipe missing')
 for s in contracts:
  kinds=([] if any(c['service_id']==s['id']and c['case_class']=='positive'for c in calls)else['positive'])+['changed','hostile']
  for kind in kinds:
   command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute',s['id'],'--input',s[kind]['path']];r,out=invoke(s['family']+'-'+kind,command,2 if kind=='hostile'else 0,s['timeout_seconds']+60);calls.append(servicecheck(r,out,s,kind))
 # Public route must preserve checked but incomplete product/bit-prefix outputs.
 for family,request_path,status,absent in [
  ('multiplication',C+'review-runtime/requests/multiplication-bounded-prefix-backend.json','BUDGET_EXHAUSTED','value'),
  ('fairbit',C+'review-runtime/requests/fairbit-incomplete-rejected-prefix-backend.json','NEEDS_MORE_BITS','left_vertex')]:
  s=next(s for s in contracts if s['family']==family)
  command=['python3','-B','apoly/checked_source_service_qualified.py','execute',s['id'],'--input',request_path]
  r,out=invoke(family+'-literal-partial-default-route',command,0,s['timeout_seconds']+60,default_configuration_route=True)
  calls.append(servicecheck(r,out,s,'partial'))
  need(out['output']['status']==status and absent not in out['output'],'literal incomplete output was promoted')
 # Actual public strict parser rejects a duplicate before invoking any service.
 s=next(s for s in contracts if s['family']=='principal')
 attack=C+'runtime/requests/principal-duplicate-v1.json'
 command=['python3','-B','apoly/checked_source_service_qualified.py','execute',s['id'],'--input',attack]
 r,out=invoke('principal-duplicate-public-default-route',command,2,60,default_configuration_route=True)
 need(out['status']=='rejected' and out['automatic_promotions']==0 and 'Duplicate input key' in out['reason'],'public duplicate parser guard')
 calls.append(dict(r,service_id=s['id'],case_class='hostile',input=pin(attack),pre_dispatch_rejection=True))
 native=[]
 for kind,given,budget,code in [('positive','positive-given-v1.json',3,0),('changed','changed-given-v1.json',3,0),('partial','partial-given-v1.json',2,0),('hostile','hostile-source-sort-given-v1.json',3,2)]:
  base='campaign-code/theory408/review-runtime/native/inputs/';command=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config',CONFIG,'native','--given',base+given,'--request',base+'euler-request-v1.json','--goal',base+'euler-goal-v1.json','--execute','--reviewer','Theory414-postactivation-independent-public-review','--evidence','campaign-code/theory389/root/native-composition-admission-v1.json','--checker-budget',str(budget),'--max-steps','3']
  r,out=invoke('native-'+kind,command,code,180,case_class=kind,scope='Changed current configuration route and guard regression; no new mathematical credit.')
  if kind=='hostile':need(out['status']=='rejected'and out['automatic_promotions']==0,'native hostile guard');actual=0
  else:
   z=out['result']['result'];need(z['status']==('budget-stop'if kind=='partial'else'constructed')and z['checker_calls']==budget and z['automatic_promotions']==0,'native result');actual=z['checker_calls']
  native.append(dict(r,actual_checker_calls=actual))
 supportcommand=['./campaign-code/theory361/run-python.sh','-c',"import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;e=engine([]);e._verify();print(json.dumps({'rules':len(e._rules),'interfaces':len(e._interfaces)}))"]
 support,sc=invoke('supporting-counts',supportcommand);need(sc=={'rules':25,'interfaces':33},'actual supporting counts')
 # Review all89 actual current backend records and the50 unchanged required projections.
 sys.path.insert(0,str(ROOT/'apoly'));from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
 owner=QualifiedReviewedFrontier(cfg)
 try:
  actual={r['id']:r for r in owner._records};need(len(actual)==len(owner._records)==pub['cumulative_reviewed_records'],'reviewed library unique count');kinds=collections.Counter(r.get('record_kind')for r in owner._records)
  for row in selection:need(actual[row['id']]==row and owner.current_view(row)==row,'selected row/guards unchanged '+row['id'])
  qref=cfg['reviewed_frontier']['current_receiver_qualifications'];qs=read(qref['path'])['qualifications'];need(len(qs)==50 and len({q['record_id']for q in qs})==50,'50 qualifications')
  prior=read(read('theory413-search-current-v1.json')['reviewed_frontier']['current_receiver_qualifications']['path'])['qualifications']
  need(len(prior)==50 and qs==prior,'all50 inherited qualification objects preserved exactly')
  updated=[];new_ids=[]
  need(set(cfg['reviewed_frontier']['required_qualification_record_ids'])=={q['record_id']for q in qs},'mandatory qualification IDs');views=[]
  for q in qs:
   raw=actual[q['record_id']];view=owner.current_view(raw);need(sha256(canonical(raw)).hexdigest()==q['historical_record_sha256'],'historical record hash')
   need(view['statement']==q['current_statement'] and view['guards']==q['current_guards'],'current statement and guard precedence')
   need(view['historical_statement']==raw['statement'] and view['historical_guards']==raw['guards'],'historical fields unchanged')
   need(view['remaining_operand']==q.get('current_remaining_operand',q.get('retained_residual',raw.get('remaining_operand'))),'current residual precedence')
   need(view.get('next_exact_test')==q.get('current_next_exact_test',raw.get('next_exact_test')),'current next-test precedence')
   stablekeys=['record_kind','full_parent_closed','native_ports','semantic_executable','automatic_promotions']
   if 'current_local_status' not in q:stablekeys+=['status','original_completion_tests_pending']
   else:need(q in prior and q['current_local_status']=='completed-local-test'and view['status']=='completed-local-test'and view['original_completion_tests_pending']is False,'only inherited admitted local completion')
   for key in stablekeys:need(view.get(key)==raw.get(key),'qualification changed authority')
   views.append(dict(record_id=q['record_id'],historical_record_sha256=q['historical_record_sha256'],current_remaining_operand=view['remaining_operand'],current_next_exact_test=view.get('next_exact_test'),current_statement=view['statement'],current_guards=view['guards']))
  owner.verify()
 finally:owner.close()
 # Derive library classes from actual stored rows; qualified local status is separate.
 counts=dict(total=len(actual),scoped_results=kinds['scoped-result'],pending_questions=len(actual)-kinds['scoped-result']);need(counts==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending'])==dict(total=3020,scoped_results=2775,pending_questions=245),'actual library class counts')
 ext=info[1]['result']['native_composition_extension'];need(ext['inherited_rules']==427 and ext['inherited_interfaces']==439 and ext['current_entrypoint_rule_union']==430 and ext['current_entrypoint_interface_union']==440,'actual native info counts')
 need(info[1]['result']['reviewed_frontier']['records']==counts['total'],'actual public info count');stable()
 fieldreview=dict(schema='Theory414IndependentCurrentFieldReview-v1',status='PASS',automatic_promotions=0,configuration=cfgpin,selected_records=pin(C+'root/selected-records-input-v2.json'),selected_count=89,qualification_manifest=qref,qualifications=views,qualification_count=50,prior_qualification_objects_unchanged=50,cumulatively_updated_qualification_ids=updated,new_qualified_ids=new_ids,native_authority_added=False)
 dump(D/'current-fields-review-v1.json',fieldreview)
 result=dict(schema='Theory414ActualCurrentPublicReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,authority='Actual independent postactivation public receipts; root adoption remains separate.',aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,current_configuration=cfgpin,current_manual=manualpin,literal_fenced_commands=len(commands),manual_commands_executed_here=len(manual),manual_commands=manual,checked_invocations=calls,checked_services_discovered=len(reg['services']),reviewed_library=counts,current_info=info[0],service_discovery=discovery[0],native_entrypoint=cfg['entrypoint'],inherited_Source_rules=ext['inherited_rules'],inherited_Source_interfaces=ext['inherited_interfaces'],current_entrypoint_rule_union=ext['current_entrypoint_rule_union'],current_entrypoint_interface_union=ext['current_entrypoint_interface_union'],local_Euler_supporting_engine_rules=sc['rules'],local_Euler_supporting_engine_interfaces=sc['interfaces'],new_native_rules=0,new_native_interfaces=0,native_invocations=native,supporting_engine_observation=support,current_required_qualification_count=50,current_fields=pin(D/'current-fields-review-v1.json'),all_selected_records_equal_exact_root_selection=True,all_selected_current_guards_compared=True,all50_current_statement_guard_projections_compared=True,all_selected_ids_exactly_retrieved=False,all_selected_ids_present_in_verified_owner=True,inherited_255_rows_exactly_preserved=True,independent_service_review=pin(C+'review-runtime/advisory-review-v1.json'),execution_plan=pin(D/'public-probe-plan-v1.json'),publication=pin('theory414-scoped-math-publication-v1.json'),implementation=pin(__file__),aliases_mutated=False,implementations_mutated=False,ranking_gain_claimed=False,goal_scope_achieved=False,limitations=[str(sum('--reviewed-only' in shlex.split(line) for line in commands))+' exact record addresses were queried publicly; all89 mathematical records and guards were compared in the actual verified backend. No claim of89 separate lexical queries.','Corpus and optional ranker commands are operational recipe checks, not new literature execution or ranking-gain evidence.','Native regression uses the changed414 configuration; it supplies no new mathematical proof or new native port.','Root adoption and official full commitment/closure validation remain separate.'])
 result.update(default_current_info=default_info,actual_default_config_route_verified=True,
               literal_ledger_expansion=ledger_receipt,original_prefix_unchanged_by_audit=True,
               separate_literal_partial_responses_checked=2,strict_public_duplicate_key_rejected=True,
               inherited_qualification_objects_exactly_preserved=True)
 dump(D/'public-api-review-v1.json',result);print(json.dumps(dict(status='PASS',literal_manual_commands=len(commands),checked_service_calls=len(calls),native_calls=len(native),qualifications=50,selected_records=89)),flush=True)

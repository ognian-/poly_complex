"""Actual first public Theory415 validation; run only after explicit activation.

Writes reviewer receipts and the documented fresh sibling policy view. It does
not mutate root admissions, current aliases, primary evidence or implementation.
"""
from pathlib import Path
from hashlib import sha256
import collections,gzip,json,os,re,shlex,subprocess,sys,time
R=Path.cwd();D=Path(__file__).resolve().parent;O=D/'outputs-v1';C='campaign-code/theory415/'
CONFIG='theory415-search-current-v1.json';MANUAL='theory415-search-manual-v1.md'
def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():assert p.read_bytes()==b,'Frozen output differs: '+str(p)
 else:p.write_bytes(b)
def dump(p,x):freeze(p,(json.dumps(x,indent=2,sort_keys=True)+'\n').encode())
def need(ok,msg):
 if not ok:raise AssertionError(msg)
def stable():
 need(pin(CONFIG)==cp and pin(MANUAL)==mp,'Published snapshots changed')
 need((R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes()and(R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Current aliases differ from publication')
def invoke(name,command,expected=0,timeout=240,**metadata):
 stable();rp=O/(name+'-receipt.json')
 inp={k:pin(command[command.index(k)+1])for k in ('--input','--given','--request','--goal')if k in command and command[command.index(k)+1]!='-'}
 if rp.exists():
  receipt=read(rp);need(receipt['command']==command and receipt['configuration']==cp and receipt['manual']==mp and receipt['command_input_pins']==inp and receipt['returncode']==expected,'Existing receipt differs')
  for k in ('output','stderr'):need(pin(receipt[k]['path'])==receipt[k],'Existing output changed')
  ob=gzip.decompress((R/receipt['output']['path']).read_bytes());eb=gzip.decompress((R/receipt['stderr']['path']).read_bytes())
 else:
  start=time.monotonic();q=subprocess.run(command,cwd=R,capture_output=True,timeout=timeout,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'));elapsed=time.monotonic()-start;ob,eb=q.stdout,q.stderr
  a,b=O/(name+'-stdout.json.gz'),O/(name+'-stderr.txt.gz');freeze(a,gzip.compress(ob,mtime=0));freeze(b,gzip.compress(eb,mtime=0))
  receipt=dict(name=name,command=command,configuration=cp,manual=mp,command_input_pins=inp,returncode=q.returncode,expected_returncode=expected,output=pin(a),stderr=pin(b),elapsed_seconds=elapsed,passed=q.returncode==expected,automatic_promotions=0,**metadata);dump(rp,receipt)
 need(receipt['returncode']==expected,(name,receipt['returncode'],eb[:800],ob[:1200]));stable();print(name,receipt['returncode'],flush=True)
 try:value=json.loads(ob or eb)
 except json.JSONDecodeError:value=dict(raw_stdout=ob.decode(),raw_stderr=eb.decode())
 return receipt,value
def unwrap(x):return x['result']if x.get('schema')=='PolicyBoundSearchResult-v2'else x
def native_observation(receipt,out,kind):
 need(out['schema']=='PolicyBoundSearchResult-v2'and out['automatic_promotions']==0 and out['current_native_admission_checked_before_and_after']is True,'Policy observation missing')
 row=dict(receipt,case_class=kind,execution_route=out['execution_route'],execution_cwd=out['execution_cwd'])
 if receipt['returncode']!=0:
  need(out['returncode']==receipt['returncode'],'Child exit mismatch');row.update(actual_checker_calls=0,primitive_costs_reported={},primitive_costs_complete=False);return row,None
 actual=unwrap(out)['result']
 if actual.get('mode')=='planning-only':row.update(actual_checker_calls=0,primitive_costs_reported={},primitive_costs_complete=False);return row,actual
 result=actual['result'];need(type(result['checker_calls'])is int and type(result['automatic_promotions'])is int and result['automatic_promotions']==0,'Native callback units/authority')
 primitive=dict(source_steps=0,recorder_steps=0)
 for ev in result.get('events',[]):
  value=ev.get('result',{}).get('value',{});exe=value.get('execution',value.get('partial',{}))
  for key in primitive:primitive[key]+=exe.get(key,0)
  if 'rule_counts'in exe:need(sum(exe['rule_counts'])==exe['recorder_steps'],'Recorder transition decomposition')
 if result['status']=='constructed'and result['result'].get('sort')=='PrincipalPower60_415':primitive['principal_constructor_calls']=result['result']['exact_constructor_calls']
 row.update(actual_checker_calls=result['checker_calls'],terminal_status=result['status'],partial_constructions=len(result.get('partial_constructions',[])),primitive_costs_reported=primitive,primitive_costs_complete=result['status']=='constructed'and result['result'].get('sort')=='PrincipalPower60_415')
 return row,result

if __name__=='__main__':
 need(sys.argv[1:]==['--activated'],'Await root activation notification; explicit --activated required')
 cp=pin(CONFIG);mp=pin(MANUAL);cfg=read(CONFIG);stable();need(cfg['entrypoint']=='apoly/current_atlas_search_415.py','415 frontend not active')
 pub=read('theory415-scoped-math-publication-v1.json');plan=read(C+'review-runtime-public/frozen-input-plan-v1.json')
 services=read(C+'root/candidate-service-contracts-v1.json')['services'];byid={s['id']:s for s in services}
 registry=read(cfg['checked_source_services']['manifest']['path']);prior=read(read('theory414-search-current-v1.json')['checked_source_services']['manifest']['path'])
 need(len(prior['services'])==263 and registry['services'][:263]==prior['services']and len(registry['services'])==270,'Exact263+7 prefix')
 for row,s in zip(registry['services'][263:],services):need({k:v for k,v in row.items()if k!='authority'}=={k:v for k,v in s.items()if k!='authority'},'Admitted service changed')
 need(cfg['native_composition_extension']==read('theory414-search-current-v1.json')['native_composition_extension'],'Inherited Euler extension changed')
 text=(R/MANUAL).read_text();commands=[]
 for block in re.findall(r'```bash\n(.*?)\n```',text,re.S):commands +=[line.strip()for line in block.replace('\\\n',' ').splitlines()if line.strip()and not line.lstrip().startswith('#')]
 need(commands,'No literal manual recipes')
 dump(D/'public-probe-plan-v1.json',dict(schema='Theory415ActualPublicProbePlan-v1',configuration=cp,manual=mp,literal_commands=commands,services=list(byid),frozen_inputs=pin(C+'review-runtime-public/frozen-input-plan-v1.json'),first_actual_public_route_justifies_prior_valid_inputs=True,unchanged_mathematical_proof_credit=0,automatic_promotions=0))
 manual=[];calls=[];native=[];info=None;discovery=None;view=None;public_queries=[];ledger=None
 def servicecheck(r,out,s,kind):
  if r['returncode']==0:
   need(out['status']in ('checked','checked-partial')and out['output']['schema']==s['output_schema'],'Actual checked output')
   need(type(out['output']['automatic_promotions'])is int and out['output']['automatic_promotions']==0,'Nested promotion guard')
  else:need(out['status']in ('guard-rejected','rejected'),'Hostile service did not reject')
  if 'service'in out:need(out['service']==s['id']and out['native_source_port']is False and out['atlas_mutated']is False,'Service authority')
  need(type(out['automatic_promotions'])is int and out['automatic_promotions']==0,'Public authority')
  return dict(r,service_id=s['id'],case_class=kind,input=pin(r['command'][r['command'].index('--input')+1]))
 for i,line in enumerate(commands):
  cmd=shlex.split(line);r,out=invoke('manual-'+str(i),cmd,timeout=600,literal_command=line,literal_fenced_command=True);manual.append(r)
  if 'policy_bound_search_415.py'in' '.join(cmd):
   if 'prepare'in cmd:view=cmd[cmd.index('--directory')+1];need(out['only_substitution']=='AGENTS.md','Prepared policy view')
   elif 'info'in cmd:
    info=(r,out);need(out['execution_route']=='Source-Euler389-historical-policy-view','Info route')
   elif '--reviewed-only'in cmd:
    ident=cmd[cmd.index('query')+1];need(unwrap(out)['result']['reviewed_frontier']['matches'][0]['id']==ident,'Literal current record query');public_queries.append(ident)
   elif 'native'in cmd:
    row,z=native_observation(r,out,'positive'if'--execute'in cmd else'planning');native.append(row)
    if '--execute'in cmd:need(z['status']=='constructed'and z['checker_calls']==2,'Manual native positive')
  if 'checked_source_service_qualified.py'in' '.join(cmd):
   if 'execute'in cmd:sid=cmd[cmd.index('execute')+1];calls.append(servicecheck(r,out,byid[sid],'positive'))
   else:discovery=(r,out);need({s['id']for s in out['matches']}==set(byid),'Exactly seven current services')
  if 'compact_ledger_events_v1.py'in' '.join(cmd):
   seq=int(cmd[cmd.index('--sequence')+1]);old=read('campaign-code/theory414/root/ledger-append-proposal-v1.json');need(out==next(x for x in old['events']if x['sequence']==seq),'Historical literal ledger expansion');ledger=r
 need(view is not None and info is not None and discovery is not None,'Literal current view/info/discovery missing')
 route=['python3','-B','apoly/policy_bound_search_415.py','run','--directory',view,'--']
 for s in services:
  todo=([]if any(x['service_id']==s['id']and x['case_class']=='positive'for x in calls)else['positive'])+['changed','hostile']
  for kind in todo:
   inp=s['positive']['path']if kind=='positive'else C+'review-runtime/wrapper-'+s['family']+('-changed-input-v1.json'if kind=='changed'else'-extra-field-input-v1.json')
   cmd=['python3','-B','apoly/checked_source_service_qualified.py','execute',s['id'],'--input',inp]
   r,out=invoke('service-'+s['family']+'-'+kind,cmd,2 if kind=='hostile'else 0,s['timeout_seconds']+120,default_configuration_route=True);calls.append(servicecheck(r,out,s,kind))
 for family,status,absent in [('binary-multiplication','BUDGET_EXHAUSTED','value'),('gem-interval','NEEDS_MORE_BITS','randomness_certified')]:
  s=next(s for s in services if s['family']==family);inp=C+'review-runtime/wrapper-'+family+'-inner-partial-input-v1.json';cmd=['python3','-B','apoly/checked_source_service_qualified.py','execute',s['id'],'--input',inp]
  r,out=invoke('service-'+family+'-partial',cmd,timeout=s['timeout_seconds']+120);need(out['output']['status']==status and (absent not in out['output']if family=='binary-multiplication'else out['output'].get(absent)is not True),'Literal partial promoted');calls.append(servicecheck(r,out,s,'partial'))
 s=next(s for s in services if s['family']=='principal');inp=C+'review-runtime/wrapper-principal-duplicate-key-input-v1.json';cmd=['python3','-B','apoly/checked_source_service_qualified.py','execute',s['id'],'--input',inp]
 r,out=invoke('service-duplicate-key',cmd,2);need('Duplicate input key'in out['reason'],'Strict public duplicate key');calls.append(servicecheck(r,out,s,'hostile'))
 for case in plan['native_cases']:
  cmd=route+['native','--given',case['given'],'--request',plan['native_request'],'--goal',case['goal'],'--execute','--reviewer','Theory415-independent-actual-public-review','--evidence',C+'review-runtime-public/frozen-input-plan-v1.json','--checker-budget',str(case['checker_budget']),'--max-steps',str(case['max_steps'])]
  r,out=invoke('native-'+case['case'],cmd,case['expected_returncode'],360);row,z=native_observation(r,out,case['case_class']);native.append(row)
  if case['expected_returncode']==0:
   need(z['status']==case['expected_status'],'Native terminal status')
   if z['status']=='constructed':
    g=read(case['given']);n=g[0]['value']['left']*g[0]['value']['right'];need(z['result']['product']==n and z['result']['scaled_divisor']==[n*x for x in g[1]['value']['divisor_coefficients']],'Actual principal scalar')
   if case['case']=='global-one-callback':need(z['checker_calls']==1 and len(z['partial_constructions'])==1,'Global partial')
   if case['case']=='local-seven-steps':need(z['checker_calls']==1 and not z['partial_constructions'],'Local partial cannot feed principal')
 for flag in ('--c=other.json','--config=other.json'):
  r,out=invoke('native-config-override-'+flag.split('=')[0][2:],route+[flag,'info'],2);need(out['status']=='rejected','Config override guard');native.append(dict(r,case_class='hostile',actual_checker_calls=0,pre_dispatch_rejection=True))
 r,out=invoke('Source-interface-delegation',route+['interfaces','--given',plan['source_given'],'--output-sort','AbsentReceiver415','--limit','1'],timeout=600)
 need(out['execution_route']=='Source-Euler389-historical-policy-view'and unwrap(out)['result']['matched_interfaces']==[]and unwrap(out)['result']['checker_calls']==0,'Actual Source delegation/no inferred inputs');source_observation=r
 e=plan['euler'];cmd=route+['native','--given',e['given'],'--request',e['request'],'--goal',e['goal'],'--execute','--reviewer','Theory415-public-inherited-Euler','--evidence','campaign-code/theory410/root/inherited-native-reader-compatibility-v1.json','--checker-budget','3','--max-steps','3']
 r,out=invoke('Euler-changed-delegation',cmd,timeout=360);row,z=native_observation(r,out,'changed');need(out['execution_route']=='Source-Euler389-historical-policy-view'and z['status']=='constructed'and z['checker_calls']==3,'Inherited Euler route');native.append(row)
 support={}
 for component,prefix in [('RecorderPrincipal',['/usr/bin/python3.14','-I','-B']),('Euler',['./campaign-code/theory361/run-python.sh','-B'])]:
  r,x=invoke('supporting-'+component,prefix+[C+'review-runtime-public/supporting_counts_v1.py',component]);need((x['rules'],x['interfaces'])==((24,33)if component=='RecorderPrincipal'else(25,33)),'Actual local supporting engine');support[component]=dict(receipt=r,observation=x)
 # The actual verified current owner, including all newly installed row guards.
 sys.path.insert(0,str(R/'apoly'));from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
 versions=read(C+'root/input-versions-v1.json');selected_ref=versions['inputs']['selected_records'];need(pin(selected_ref['path'])==selected_ref,'Selected record pin');selected=read(selected_ref['path'])['records']
 owner=QualifiedReviewedFrontier(cfg)
 try:
  actual={x['id']:x for x in owner._records};need(len(actual)==len(owner._records),'Unique current records');kinds=collections.Counter(x.get('record_kind')for x in owner._records)
  for row in selected:need(actual[row['id']]==row and owner.current_view(row)==row,'Selected current row/guard differs '+row['id'])
  qref=cfg['reviewed_frontier']['current_receiver_qualifications'];qs=read(qref['path'])['qualifications'];qold=read(read('theory414-search-current-v1.json')['reviewed_frontier']['current_receiver_qualifications']['path'])['qualifications'];oldids={x['record_id']for x in qold};newids={x['record_id']for x in qs}
  need(len(qs)==len(newids)==96 and oldids<=newids and len(newids-oldids)==46,'Historical qualification identities');need(set(cfg['reviewed_frontier']['required_qualification_record_ids'])==newids,'Mandatory qualifications')
  modified=[];qoldby={x['record_id']:x for x in qold};views=[]
  for q in qs:
   raw=actual[q['record_id']];v=owner.current_view(raw);need(sha256(canonical(raw)).hexdigest()==q['historical_record_sha256'],'Historical record pin')
   need(v['statement']==q['current_statement']and v['guards']==q['current_guards'],'Current qualified statement/guards');need(v['historical_statement']==raw['statement']and v['historical_guards']==raw['guards'],'Historical fields preserved')
   need(v['remaining_operand']==q.get('current_remaining_operand',q.get('retained_residual',raw.get('remaining_operand'))),'Current residual precedence');need(v.get('next_exact_test')==q.get('current_next_exact_test',raw.get('next_exact_test')),'Current test precedence')
   for key in ('record_kind','full_parent_closed','native_ports','semantic_executable','automatic_promotions'):need(v.get(key)==raw.get(key),'Projection changed authority')
   if q['record_id']in oldids and q!=qoldby[q['record_id']]:modified.append(q['record_id'])
   views.append(dict(record_id=q['record_id'],historical_record_sha256=q['historical_record_sha256'],current_statement=v['statement'],current_guards=v['guards'],current_remaining_operand=v['remaining_operand'],current_next_exact_test=v.get('next_exact_test')))
  need(len(modified)==2,'Exactly two inherited qualifications extended');owner.verify()
 finally:owner.close()
 counts=dict(total=len(actual),scoped_results=kinds['scoped-result'],pending_questions=len(actual)-kinds['scoped-result']);need(counts==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending']),'Actual library class counts')
 ext=unwrap(info[1])['result']['native_recorder_principal_extension'];need((ext['inherited_Source_rules'],ext['inherited_Source_interfaces'],ext['current_entrypoint_rule_union'],ext['current_entrypoint_interface_union'])==(427,439,432,441),'Actual info union');need(unwrap(info[1])['result']['reviewed_frontier']['records']==counts['total'],'Actual info record census')
 fields=dict(schema='Theory415ActualCurrentFieldReview-v1',status='PASS',configuration=cp,selected_records=selected_ref,selected_count=len(selected),qualification_manifest=qref,qualifications=views,qualification_count=96,inherited_qualification_identities=50,new_qualification_identities=46,extended_inherited_qualification_ids=modified,all_selected_rows_and_guards_equal=True,native_authority_added=False,automatic_promotions=0);dump(D/'current-fields-review-v1.json',fields)
 stable();result=dict(schema='Theory415ActualCurrentPublicReview-v1',status='PASS',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,current_configuration=cp,current_manual=mp,literal_fenced_commands=len(commands),manual_commands=manual,checked_invocations=calls,checked_services_discovered=270,reviewed_library=counts,current_info=info[0],service_discovery=discovery[0],native_entrypoint=cfg['entrypoint'],inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=432,current_entrypoint_interface_union=441,new_native_rules=2,new_native_interfaces=1,local_RecorderPrincipal_supporting_engine_rules=24,local_RecorderPrincipal_supporting_engine_interfaces=33,local_Euler_supporting_engine_rules=25,local_Euler_supporting_engine_interfaces=33,native_invocations=native,supporting_engine_observations=support,Source_delegation=source_observation,current_fields=pin(D/'current-fields-review-v1.json'),actual_exact_public_queries=public_queries,all_selected_ids_present_in_verified_owner=True,all_selected_current_guards_compared=True,inherited_263_rows_exactly_preserved=True,selected_record_count=len(selected),independent_prepublication_review=pin(C+'review-runtime/advisory-review-v1.json'),publication=pin('theory415-scoped-math-publication-v1.json'),execution_plan=pin(D/'public-probe-plan-v1.json'),implementation=pin(__file__),literal_historical_ledger_expansion=ledger,aliases_mutated=False,implementations_mutated=False,ranking_gain_claimed=False,unchanged_mathematical_proof_credit=0,goal_scope_achieved=False,limitations=['Actual first415 public routes justify reusing frozen valid inputs; these runs supply no new mathematical proof or paper-to-execution credit.','Source interface delegation performs zero checker callbacks and reports only its exact empty supplied receiver; it is not a global no-path result.','Native checker callbacks, recorder/source transitions and principal construction costs remain separate. Failed principal-attempt counts and nonbinary primitive costs are not fully instrumented in public outputs.','Corpus, optional rankers and historical414 ledger recipe are operational checks, not new source execution or ranking gains.','Root adoption and final campaign/commitment closure remain separate.'])
 dump(D/'public-review-v1.json',result)
 print(json.dumps(dict(status='PASS',manual_commands=len(manual),checked_calls=len(calls),native_invocations=len(native),selected_records=len(selected),qualified_records=96)),flush=True)

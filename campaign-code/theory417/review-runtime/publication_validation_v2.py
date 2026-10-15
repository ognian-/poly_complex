"""Execute exact final417 manual/public APIs after explicit root activation.

Preparation writes only this reviewer directory. Activated execution also runs
its literal manual prepare command to create the documented fresh sibling view.
No alias, atlas, root admission, ledger, or historical evidence is changed.
"""
from pathlib import Path
from hashlib import sha256
import argparse,copy,gzip,json,os,re,shlex,subprocess,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
MANUAL_INPUT='campaign-code/theory417/root/manual-input-v1.md';CONFIG='theory417-search-current-v1.json';MANUAL='theory417-search-manual-v1.md'
REV=2;CP=MP=None

def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,msg):
 if not ok:raise ValueError(msg)
def freeze(p,b):
 need(p.resolve().is_relative_to(D),'Reviewer write boundary');p.parent.mkdir(parents=True,exist_ok=True)
 need(not p.exists()or p.read_bytes()==b,'Immutable review output differs; use a new revision: '+str(p));p.write_bytes(b)
def dump(p,x):freeze(p,(json.dumps(x,sort_keys=True,indent=2,allow_nan=False)+'\n').encode())
def commands(text):return[line.strip()for block in re.findall(r'```(?:bash|sh)\n(.*?)```',text,re.S)for line in block.replace('\\\n',' ').splitlines()if line.strip()and not line.lstrip().startswith('#')]
def planpath():return D/f'publication-validation-plan-v{REV}.json'
def outpath():return D/f'final-public-outputs-v{REV}'
def prepare():
 literal=commands((R/MANUAL_INPUT).read_text());need(len(literal)==19,'Changed manual command portfolio requires explicit review')
 view='../poly_complex-theory417-search-view';route=['python3','apoly/policy_bound_search_417.py','run','--directory',view,'--'];extras=[]
 suite=read('campaign-code/theory417/runtime/native/frozen-cases-v2.json')['cases']
 tail=['--request','campaign-code/theory417/runtime/native/public-ready-request-v2.json','--goal','campaign-code/theory417/runtime/native/public-ready-goal-v2.json','--execute','--reviewer','Theory417-independent-public-review','--evidence',str(planpath().relative_to(R)),'--max-steps','2']
 for name,kind in [('degree10-factor2','changed'),('callback-one','partial'),('extended-useful-partial','partial'),('changed-factor-ideal','hostile'),('boolean-factor','hostile')]:
  case=next(c for c in suite if c['name']==name);p=D/f'final-public-inputs-v{REV}'/(name+'.json');dump(p,case['given'])
  extras.append(dict(name='native-'+name,command=route+['native','--given',str(p.relative_to(R)),*tail,'--checker-budget',str(case['checker_budget'])],expected_returncode=0,kind='native',case_class=kind,expected_status=case['expected_status']))
 contracts=read('campaign-code/theory417/runtime/candidate-service-contract-proposals-v1.json')['services']
 for s in contracts:
  extras.append(dict(name='hostile-'+s['family'],command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute',s['id'],'--input',s['hostile']['path']],expected_returncode=2,kind='service',service_id=s['id'],case_class='hostile'))
 extras.append(dict(name='policy-config-override',command=route+['--c=other.json','info'],expected_returncode=2,kind='guard'))
 for n in(415,416):
  extras.append(dict(name=f'inherited{n}-planning',command=route+['native','--given',f'campaign-code/theory{n}/runtime/native/public-ready-given-v1.json','--request',f'campaign-code/theory{n}/runtime/native/public-ready-request-v1.json','--max-steps','2'],expected_returncode=0,kind='inherited-planning',case_class='inherited-planning'))
 npt=read('campaign-code/theory417/root/historical-qualification-admission-v2.json')
 need(len(npt['qualifications'])==6,'Six exact NPT historical views required')
 for q in npt['qualifications']:
  extras.append(dict(name='historical-'+q['record_id'],command=route+['query',q['record_id'],'--reviewed-only','--limit','1'],expected_returncode=0,kind='historical-NPT',record_id=q['record_id']))
 extras.extend([dict(name='installed-supporting-counts',command=['/usr/bin/python3.14','-I','-B',str((D/'public_supporting_counts_v1.py').relative_to(R))],expected_returncode=0,kind='counts'),dict(name='current-selected-inventory',command=['python3','-B',str((D/'public_record_inventory_v1.py').relative_to(R))],expected_returncode=0,kind='inventory')])
 plan=dict(schema='Theory417IndependentFinalPublicPlan-v1',status='PREPARED-NOT-EXECUTED',root_activation_signal_required=True,automatic_promotions=0,implementation=pin(__file__),supporting_implementation=pin(D/'public_supporting_counts_v1.py'),record_inventory_implementation=pin(D/'public_record_inventory_v1.py'),manual_input=pin(MANUAL_INPUT),manual_commands=[dict(name='manual-'+str(i+1).zfill(2),literal=line,command=shlex.split(line),expected_returncode=0)for i,line in enumerate(literal)],literal_fenced_commands=len(literal),extra_cases=extras,root_NPT_qualification=pin('campaign-code/theory417/root/historical-qualification-admission-v2.json'),documented_new_view=view,per_command_timeout_seconds=600,scope='All19 literal manual commands; five new services changed+hostile; six old-ID corrected NPT views; exact89 selected records and current library census through actual public retrieval owner; native positive/changed/two partials/two hostiles; both415/416 planning and unchanged Source/Euler metadata; no historical mathematical replay.',side_effect='Exact literal prepare creates the documented fresh nonsymlink sibling policy view. All other writes stay in reviewer outputs.',final_publication_or_aliases_changed=False,mathematical_proof_credit=0,prior_harness_failure=pin(D/'public-harness-failure-v1.json'),prior_actual_invocation_reuse='Exact first seven command/config/manual/input/output receipts from v1; no second sibling creation.')
 dump(planpath(),plan);print(json.dumps(dict(status='READY-AWAITING-ROOT-ACTIVATION',plan=pin(planpath()),manual_commands=len(literal),extra_cases=len(extras)),indent=2))
def stable():
 need(pin(CONFIG)==CP and pin(MANUAL)==MP,'Frozen public configuration/manual changed')
 need((R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes(),'Configuration alias not activated')
 need((R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Manual alias not activated')
def invoke(case):
 stable();p=outpath()/(case['name']+'-receipt.json');cmd=case['command'];inputs={f:pin(cmd[cmd.index(f)+1])for f in('--input','--given','--request','--goal')if f in cmd and cmd[cmd.index(f)+1]!='-'}
 prior=D/'final-public-outputs-v1'/(case['name']+'-receipt.json')
 if not p.exists()and prior.exists():
  prior_row=read(prior);need(prior_row['command']==cmd and prior_row['configuration']==CP and prior_row['manual']==MP and prior_row['command_input_pins']==inputs,'Changed prior invocation cannot be reused')
  for k in('output','stderr'):need(pin(prior_row[k]['path'])==prior_row[k],'Changed prior actual output')
  dump(p,dict(prior_row,reused_actual_invocation=pin(prior),reuse_reason='Identical literal command and exact frozen config/manual/input pins; avoids duplicate historical view preparation.'))
 if p.exists():
  row=read(p);need(row['command']==cmd and row['configuration']==CP and row['manual']==MP and row['command_input_pins']==inputs,'Changed resume invocation')
  for k in('output','stderr'):need(pin(row[k]['path'])==row[k],'Changed invocation output')
  stdout=gzip.decompress((R/row['output']['path']).read_bytes());stderr=gzip.decompress((R/row['stderr']['path']).read_bytes())
 else:
  start=time.monotonic();timeout=False
  try:
   proc=subprocess.run(cmd,cwd=R,capture_output=True,timeout=600,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'));code=proc.returncode;stdout=proc.stdout;stderr=proc.stderr
  except subprocess.TimeoutExpired as e:code=-124;stdout=e.stdout or b'';stderr=e.stderr or b'';timeout=True
  op=outpath()/(case['name']+'-stdout.json.gz');ep=outpath()/(case['name']+'-stderr.txt.gz');freeze(op,gzip.compress(stdout,mtime=0));freeze(ep,gzip.compress(stderr,mtime=0))
  row=dict(name=case['name'],command=cmd,literal_command=case.get('literal'),configuration=CP,manual=MP,command_input_pins=inputs,returncode=code,expected_returncode=case['expected_returncode'],output=pin(op),stderr=pin(ep),elapsed_seconds=round(time.monotonic()-start,4),timed_out=timeout,passed=code==case['expected_returncode'],automatic_promotions=0);dump(p,row)
 need(row['returncode']==case['expected_returncode'],f"{case['name']} exit{row['returncode']}: {stderr[:1000]!r} {stdout[:1000]!r}");stable();print('PUBLIC',case['name'],'exit',row['returncode'],flush=True)
 try:out=json.loads(stdout or stderr)
 except json.JSONDecodeError:out=dict(raw_stdout=stdout.decode(),raw_stderr=stderr.decode())
 return row,out
def unwrap(out):return out['result']if out.get('schema')=='PolicyBoundSearchResult-v2'else out
def native_observation(row,out,kind):
 need(out['execution_route']=='Recorder415-Continuation416-PrincipalProduct417-live-current-policy','Wrong live native policy route')
 need(out['current_native_admission_checked_before_and_after']is True and out['returncode']==row['returncode'],'Missing native before/after admission')
 inner=unwrap(out)['result'];execution=inner.get('result')
 return dict(row,case_class=kind,execution_route=out['execution_route'],actual_checker_calls=0 if execution is None else execution['checker_calls'],terminal_status='planning-only'if execution is None else execution['status']),execution

def run():
 global CP,MP
 plan=read(planpath());need(plan['implementation']==pin(__file__)and plan['manual_input']==pin(MANUAL_INPUT),'Plan implementation/manual changed')
 for field,name in [('supporting_implementation','public_supporting_counts_v1.py'),('record_inventory_implementation','public_record_inventory_v1.py')]:need(plan[field]==pin(D/name),'Helper changed after preparation')
 CP=pin(CONFIG);MP=pin(MANUAL);stable();cfg=read(CONFIG);need(cfg['entrypoint']=='apoly/current_atlas_search_417.py','Wrong active frontend')
 need((R/MANUAL).read_bytes()==(R/MANUAL_INPUT).read_bytes(),'Final manual differs from reviewed input');need(commands((R/MANUAL).read_text())==[r['literal']for r in plan['manual_commands']],'Literal recipes changed')
 by={s['id']:s for s in read('campaign-code/theory417/runtime/candidate-service-contract-proposals-v1.json')['services']};registry=read(cfg['checked_source_services']['manifest']['path']);old=read('atlas-deltas/theory416/checked-source-services-v1.json')
 need(len(registry['services'])==281 and registry['services'][:276]==old['services'],'Exact276 inherited service prefix')
 need({s['id']for s in registry['services'][276:]}==set(by),'Five new service identities')
 for s in registry['services'][276:]:need({k:v for k,v in s.items()if k!='authority'}=={k:v for k,v in by[s['id']].items()if k!='authority'},'Admitted checked contract changed beyond authority')
 npt=read(plan['root_NPT_qualification']['path']);need(pin(plan['root_NPT_qualification']['path'])==plan['root_NPT_qualification'],'NPT root adoption changed');npt={r['record_id']:r for r in npt['qualifications']}
 manual=[];checked=[];native=[];extras=[];historical=[];info=discovery=support=inventory=None
 def service(row,out,sid,kind):
  need(type(out['automatic_promotions'])is int and out['automatic_promotions']==0,'Dispatcher authority')
  if row['returncode']==0:need(out['status']=='checked'and out['output']['schema']==by[sid]['output_schema']and out['output']['automatic_promotions']==0 and out['output']['native_composable']is False,'Checked service response contract')
  else:need(out['status']in('rejected','guard-rejected'),'Hostile service not rejected')
  return dict(row,service_id=sid,case_class=kind,input=pin(row['command'][row['command'].index('--input')+1]))
 def query(row,out,ident,qualified=False):
  need(out['execution_route']=='Source-Euler389-historical-policy-view','Reviewed lookup route')
  matches=unwrap(out)['result']['reviewed_frontier']['matches'];need(matches and matches[0]['id']==ident and matches[0]['exact_address']is True,'Literal exact-ID lookup failed')
  if qualified:
   result=matches[0]['record'];q=npt[ident]
   need(result['current_receiver_qualification']==q and result['statement']==q['current_statement']and result['guards']==q['current_guards'],'Actual NPT current qualification differs')
   need(result['historical_statement'].startswith(q['removed_historical_NPT_clause'])and result['statement'].endswith(q['unrelated_statement_suffix_retained_exactly']),'Historical or unrelated NPT clauses changed')
   historical.append(dict(row,record_id=ident,exact_current_qualification=True,historical_record_sha256=q['historical_record_sha256']))
 for case in plan['manual_commands']:
  row,out=invoke(case);manual.append(row);cmd=case['command']
  if 'apoly/policy_bound_search_417.py'in cmd:
   if 'prepare'in cmd:need(out['only_substitution']=='AGENTS.md','Unexpected view substitution')
   elif 'info'in cmd:info=(row,out);need(out['execution_route']=='Source-Euler389-historical-policy-view','Inherited info route')
   elif '--reviewed-only'in cmd:
    ident=cmd[cmd.index('query')+1];query(row,out,ident,ident in npt)
   elif 'native'in cmd:
    obs,result=native_observation(row,out,'positive'if'--execute'in cmd else'planning');native.append(obs)
    if result is not None:
     need(result['status']=='constructed'and result['checker_calls']==2,'Literal native construction')
     value=result['result'];need(value['sort']=='OriginalProductPullback417'and len(value['cycle_coefficients'])==352 and not any(value['source_divisor_coefficients'][174:])and bool(value['rational_function']['exact_function']),'Actual original352 function pullback')
  elif 'apoly/checked_source_service_qualified.py'in cmd:
   if 'execute'in cmd:checked.append(service(row,out,cmd[cmd.index('execute')+1],'changed'))
   else:
    expected_ids=set(by)|{'t407-original134-rational-cycle-constructor'}
    need({s['id']for s in out['matches']}==expected_ids,'Service discovery exact lexical matches differ')
    need(out['matches']==[s for s in registry['services']if s['id']in expected_ids],'Service discovery changed an admitted current/inherited contract')
    discovery=dict(row,matching_services=6,new_services=5,additional_inherited_match='t407-original134-rational-cycle-constructor',lexical_match_reason='Unchanged guard old joint4177 Hensel marking contains query substring t417.')
  elif 'compact_ledger_events_v1.py'in' '.join(cmd):
   seq=int(cmd[cmd.index('--sequence')+1]);events=read('campaign-code/theory414/root/ledger-append-proposal-v1.json')['events'];need(out==next(e for e in events if e['sequence']==seq),'Historical ledger decoder differs')
 for case in plan['extra_cases']:
  row,out=invoke(case);extras.append(row);kind=case['kind']
  if kind=='native':
   obs,result=native_observation(row,out,case['case_class']);native.append(obs);need(result['status']==case['expected_status'],'Native changed/partial/hostile status')
   if case['case_class']=='partial':need(bool(result['partial_constructions']),'Useful partial function missing')
  elif kind=='inherited-planning':
   obs,result=native_observation(row,out,'inherited-planning');native.append(obs);need(result is None,'Historical math executed in planning sentinel')
  elif kind=='service':checked.append(service(row,out,case['service_id'],'hostile'))
  elif kind=='guard':need(out['status']=='rejected','Policy config override accepted')
  elif kind=='historical-NPT':query(row,out,case['record_id'],True)
  elif kind=='counts':support=(row,out);need((out['rules'],out['interfaces'],out['checker_calls'])==(24,33,0),'Actual support counts')
  elif kind=='inventory':inventory=(row,out);need(out['status']=='PASS'and out['selected_count']==89 and all(r['exact_current_record_and_guards']is True for r in out['selected']),'Actual89 current selected IDs')
 need(all(x is not None for x in(info,discovery,support,inventory)),'Missing actual public observation')
 observed=unwrap(info[1])['result'];ext=observed['native_principal_product_extension']
 expected=dict(inherited_Source_rules=427,inherited_Source_interfaces=439,Euler389_rules=3,Euler389_interfaces=1,Recorder415_rules=2,Recorder415_interfaces=1,RecorderContinuation416_rules=2,RecorderContinuation416_interfaces=1,new_component_rules=2,new_component_interfaces=1,current_entrypoint_rule_union=436,current_entrypoint_interface_union=443)
 for k,v in expected.items():need(type(ext[k])is int and ext[k]==v,'Observed current count '+k)
 for key,rules,interfaces in [('native_recorder_principal_extension',432,441),('native_recorder_continuation_extension',434,442)]:need((observed[key]['current_entrypoint_rule_union'],observed[key]['current_entrypoint_interface_union'])==(rules,interfaces),'Historical native aggregate changed')
 pub=read('theory417-scoped-math-publication-v1.json');counts=inventory[1]['library_counts'];need(counts==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending']),'Current public library counts')
 need(observed['reviewed_frontier']['records']==counts['total']and set(npt)=={r['record_id']for r in historical},'Info/NPT query coverage')
 stable()
 result=dict(schema='Theory417ActualCurrentPublicReview-v1',status='PASS',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,current_configuration=CP,current_manual=MP,literal_fenced_commands=len(manual),manual_commands=manual,checked_invocations=checked,checked_services_discovered=len(registry['services']),reviewed_library=counts,current_info=info[0],service_discovery=discovery,native_entrypoint=cfg['entrypoint'],inherited_Source_rules=427,inherited_Source_interfaces=439,Euler389_rules=3,Euler389_interfaces=1,Recorder415_rules=2,Recorder415_interfaces=1,RecorderContinuation416_rules=2,RecorderContinuation416_interfaces=1,current_entrypoint_rule_union=436,current_entrypoint_interface_union=443,new_native_rules=2,new_native_interfaces=1,local_PrincipalProduct417_supporting_engine_rules=support[1]['rules'],local_PrincipalProduct417_supporting_engine_interfaces=support[1]['interfaces'],native_invocations=native,supporting_engine_observation=support[0],selected_record_observation=inventory[0],selected_records=inventory[1]['selected_records'],selected_record_count=89,all_selected_current_records_and_guards_equal=True,exact276_service_prefix_preserved=True,historical_NPT_queries=historical,historical_NPT_qualification=plan['root_NPT_qualification'],extra_invocations=extras,plan=pin(planpath()),implementation=pin(__file__),independent_prepublication_review=pin(D/'advisory-review-v1.json'),prior_harness_failure=pin(D/'public-harness-failure-v1.json'),reused_actual_invocations=sum('reused_actual_invocation'in r for r in manual+extras),actual_literal_policy_prepare_and_run=True,aliases_mutated=False,atlas_mutated=False,unchanged_mathematical_proof_credit=0,limitations=['Actual final public route verification supplies no new mathematical proof or training sample.','Callbacks, matrix operations, dependency checks and geometric pullbacks remain distinct units.','All six listed historical NPT current views are checked; no unlisted411–413/exploratory correction is inferred.','Public review does not itself close the campaign, broad parents, or aggregate goal.'])
 dump(D/f'public-review-v{REV}.json',result);print(json.dumps(dict(status='PASS',review=pin(D/f'public-review-v{REV}.json'),manual_commands=len(manual),service_calls=len(checked),native_observations=len(native),NPT_queries=len(historical),selected_records=89),indent=2),flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--revision',type=int,default=2);g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--prepare-plan',action='store_true');g.add_argument('--activated',action='store_true');a=ap.parse_args();REV=a.revision;need(REV>0,'Positive immutable revision required');prepare()if a.prepare_plan else run()

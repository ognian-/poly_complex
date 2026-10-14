"""Fresh postactivation public review; explicit root GO and active405 required."""
from pathlib import Path
from hashlib import sha256
import argparse, gzip, json, os, re, shlex, signal, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path[:0]=[str(R/'apoly'),str(R/'campaign-code/theory405/publication-engineering'),str(R/'campaign-code/theory405/publication-prep')]
import checked_source_service as core
CFG='theory405-search-current-v1.json';MANUAL='theory405-search-manual-v1.md'
LAUNCH='./campaign-code/theory361/run-python.sh';ENTRY='apoly/current_atlas_search_389.py'
RD='campaign-code/theory405/review-runtime/'
VIEW=str(R.parent/'poly_complex-t405-public-policy-view')
def need(ok,msg):
 if not ok:raise ValueError(msg)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def save(name,obj,raw=False):
 p=D/name;p.parent.mkdir(parents=True,exist_ok=True);b=obj if raw else(json.dumps(obj,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()
 if str(p).endswith('.gz'):b=gzip.compress(b,mtime=0)
 need(not p.exists()or p.read_bytes()==b,'Immutable '+str(p));p.write_bytes(b);return pin(p)
def commands(text):
 out=[]
 for block in re.findall(r'```(?:bash|sh)\n(.*?)```',text,re.S):
  for line in block.splitlines():
   if line.strip()and not line.lstrip().startswith('#'):out.append(dict(command=line.strip(),argv=shlex.split(line)))
 return out

def prepare(manual):
 template=(R/manual).read_text(); rendered=template
 for key,value in dict(total=2219,scoped=1974,pending=245,new_records=89,new_services=5,services=225).items():rendered=rendered.replace('{'+key+'}',str(value))
 literals=commands(rendered);need(literals,'No literal manual commands')
 blind=read('campaign-code/theory405/blind-halo/advisory-packet-v1.json');clients=[]
 for c in blind['clients']:
  clients.append(dict(client_id=c['client_id'],target=c['full_target_interface_probe']['target'],grammar=[dict(obligation=g.get('obligation_id'),output_sort=g['expected_type'])for g in c['grammar_probes']]))
 spec=dict(schema='Theory405PostpublicationPreparedSuite-v1',status='PREPARED-NOT-EXECUTED',automatic_promotions=0,root_go_required=True,manual_input=pin(manual),expected_rendered_manual_sha256=sha256(rendered.encode()).hexdigest(),rendered_commands_exact=True,implementation=pin(__file__),literal_commands=literals,required_current_configuration=CFG,required_current_manual=MANUAL,required_after_activation=True,expected_counts=dict(total=2219,scoped_results=1974,pending_questions=245),expected_services=225,inherited_services=220,service_contracts=pin('campaign-code/theory405/root/candidate-service-contracts-v1.json'),runtime_reference=pin(RD+'runtime-results-v1.json'),additional_reference=pin(RD+'additional-runtime-audit-v1.json'),native_suite=pin(RD+'native/frozen-suite-v1.json'),root_selected_revision=pin('campaign-code/theory405/root/selected-records-input-v3.json'),literal_work2_query='Cayley Menger Work2 cubical cup products',before_query=pin(RD+'runtime-frontier/literal-public-query-v1.json'),source_consumers=pin(RD+'source-consumer-passes-v1.json'),benchmark_clients=clients,blind_packet=pin('campaign-code/theory405/blind-halo/advisory-packet-v1.json'),policy_view=VIEW,source_interface_timeout_seconds=300,root_output_destination='campaign-code/theory405/root/public-validation/review-v1.json',scope='All literal manual commands; all89 exact published root rows/current qualifications; five checked services positive/changed/hostile/wrong receiver; four full-target interfaces and15 grammar sentinels in a fresh read-only policy view; fresh Euler actual native cases; same Work2 and source queries; exact service/atlas/callable authority boundaries.',public_mutations=0)
 save('empty-given-v1.json',[]);save('prepared-suite-v1.json',spec);print('PREPARED',len(literals),'manual commands; no public calls',flush=True)

def active():
 need((R/'search-current.json').read_bytes()==(R/CFG).read_bytes(),'Current alias is not published405')
 need((R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Manual alias is not published405')
 s=read(D/'prepared-suite-v1.json');need(pin(s['manual_input']['path'])==s['manual_input'],'Prepared manual changed');need(sha256((R/MANUAL).read_bytes()).hexdigest()==s['expected_rendered_manual_sha256'],'Published manual differs from prepared rendered template');need(commands((R/MANUAL).read_text())==s['literal_commands'],'Published literal recipes differ');need(pin(__file__)==s['implementation'],'Prepared implementation changed');return s

def invoke(name,argv,expected=0,timeout=150):
 rp=D/'outputs'/f'{name}-receipt-v1.json'
 if rp.exists():
  r=read(rp);need(r['actual_argv']==argv and r['expected_returncode']==expected,'Resume command differs');need(pin(r['output']['path'])==r['output']and pin(r['stderr']['path'])==r['stderr'],'Resume bytes changed');need(r['passed'],'Previous failed invocation requires an explicit new version');raw=gzip.decompress((R/r['output']['path']).read_bytes());return r,json.loads(raw)if raw.strip()else None
 begin=time.monotonic();p=subprocess.Popen(argv,cwd=R,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'));timed=False
 try:out,err=p.communicate(timeout=timeout)
 except subprocess.TimeoutExpired:
  timed=True;os.killpg(p.pid,signal.SIGTERM)
  try:out,err=p.communicate(timeout=2)
  except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);out,err=p.communicate()
 output=save('outputs/'+name+'-output-v1.json.gz',out,True);error=save('outputs/'+name+'-stderr-v1.txt',err,True);row=dict(name=name,command=argv,actual_argv=argv,returncode=p.returncode,exit_code=p.returncode,expected_returncode=expected,passed=not timed and p.returncode==expected,output=output,stderr=error,elapsed_seconds=time.monotonic()-begin,timeout_seconds=timeout,timed_out=timed,automatic_promotions=0);save('outputs/'+name+'-receipt-v1.json',row);need(row['passed'],name+' failed '+err.decode(errors='replace')[:1000]);print('PASS',name,'seconds',round(row['elapsed_seconds'],2),flush=True);return row,json.loads(out)if out.strip()else None

def native_case(receipt,value,case):
 result=value['result']['result'];need(result['status']==case['expected_status']and result['checker_calls']==case['expected_checker_calls'],'Native outcome changed');need(value['automatic_promotions']==0 and value['atlas_mutated']is False,'Native mutation');return dict(receipt,case_class=case['id'],checker_calls=result['checker_calls'],result_status=result['status'],input=case['given'],request=case['request'],goal=case['goal'],checker_budget=case['checker_budget'])

def run():
 suite=active();start=save('start-v1.json',dict(schema='Theory405PublicReviewStart-v1',automatic_promotions=0,configuration=pin(CFG),manual=pin(MANUAL),suite=pin(D/'prepared-suite-v1.json'),implementation=pin(__file__),root_go_received=True,repository_mutations=False))
 cfg=read(CFG);pub=read('theory405-scoped-math-publication-v1.json');contracts=read(suite['service_contracts']['path'])['services']
 def manual_run(item):
  i,c=item;receipt,value=invoke('manual-'+str(i),c['argv'],timeout=300);receipt=dict(receipt,command=c['command'],literal_fenced_command=True)
  if isinstance(value,dict)and'automatic_promotions'in value:need(value['automatic_promotions']==0,'Manual automatic promotion')
  if 'corpus_card_search.py'in c['command']:need(value.get('native_checker_calls',0)==0,'Corpus executed checker')
  if 'statement_proposal_v1.py'in c['command']:need(value['proposal_only']is True and value['native_execution']is False and value['all_current_qualifications_retained']is True,'Proposal became authority')
  return receipt,value
 with ThreadPoolExecutor(max_workers=2)as pool:manual_results=list(pool.map(manual_run,enumerate(suite['literal_commands'])))
 manual=[r for r,v in manual_results];info_pair=next(((r,v)for r,v in manual_results if isinstance(v,dict)and v.get('command')=='info'),None)
 if info_pair is None:info_pair=invoke('actual-current-info',[LAUNCH,ENTRY,'info'])
 info_row,info=info_pair;need(info['data']==cfg['data'],'Public info data mismatch');frontier=info['result']['reviewed_frontier'];ext=info['result']['native_composition_extension']
 library=json.loads(core.read_pin(cfg['reviewed_frontier']['manifest']));records=[r for lib in library['libraries']for r in json.loads(core.read_pin(lib['records']))['records']];counts=dict(total=len(records),scoped_results=sum(r['record_kind']=='scoped-result'for r in records),pending_questions=sum(r['record_kind']=='pending-question'for r in records));need(counts==suite['expected_counts']==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending']),'Actual published counts');need(frontier['records']==len(records)and set(frontier['ids'])=={r['id']for r in records},'Current info missed records')
 roles=read('campaign-code/theory405/root/input-versions-v1.json');selected_ref=roles['inputs']['selected_records'];selected=json.loads(core.read_pin(selected_ref))['records'];byid={r['id']:r for r in records};need(len(selected)==89 and all(byid[r['id']]==r for r in selected),'Published89 exact selection mismatch')
 discovery_row,discovery=invoke('all-service-discovery',['python3','-B','apoly/checked_source_service_qualified.py','list']);registry=read('atlas-deltas/theory405/checked-source-services-v1.json');need(len(discovery['matches'])==len(registry['services'])==225,'Actual225 service discovery');old=read('atlas-deltas/theory404/checked-source-services-v1.json')['services'];need(registry['services'][:220]==old,'Inherited220 changed')
 checked=[];families=['cir','hermitian','machine','decomposition','tensor'];extra=read(suite['additional_reference']['path']);preextra={r['family']:r for r in extra['wrong_receiver_cases']}
 for family,contract in zip(families,contracts):
  for kind in('positive','changed','hostile','wrong-receiver'):
   inp=preextra[family]['input']if kind=='wrong-receiver'else contract[kind+'_example'];expected=2 if kind in('hostile','wrong-receiver')else 0;argv=['python3','-B','apoly/checked_source_service_qualified.py','execute',contract['id'],'--input',inp['path']];receipt,value=invoke('service-'+family+'-'+kind,argv,expected,timeout=300);need(value['service']==contract['id']and value['status']==('guard-rejected'if expected else'checked'),'Service authority/status mismatch');need(value['native_source_port']is False and value['atlas_mutated']is False and value['automatic_promotions']==0,'Service mutation/cast')
   prior=preextra[family]['result']['output']if kind=='wrong-receiver'else read(RD+'outputs/'+family+'-'+kind+'-v1.json')['result']['output'];need(value['output']==prior,'Public arithmetic/output differs from exact reviewed producer '+family+'-'+kind);checked.append(dict(receipt,service_id=contract['id'],case_class=kind,input=inp,receiver_output_semantics_checked=True,identical_to_exact_prepublication_result=True))
 # Actual current qualified rows and current guards are independently read via the public owner.
 from reviewed_frontier_qualified import QualifiedReviewedFrontier
 owner=QualifiedReviewedFrontier(cfg)
 try:
  qualified={r['id']:owner.current_view(r)for r in owner._records};selected_views=[]
  for r in selected:
   v=qualified[r['id']];need(v['automatic_promotions']==0 and v['semantic_executable']is False and v['native_ports']==0 and v['guards'],'Qualified authority/guard missing');selected_views.append(dict(id=r['id'],ordinal=r['ordinal'],current_view_sha256=sha256(core.canonical(v)).hexdigest(),guards_preserved=True,remaining_operand=v.get('remaining_operand'),current_status=v.get('current_local_status',v.get('status'))))
  optional=[]
  for receipt,value in manual_results:
   if 'current_field_ranker_v1.py'not in str(receipt['command']):continue
   need(value['library_records']==2219 and value['native_checker_calls']==0 and value['atlas_mutations']==0 and value['returned_guards_unchanged']is True,'Optional ranking boundary');need(all(m['record']==qualified[m['id']]for m in value['matches']),'Optional query lost qualification');optional.append(dict(invocation=receipt,mode=value['mode'],ids=[m['id']for m in value['matches']]))
  owner.verify()
 finally:owner.close()
 selected_receipt=save('current89-qualified-fields-v1.json',dict(schema='Theory405Current89QualifiedFields-v1',status='PASS',automatic_promotions=0,selected=selected_ref,rows=selected_views,exact_admitted_records_equal=True,individual_public_cli_calls_claimed=False))
 retrieval=[];comparisons=[]
 query_specs=[('literal-work2',suite['literal_work2_query'],read(suite['before_query']['path']),None)]
 for i,s in enumerate(read(suite['source_consumers']['path'])['rows']):query_specs.append(('source-'+str(i),s['query'],dict(matches=[dict(id=x)for x in s['top_ids']]),s['guard']))
 for name,query,before,guard in query_specs:
  receipt,value=invoke('after-'+name,[LAUNCH,ENTRY,'query',query,'--reviewed-only','--limit','4']);arm=value['result']['reviewed_frontier'];need(arm['native_checker_calls']==0 and arm['atlas_mutations']==0,'Query constructed/promoted');need(all(m['record']==qualified[m['id']]for m in arm['matches']),'Query lost current guards');retrieval.append(receipt);comparisons.append(dict(query=query,before_ids=[m['id']for m in before['matches']],after_ids=[m['id']for m in arm['matches']],after=receipt['output'],guard=guard,no_ranking_algorithm_change=True,bounded_only=True))
 for ordinal in [23,87,88,89]:
  target=next(r['id']for r in selected if r['ordinal']==ordinal);receipt,value=invoke('exact-current-record-'+str(ordinal),[LAUNCH,ENTRY,'query',target,'--reviewed-only','--limit','1']);hits=value['result']['reviewed_frontier']['matches'];need(len(hits)==1 and hits[0]['id']==target and hits[0]['exact_address']is True and hits[0]['record']==qualified[target],'Exact current field lookup failed');retrieval.append(receipt)
 native=[];ns=read(suite['native_suite']['path'])
 for ident in('positive','changed','partial','hostile-zero-shape','zero-budget'):
  case=next(c for c in ns['native_cases']if c['id']==ident);argv=case['command'][:];ix=argv.index('--config');del argv[ix:ix+2];argv[argv.index('--reviewer')+1]='Theory405-postactivation-public-review';receipt,value=invoke('native-'+ident,argv,case['expected_exit_code']);native.append(native_case(receipt,value,case))
 support_row,support=invoke('actual-support-counts',[LAUNCH,'-c',"import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;e=engine([]);e._verify();print(json.dumps({'rules':len(e._rules),'interfaces':len(e._interfaces)}))"]);need((support['rules'],support['interfaces'])==(25,33),'Support count mismatch')
 # Postactivation retained Source grammar and all four complete-target interfaces.
 prep_row,prep=invoke('policy-view-prepare',['python3','-B','apoly/policy_bound_search_393.py','prepare','--directory',VIEW,'--config',CFG],timeout=300);need(prep['configuration_sha256']==pin(CFG)['sha256'],'Policy view wrong405 config')
 grammar=[];interface_specs=[]
 for c in suite['benchmark_clients']:
  for i,g in enumerate(c['grammar']):
   receipt,value=invoke('grammar-'+c['client_id']+'-'+str(i),['python3','-B','apoly/policy_bound_search_393.py','run','--directory',VIEW,'--','grammar','--output-sort',g['output_sort'],'--limit','4']);payload=value['result'];need(payload['automatic_promotions']==0 and payload['atlas_mutated']is False,'Grammar promotion');need(all(m['execution_binding_admitted_by_this_command']is False for m in payload['result'].get('matches',[])),'Historical declaration falsely executable');grammar.append(dict(client_id=c['client_id'],output_sort=g['output_sort'],receipt=receipt,matched_before_cap=payload['result']['matched_before_cap'],historical_declaration_is_not_native_binding=True))
  interface_specs.append(c)
 def interface_run(c):
  receipt,value=invoke('interface-'+c['client_id'],['python3','-B','apoly/policy_bound_search_393.py','run','--directory',VIEW,'--','interfaces','--output-sort',c['target'],'--given',str(D/'empty-given-v1.json'),'--limit','4'],timeout=suite['source_interface_timeout_seconds']);need(value['historical_verifiers_unmodified']is True and value['returncode']==0,'Source public wrapper');payload=value['result']['result'];need(payload['checker_calls']==0,'Discovery invoked a checker');return dict(client_id=c['client_id'],target=c['target'],receipt=receipt,matched_interfaces=payload['matched_interfaces'],holes=payload['holes'],requests=payload['requests'],checker_calls=0,scope=payload['scope'],bounded=True,full_target_construction_claim=False,automatic_promotions=0)
 with ThreadPoolExecutor(max_workers=2)as pool:interfaces=list(pool.map(interface_run,interface_specs))
 counts_native=dict(inherited_Source_rules=ext['inherited_rules'],inherited_Source_interfaces=ext['inherited_interfaces'],current_entrypoint_rule_union=ext['current_entrypoint_rule_union'],current_entrypoint_interface_union=ext['current_entrypoint_interface_union'],local_Euler_supporting_engine_rules=support['rules'],local_Euler_supporting_engine_interfaces=support['interfaces'],new_native_rules=0,new_native_interfaces=0);need(tuple(counts_native.values())==(427,439,430,440,25,33,0,0),'Native counts differ')
 active();need(pin(CFG)==read(D/'start-v1.json')['configuration']and pin(MANUAL)==read(D/'start-v1.json')['manual'],'Public configuration/manual mutated')
 review=dict(schema='Theory405ActualCurrentPublicReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,authority='Fresh actual postactivation public execution; root may adopt exact receipt.',current_configuration=pin(CFG),current_manual=pin(MANUAL),current_selected_role=selected_ref,publication=pin('theory405-scoped-math-publication-v1.json'),implementation=pin(__file__),start_pins=start,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,aliases_mutated=False,implementations_mutated=False,checked_services_discovered=225,inherited_220_rows_exactly_preserved=True,checked_invocations=checked,manual_commands=manual,literal_fenced_commands=len(manual),native_invocations=native,native_entrypoint=cfg['entrypoint'],reviewed_library=counts,current_info=info_row,service_discovery=discovery_row,supporting_engine_observation=support_row,all_selected_ids_discovered=True,all_selected_records_equal_exact_root_selection=True,all_selected_records_equal_admitted_fields=True,all_selected_current_guards_compared=True,current89_fields=selected_receipt,all_selected_ids_exactly_retrieved=False,exact_cli_query_ordinals=[23,87,88,89],retrieval_invocations=retrieval,default_before_after=comparisons,optional_search_review=optional,benchmark_grammar_probes=grammar,benchmark_interface_probes=interfaces,policy_view_preparation=prep_row,retained_source_no_change=dict(status='FRESH-DECLARATION-AND-INTERFACE-PROBES',scope='All15 hard-obligation declaration queries and all4 complete-target interface discovery calls. No native full-client construction or exhaustive no-path proof.'),cache_contract_boundary='Each qualified public call checks present dependency pins and policy seals. Theory405 optional immutable byte-vector experiment is separately scoped; no mutation-history oracle, atomic live snapshot, execution cache, implicit receiver router or speedup is installed.',goal_scope_achieved=False,limitations=['All89 root rows and current-qualified fields compared exactly; only four explicit anchors and manual examples are separate exact CLI calls.','Five checked services remain separately callable; no checked-to-native cast.','Original64 tensor equations do not close original134 marking, named divisor comparison or integral generation.','Literal/BM25 query matches are candidates retaining guards; no bounded miss establishes nonexistence.','Four full-client probes are registered-interface discovery with empty operands; no full-client theorem.'],**counts_native)
 from finish_campaign_v1 import public_review_counts
 result=public_review_counts(review,{r['id']for r in contracts},pub);save('review-advisory-v1.json',review);save('interface-check-v1.json',dict(status='PASS',automatic_promotions=0,result=result,review=pin(D/'review-advisory-v1.json'),root_install_performed=False));print('PASS actual405 public review',flush=True)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','run']);p.add_argument('--manual');p.add_argument('--execute-after-root-go',action='store_true');a=p.parse_args()
 if a.action=='prepare':need(a.manual,'Exact manual path required');prepare(a.manual)
 else:need(a.execute_after_root_go,'Explicit root activation GO required');run()

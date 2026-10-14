"""Fresh actual Theory408 public review; no execution before explicit root GO.

Shared receipt mechanics adapted from the405 engineering template. Campaign
inputs, cases, counts, qualifiers, and semantic assertions are explicit408.
"""
from pathlib import Path
from hashlib import sha256
import argparse, gzip, json, os, re, shlex, signal, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[4];D=Path(__file__).resolve().parent
sys.path[:0]=[str(R/'apoly'),str(R/'campaign-code/theory408/publication-engineering'),str(R/'campaign-code/theory408/publication-prep')]
import checked_source_service as core
CFG='theory408-search-current-v2.json';MANUAL='theory408-search-manual-v2.md'
LAUNCH='./campaign-code/theory361/run-python.sh';ENTRY='apoly/current_atlas_search_389.py'
RD='campaign-code/theory408/review-runtime/'
VIEW=str(R.parent/'poly_complex-t408-public-policy-view')
OLD_ERRATUM='t405-discussion-geometric-cochain-comparison'
SELECTED='campaign-code/theory408/root/selected-records-input-v1.json'
SELECTION_REVIEW='campaign-code/theory408/review-publication/current-selection-review-v1.json'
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

def checked(ref):
 need(pin(ref['path'])==ref,'Changed frozen input '+ref['path']);return read(ref['path'])

def prepare(manual):
 need(pin(SELECTED)==read(SELECTION_REVIEW)['selected_records'],'Unexpected root selection revision')
 selected=read(SELECTED)['records'];contracts=read('campaign-code/theory408/root/candidate-service-contracts-v2.json')['services']
 previous=read('theory407-scoped-math-publication-v1.json');oldservices=read('atlas-deltas/theory407/checked-source-services-v1.json')['services']
 need(len(selected)==89 and len(contracts)==4 and len(oldservices)==233,'Unexpected actual408 inputs')
 counts=dict(total=previous['cumulative_reviewed_records']+len(selected),scoped_results=previous['cumulative_scoped']+len(selected),pending_questions=previous['cumulative_pending'])
 need(counts==dict(total=2486,scoped_results=2241,pending_questions=245),'Unexpected actual408 count derivation')
 rendered=(R/manual).read_text()
 for key,value in dict(total=counts['total'],scoped=counts['scoped_results'],pending=counts['pending_questions'],new_records=len(selected),new_services=len(contracts),services=len(oldservices)+len(contracts)).items():rendered=rendered.replace('{'+key+'}',str(value))
 literals=commands(rendered);need(literals,'No literal manual commands')
 clients=[]
 for ref in read('campaign-code/theory408/blind-halo/advisory-packet-v1.json')['client_receipts']:
  c=checked(ref);spec=checked(c['client_spec_file'])
  clients.append(dict(client_id=c['client_id'],target=spec['target_interface'],grammar=[dict(obligation=g['obligation_id'],output_sort=g['expected_type'])for g in c['declarations']]))
 need(len(clients)==4 and sum(len(c['grammar'])for c in clients)==15,'Incomplete benchmark sentinel suite')
 cases=[]
 for contract in contracts:
  family={'t408-original-selected-rational-gcd-seven-rule':'recorder','t408-original-L81-geometric-M81-jump':'jump','t408-original-integral-divisor-product':'compact','t408-special84-signed-cycle-constructor':'special'}[contract['id']]
  for kind in ['positive','changed','hostile','wrong-receiver']+(['partial']if 'partial_example'in contract else[]):
   prior=pin(RD+'outputs/'+family+'-'+kind+'-v1.json');receipt=checked(prior)
   inp=receipt['input']if kind=='wrong-receiver'else contract[kind+'_example'];need(pin(inp['path'])==inp,'Service input changed')
   need(inp['sha256']==receipt['input']['sha256'],'Reviewed and public input bytes differ')
   cases.append(dict(family=family,case_class=kind,service_id=contract['id'],input=inp,reference=prior,expected_returncode=receipt['exit_code']))
 need(len(cases)==16,'Unexpected public service case count')
 oldcfg=read('theory407-search-current-v2.json');oldq=checked(oldcfg['reviewed_frontier']['current_receiver_qualifications'])
 effective={q['record_id']:q for q in oldq['qualifications']}
 effective.update({q['record_id']:q for q in read('campaign-code/theory408/root/historical-qualification-admission-v1.json')['qualifications']})
 required=list(effective)
 need(len(required)==26 and len(set(required))==26,'Unexpected current qualification count')
 queries=[dict(name='runtime87-literal-work2',query='Cayley Menger Work2 cubical cup products',before=pin('campaign-code/theory407/review-publication/public/outputs/after-runtime87-literal-work2-output-v1.json.gz'),before_kind='historical407-literal-public-result',guard='Exact receiver and original operand guards remain; lexical misses are bounded by current library, query and limit.')]
 for i,row in enumerate(read(RD+'source-consumer-passes-v1.json')['rows']):
  queries.append(dict(name='source-'+str(i),query=row['query'],before_ids=row['top_ids'],before=row['query_result'],before_kind='historical-source-query',guard=row['guard'],source_id=row['source_id']))
 need(len(queries)==4,'All three guarded source queries required')
 effective=(R/'campaign-code/theory408/publication-engineering/finish_campaign_v3.py').read_text()
 save('effective-closure-interface-v2.py.txt',effective.encode(),True)
 spec=dict(schema='Theory408PostpublicationPreparedSuite-v1',status='PREPARED-NOT-EXECUTED',automatic_promotions=0,root_go_required=True,required_after_activation=True,implementation=pin(__file__),manual_input=pin(manual),expected_rendered_manual_sha256=sha256(rendered.encode()).hexdigest(),literal_commands=literals,required_current_configuration=CFG,required_current_manual=MANUAL,expected_counts=counts,expected_services=len(oldservices)+len(contracts),inherited_services=len(oldservices),previous_publication=pin('theory407-scoped-math-publication-v1.json'),inherited_registry=pin('atlas-deltas/theory407/checked-source-services-v1.json'),required_qualification_ids=required,root_selected_revision=pin(SELECTED),service_contracts=pin('campaign-code/theory408/root/candidate-service-contracts-v2.json'),runtime_reference=pin(RD+'runtime-results-v1.json'),runtime_seal=pin(RD+'seal-runtime-v4.json'),service_cases=cases,native_suite=pin(RD+'native/frozen-suite-v1.json'),benchmark_clients=clients,blind_packet=pin('campaign-code/theory408/blind-halo/advisory-packet-v1.json'),source_consumers=pin(RD+'source-consumer-passes-v1.json'),queries=queries,policy_view=VIEW,source_interface_timeout_seconds=300,closure_interface=pin(D/'effective-closure-interface-v2.py.txt'),root_output_destination='campaign-code/theory408/root/public-validation/review-v1.json',public_mutations=0,scope='All literal fenced recipes; all89 exact selected qualified rows; required26 current qualifications; 16 actual service invocations; six native probes;15 grammar sentinels and4 full-target interfaces using inline policy-view recipes; runtime87 literal and3 guarded source queries. No ranking gain or promotion.')
 save('empty-given-v1.json',[]);save('rendered-manual-v4.md',rendered.encode(),True);save('prepared-suite-v4.json',spec)
 print('PREPARED',len(literals),'literal commands;',len(cases),'service cases; no public calls',flush=True)

def active():
 need((R/'search-current.json').read_bytes()==(R/CFG).read_bytes(),'Current alias is not published408')
 need((R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Manual alias is not published408')
 s=read(D/'prepared-suite-v4.json')
 for key in ['manual_input','implementation','root_selected_revision','service_contracts','runtime_reference','runtime_seal','native_suite','blind_packet','source_consumers','closure_interface']:
  need(pin(s[key]['path'])==s[key],'Prepared dependency changed: '+key)
 need(sha256((R/MANUAL).read_bytes()).hexdigest()==s['expected_rendered_manual_sha256'],'Published manual differs from prepared rendered input')
 need(commands((R/MANUAL).read_text())==s['literal_commands'],'Published literal recipes differ')
 return s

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

def service_run(case):
 inp=case['input'];need(pin(inp['path'])==inp,'Public case input changed');prior=checked(case['reference'])
 receipt,value=invoke('service-'+case['family']+'-'+case['case_class'],['python3','-B','apoly/checked_source_service_qualified.py','execute',case['service_id'],'--input',inp['path']],case['expected_returncode'],timeout=300)
 need(value['service']==case['service_id']and value['status']==prior['result']['status'],'Service identity/status mismatch')
 need(value['native_source_port']is False and value['atlas_mutated']is False and value['automatic_promotions']==0,'Service mutation/cast')
 need(value['output']==prior['result']['output'],'Public nested output differs from sealed reviewed producer')
 semantics={'exact_nested_output_compared':True}
 if case['family']=='compact' and case['case_class'] in ('positive','changed'):
  out=value['output'];need(out['known_cycle_index']==4 and out['exact_constructed_class_identity']is True and out['all_signed_coefficients_integral']is True,'Index4 integral class construction lost')
  need(out['full_primitive_NS_generated']is False and out['full_integral_Hodge40_generation']is False and out['compatible_family_marking']is False,'Integral/family authority exceeded')
  semantics.update(fixed_index4_integral_product_constructor=True,full_primitive_NS_or_family_claim=False)
 if case['family']=='special' and case['case_class'] in ('positive','changed'):
  out=value['output'];need(out['schema']=='Theory408Special84Response-v1' and out['named_Hodge_basis_dimension']==84,'Wrong special84 schema/basis')
  need(set(out['ambient_presentations'])=={'normalized-Fermat-Eomega-square','original-special-a-one-third'},'Two explicit ambient presentations required')
  need(all({'S','A','coefficient_field'}<=set(v) for v in out['ambient_presentations'].values()),'Ambient variety/field data missing')
  need({'S','A','coefficient_embedding'}<=set(out['actual_isomorphism']),'Actual ambient isomorphism missing')
  need(out['complete_named_class']is True and out['class_residual_zero']is True,'Named rational class identity lost')
  need(all(c['ambient_presentation'] in out['ambient_presentations'] and c['dimension']==2 and c['multiplicity']==1 and c['ambient_equations'] and c['ideal_generators'] for c in out['signed_ideal_cycles']),'Cycle containment/equation/multiplicity data missing')
  need(all(out[k]is False for k in ['centered_CM_coordinates','original134_comparison','relative18_specialization_matrix','single_common_coordinate_ring','native_composable']),'Special84 authority exceeded')
  semantics.update(actual_special84_named_rational_basis=True,original_relative18_comparison=False)
 return dict(receipt,service_id=case['service_id'],case_class=case['case_class'],input=inp,prepublication_reference=case['reference'],identical_to_exact_prepublication_result=True,receiver_output_semantics=semantics)

def run():
 suite=active();start=save('start-v2.json',dict(schema='Theory408PublicReviewStart-v1',automatic_promotions=0,configuration=pin(CFG),manual=pin(MANUAL),suite=pin(D/'prepared-suite-v4.json'),implementation=pin(__file__),root_go_received=True,repository_mutations=False))
 cfg=read(CFG);pub=read('theory408-scoped-math-publication-v1.json');contracts=checked(suite['service_contracts'])['services']
 need(cfg['schema']=='Theory408CurrentSearch-v1','Wrong current configuration schema')
 need(set(cfg['reviewed_frontier']['required_qualification_record_ids'])==set(suite['required_qualification_ids']),'Current qualifications differ from expected26')
 def manual_run(item):
  i,c=item;receipt,value=invoke('manual-'+str(i),c['argv'],timeout=300);receipt=dict(receipt,command=c['command'],literal_fenced_command=True)
  if isinstance(value,dict)and'automatic_promotions'in value:need(value['automatic_promotions']==0,'Manual automatic promotion')
  if 'corpus_card_search.py'in c['command']:need(value.get('native_checker_calls',0)==0,'Corpus executed checker')
  return receipt,value
 with ThreadPoolExecutor(max_workers=2)as pool:manual_results=list(pool.map(manual_run,enumerate(suite['literal_commands'])))
 manual=[r for r,v in manual_results];info_row,info=next((r,v)for r,v in manual_results if isinstance(v,dict)and v.get('command')=='info')
 need(info['data']==cfg['data'],'Public info data mismatch');frontier=info['result']['reviewed_frontier'];ext=info['result']['native_composition_extension']
 library=json.loads(core.read_pin(cfg['reviewed_frontier']['manifest']));records=[r for lib in library['libraries']for r in json.loads(core.read_pin(lib['records']))['records']]
 counts=dict(total=len(records),scoped_results=sum(r['record_kind']=='scoped-result'for r in records),pending_questions=sum(r['record_kind']=='pending-question'for r in records))
 need(counts==suite['expected_counts']==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending']),'Actual published counts differ')
 need(frontier['records']==len(records)and set(frontier['ids'])=={r['id']for r in records},'Current info missed records')
 roles=json.loads(core.read_pin(cfg['root_input_versions']));selected_ref=roles['inputs']['selected_records'];need(selected_ref==suite['root_selected_revision'],'Published selected role changed')
 selected=checked(selected_ref)['records'];byid={r['id']:r for r in records};need(len(selected)==89 and all(byid[r['id']]==r for r in selected),'Published89 exact selection mismatch')
 discovery_row,discovery=invoke('all-service-discovery',['python3','-B','apoly/checked_source_service_qualified.py','list'])
 registry=read('atlas-deltas/theory408/checked-source-services-v1.json');old=checked(suite['inherited_registry'])['services']
 need(len(discovery['matches'])==len(registry['services'])==suite['expected_services'],'Actual237 service discovery')
 need(registry['services'][:len(old)]==old,'Inherited233 rows changed')
 need({r['id']for r in registry['services'][len(old):]}=={r['id']for r in contracts},'Published service suffix differs')
 with ThreadPoolExecutor(max_workers=2)as pool:service_calls=list(pool.map(service_run,suite['service_cases']))
 # Current rows are obtained from the actual public qualified owner, then
 # compared to the current CLI/ranker outputs including all mandatory guards.
 from reviewed_frontier_qualified import QualifiedReviewedFrontier
 owner=QualifiedReviewedFrontier(cfg)
 try:
  qualified={r['id']:owner.current_view(r)for r in owner._records};selected_views=[]
  for row in selected:
   view=qualified[row['id']];need(view['automatic_promotions']==0 and view['semantic_executable']is False and view['native_ports']==0 and view['guards'],'Qualified selected authority/guard missing')
   need(set(row['guards'])<=set(view['guards']),'Selected guard lost')
   selected_views.append(dict(id=row['id'],ordinal=row['ordinal'],current_view_sha256=sha256(core.canonical(view)).hexdigest(),guards_preserved=True,remaining_operand=view.get('remaining_operand'),current_status=view.get('current_local_status',view.get('status'))))
  required_views=[]
  for ident in suite['required_qualification_ids']:
   view=qualified[ident];q=owner._qualifications[ident]
   need(view['statement']==q['current_statement']and set(q['current_guards'])<=set(view['guards']),'Mandatory current qualification lost')
   required_views.append(dict(id=ident,current_view_sha256=sha256(core.canonical(view)).hexdigest(),current_statement=view['statement'],current_guards=q['current_guards']))
  for correction in read('campaign-code/theory408/root/historical-qualification-admission-v1.json')['qualifications']:
   view=qualified[correction['record_id']];need(view['statement']==correction['current_statement'] and set(correction['current_guards'])<=set(view['guards']),'Cumulative historical correction missing from current qualified owner')
  residual_views=[]
  for amendment in read('campaign-code/theory408/review-publication/qualification-extension-v1/residual-amendments-v1.json')['amendments']:
   view=qualified[amendment['record_id']];original=byid[amendment['record_id']]
   need(view['remaining_operand']==amendment['retained_residual'],'Corrected current residual not projected')
   need(view['historical_remaining_operand']==original['remaining_operand'],'Historical residual lost')
   need(set(amendment['current_guard_additions'])<=set(view['guards']),'Historical next-test precedence guard lost')
   residual_views.append(dict(record_id=view['id'],remaining_operand=view['remaining_operand'],historical_remaining_operand=view['historical_remaining_operand'],superseded_next_test_explicitly_guarded=True))
  need(len(residual_views)==8,'Expected eight exact residual projections')
  oldview=qualified[OLD_ERRATUM];oldtext=json.dumps(oldview).lower();need('float'in oldtext and 'coerc'in oldtext and 'exact'in oldtext and 'correct'in oldtext,'Old405 float-coercion erratum missing')
  optional=[]
  for receipt,value in manual_results:
   if 'current_field_ranker_v1.py'not in str(receipt['command']):continue
   need(value['library_records']==counts['total']and value['native_checker_calls']==0 and value['atlas_mutations']==0 and value['returned_guards_unchanged']is True,'Optional ranking boundary')
   need(all(m['record']==qualified[m['id']]for m in value['matches']),'Optional query lost qualification')
   optional.append(dict(invocation=receipt,mode=value['mode'],ids=[m['id']for m in value['matches']],ranking_gain_claimed=False))
  for receipt,value in manual_results:
   if isinstance(value,dict)and value.get('command')=='query':
    arm=value['result']['reviewed_frontier'];need(all(m['record']==qualified[m['id']]for m in arm['matches']),'Manual query lost current fields')
  owner.verify()
 finally:owner.close()
 selected_receipt=save('current89-qualified-fields-v1.json',dict(schema='Theory408Current89QualifiedFields-v1',status='PASS',automatic_promotions=0,selected=selected_ref,rows=selected_views,exact_admitted_records_equal=True,individual_public_cli_calls_claimed=False))
 residual_receipt=save('current8-residual-projections-v1.json',dict(schema='Theory408ActualResidualProjectionReview-v1',status='PASS',automatic_promotions=0,rows=residual_views))
 qualifications_receipt=save('current26-required-qualifications-v1.json',dict(schema='Theory408Current26RequiredQualifications-v1',status='PASS',automatic_promotions=0,configuration_field='reviewed_frontier.required_qualification_record_ids',qualifications=cfg['reviewed_frontier']['current_receiver_qualifications'],rows=required_views,old405_float_coercion_erratum_retained=True))
 retrieval=[];comparisons=[]
 for query in suite['queries']:
  receipt,value=invoke('after-'+query['name'],[LAUNCH,ENTRY,'query',query['query'],'--reviewed-only','--limit','4'])
  arm=value['result']['reviewed_frontier'];need(arm['native_checker_calls']==0 and arm['atlas_mutations']==0,'Query constructed/promoted')
  need(all(m['record']==qualified[m['id']]for m in arm['matches']),'Query lost current guards')
  before_ids=query.get('before_ids')
  if before_ids is None:before_ids=[m['id']for m in checked(query['before'])['result']['reviewed_frontier']['matches']]
  else:need(pin(query['before']['path'])==query['before'],'Historical source query changed')
  retrieval.append(receipt);comparisons.append(dict(query=query['query'],before_ids=before_ids,after_ids=[m['id']for m in arm['matches']],before=query['before'],before_kind=query['before_kind'],after=receipt['output'],guard=query['guard'],no_ranking_algorithm_change=True,ranking_gain_claimed=False,bounded_only=True))
 anchors=[next(row['id']for row in selected if row['ordinal']==ordinal)for ordinal in [8,13,14,23,41,49,64,83,87,88,89]]+[OLD_ERRATUM]
 for i,target in enumerate(anchors):
  receipt,value=invoke('exact-current-record-'+str(i),[LAUNCH,ENTRY,'query',target,'--reviewed-only','--limit','1']);hits=value['result']['reviewed_frontier']['matches']
  need(len(hits)==1 and hits[0]['id']==target and hits[0]['exact_address']is True and hits[0]['record']==qualified[target],'Exact current lookup failed')
  retrieval.append(receipt)
 native=[];ns=checked(suite['native_suite'])
 for ident in ['positive','changed','partial','hostile-zero-shape','hostile-source-sort','zero-budget']:
  case=next(c for c in ns['native_cases']if c['id']==ident);argv=case['command'][:];ix=argv.index('--config');del argv[ix:ix+2];argv[argv.index('--reviewer')+1]='Theory408-postactivation-public-review'
  receipt,value=invoke('native-'+ident,argv,case['expected_exit_code'])
  if case['expected_exit_code']:
   error=read(receipt['stderr']['path']);need(error['status']=='rejected' and 'raw EulerRequest388 objects only' in error['reason'],'Native source-sort guard lost');result=dict(status='rejected',checker_calls=0)
  else:
   result=value['result']['result'];need(value['automatic_promotions']==0 and value['atlas_mutated']is False,'Native mutation')
  need(result['status']==case['expected_status']and result['checker_calls']==case['expected_checker_calls'],'Native outcome changed')
  native.append(dict(receipt,case_class='hostile'if ident.startswith('hostile')else ident,case_id=ident,checker_calls=result['checker_calls'],result_status=result['status'],input=case['given'],request=case['request'],goal=case['goal'],checker_budget=case['checker_budget']))
 support_row,support=invoke('actual-support-counts',[LAUNCH,'-c',"import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;e=engine([]);e._verify();print(json.dumps({'rules':len(e._rules),'interfaces':len(e._interfaces)}))"])
 need((support['rules'],support['interfaces'])==(25,33),'Support count mismatch')
 prep_row,prep=invoke('policy-view-prepare',['python3','-B','apoly/policy_bound_search_393.py','prepare','--directory',VIEW,'--config',CFG],timeout=300)
 need(prep['configuration_sha256']==pin(CFG)['sha256'],'Policy view has wrong408 config')
 def grammar_run(item):
  c,i,g=item;receipt,value=invoke('grammar-'+c['client_id']+'-'+str(i),['python3','-B','apoly/policy_bound_search_393.py','run','--directory',VIEW,'--','grammar','--output-sort',g['output_sort'],'--limit','4'])
  payload=value['result'];need(payload['automatic_promotions']==0 and payload['atlas_mutated']is False,'Grammar promotion')
  need(all(m['execution_binding_admitted_by_this_command']is False for m in payload['result'].get('matches',[])),'Historical declaration falsely executable')
  return dict(client_id=c['client_id'],obligation=g['obligation'],output_sort=g['output_sort'],receipt=receipt,matched_before_cap=payload['result']['matched_before_cap'],historical_declaration_is_not_native_binding=True)
 with ThreadPoolExecutor(max_workers=2)as pool:grammar=list(pool.map(grammar_run,[(c,i,g)for c in suite['benchmark_clients']for i,g in enumerate(c['grammar'])]))
 def interface_run(c):
  receipt,value=invoke('interface-'+c['client_id'],['python3','-B','apoly/policy_bound_search_393.py','run','--directory',VIEW,'--','interfaces','--output-sort',c['target'],'--given',str(D/'empty-given-v1.json'),'--limit','4'],timeout=suite['source_interface_timeout_seconds'])
  need(value['historical_verifiers_unmodified']is True and value['returncode']==0,'Source public wrapper failed')
  payload=value['result']['result'];need(payload['checker_calls']==0,'Discovery invoked a checker')
  return dict(client_id=c['client_id'],target=c['target'],receipt=receipt,matched_interfaces=payload['matched_interfaces'],holes=payload['holes'],requests=payload['requests'],checker_calls=0,scope=payload['scope'],bounded=True,full_target_construction_claim=False,automatic_promotions=0)
 with ThreadPoolExecutor(max_workers=2)as pool:interfaces=list(pool.map(interface_run,suite['benchmark_clients']))
 counts_native=dict(inherited_Source_rules=ext['inherited_rules'],inherited_Source_interfaces=ext['inherited_interfaces'],current_entrypoint_rule_union=ext['current_entrypoint_rule_union'],current_entrypoint_interface_union=ext['current_entrypoint_interface_union'],local_Euler_supporting_engine_rules=support['rules'],local_Euler_supporting_engine_interfaces=support['interfaces'],new_native_rules=0,new_native_interfaces=0)
 need(tuple(counts_native.values())==(427,439,430,440,25,33,0,0),'Native counts differ')
 active();need(pin(CFG)==read(D/'start-v2.json')['configuration']and pin(MANUAL)==read(D/'start-v2.json')['manual'],'Public configuration/manual mutated')
 review=dict(schema='Theory408ActualCurrentPublicReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,authority='Fresh actual postactivation public execution; root may adopt exact receipt.',current_configuration=pin(CFG),current_manual=pin(MANUAL),current_selected_role=selected_ref,publication=pin('theory408-scoped-math-publication-v1.json'),implementation=pin(__file__),start_pins=start,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,aliases_mutated=False,implementations_mutated=False,checked_services_discovered=len(discovery['matches']),inherited_233_rows_exactly_preserved=True,checked_invocations=service_calls,manual_commands=manual,literal_fenced_commands=len(manual),native_invocations=native,native_entrypoint=cfg['entrypoint'],reviewed_library=counts,current_info=info_row,service_discovery=discovery_row,supporting_engine_observation=support_row,all_selected_ids_discovered=True,all_selected_records_equal_exact_root_selection=True,all_selected_records_equal_admitted_fields=True,all_selected_current_guards_compared=True,current89_fields=selected_receipt,current_required_qualification_count=len(required_views),current26_qualifications=qualifications_receipt,current8_residuals=residual_receipt,old405_float_coercion_erratum_retrieved=True,all_selected_ids_exactly_retrieved=False,exact_cli_query_ids=anchors,retrieval_invocations=retrieval,default_before_after=comparisons,optional_search_review=optional,benchmark_grammar_probes=grammar,benchmark_interface_probes=interfaces,policy_view_preparation=prep_row,retained_source_no_change=dict(status='FRESH-DECLARATION-AND-INTERFACE-PROBES',scope='All15 hard-obligation declaration queries and all4 complete-target interface discovery calls. No native full-client construction or exhaustive no-path proof.'),ranking_gain_claimed=False,goal_scope_achieved=False,limitations=['All89 admitted rows and qualified views compared exactly; six anchors and manual examples are separate exact CLI calls.','Four services remain separately callable; no checked-to-native cast.','Six frozen current rows require the mandatory epsilon/fixed-window Thorin qualifications; actual current public results retain them.','Compact integral22 and primitiveNS18 are completed; actual equations still generate index4. Special84 has a named rational basis but no original relative18 converter.','Historical query results are frozen before inputs; no query-ranking improvement or retrospective execution is claimed.','Fixed-product inverse conic and integral lattice products are scoped results; no general Hodge, full integral generation, family transport, native growth or compound-parent closure is inferred.'],**counts_native)
 from finish_campaign_v3 import public_review_counts,checked_pin_tree
 result=public_review_counts(review,{r['id']for r in contracts},pub);checked_pin_tree(review)
 need({'positive','changed','partial','hostile','zero-budget'}<={x['case_class']for x in native},'Closure native case categories missing')
 save('review-advisory-v1.json',review);save('interface-check-v1.json',dict(schema='Theory408PublicClosureInterfaceCheck-v1',status='PASS',automatic_promotions=0,result=result,review=pin(D/'review-advisory-v1.json'),effective_source=suite['closure_interface'],native_count_fields_checked=True,root_install_performed=False))
 files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-public-review-v1.json'and '__pycache__'not in p.parts]
 save('seal-public-review-v1.json',dict(schema='Theory408PublicReviewSeal-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,files=files,file_count=len(files),authority='Advisory postactivation public execution; root adoption required'))
 print('PASS actual408 public review;16 service calls;',len(manual),'literal commands;89 qualified rows;26 qualifications;6 native cases;15 grammar and4 full-target probes',flush=True)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','run']);p.add_argument('--manual');p.add_argument('--execute-after-root-go',action='store_true');args=p.parse_args()
 if args.action=='prepare':need(args.manual,'Exact manual path required');prepare(args.manual)
 else:need(args.execute_after_root_go,'Explicit root activation GO required');run()

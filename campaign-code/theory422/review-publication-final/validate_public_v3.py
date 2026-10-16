"""Fresh actual422 public validation. Prepare is read-only outside this directory.
Run requires explicit root activation; no previous public outcome is copied.
"""
from pathlib import Path
from hashlib import sha256
import argparse,ast,copy,gzip,json,os,re,shlex,shutil,subprocess,time
from fractions import Fraction
from math import lcm
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
CONFIG='theory422-search-current-v1.json';MANUAL='theory422-search-manual-v1.md';CP=MP=None
CANDIDATES='campaign-code/theory422/runtime/candidate-service-contract-proposals-v3.json'
REVIEW='campaign-code/theory422/review-runtime/advisory-review-v1.json'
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
 route=['python3','apoly/policy_bound_search_417.py','run','--directory','../poly_complex-theory422-search-view','--'];extras=[];inputs=[]
 services=read(CANDIDATES)['services'];need(len(services)==5,'Five current contracts required')
 for s in services:
  family=s['family']
  for kind in ['positive','changed','hostile']:
   if kind=='hostile':
    q=copy.deepcopy(read(s['positive']['path']));q['parameters']['receiver']='unprovided-larger-original-receiver';p=D/'inputs'/(family+'-hostile.json');put(p,q);p=str(p.relative_to(R))
   else:p=s[kind]['path'];need(pin(p)==s[kind],'Changed contract request pin')
   inputs.append(pin(p));extras.append(dict(name=kind+'-'+family,command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute',s['id'],'--input',p],kind='service',service_id=s['id'],case_class=kind,expected_returncode=0 if kind!='hostile'else 2))
 # The repaired rational sign path must be exercised publicly, not inferred.
 need(read(next(s for s in services if s['family']=='moment-arity4')['changed']['path'])['parameters']['g']=='5/3','Mandatory nondyadic sign control absent')
 p='campaign-code/theory422/runtime/requests/moment-arity4-zero-obstruction-v2.json';inputs.append(pin(p));extras.append(dict(name='moment-zero-obstruction',command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute','t422-moment-arity4-checked-v1','--input',p],kind='service',service_id='t422-moment-arity4-checked-v1',case_class='partial-obstruction',expected_returncode=0))
 q=copy.deepcopy(read(next(s for s in services if s['family']=='fractional-reciprocal')['positive']['path']));q['parameters'].update(u='1',a='1/8',s_real='2',s_imag='1',absolute_error='1/10000000');p=D/'inputs'/'fractional-cap-control.json';put(p,q);inputs.append(pin(p));extras.append(dict(name='fractional-cap-control',command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute','t422-fractional-reciprocal-checked-v1','--input',str(p.relative_to(R))],kind='service',service_id='t422-fractional-reciprocal-checked-v1',case_class='operational-cap-control',allowed_returncodes=[0,2,3],expected_returncode=0))
 suite_path='campaign-code/theory417/runtime/native/frozen-cases-v2.json';suite=read(suite_path)['cases']
 tail=['--request','campaign-code/theory417/runtime/native/public-ready-request-v2.json','--goal','campaign-code/theory417/runtime/native/public-ready-goal-v2.json','--execute','--reviewer','Theory422-independent-public-review','--evidence',str((D/'plan-v2.json').relative_to(R)),'--max-steps','2']
 for name,kind in [('quartic-factor1','positive'),('degree10-factor2','changed'),('callback-one','partial'),('changed-factor-ideal','hostile')]:
  case=next(c for c in suite if c['name']==name);p=D/'inputs'/f'{name}.json';put(p,case['given']);inputs.append(pin(p));extras.append(dict(name='native-'+name,command=route+['native','--given',str(p.relative_to(R)),*tail,'--checker-budget',str(case['checker_budget'])],kind='native',case_class=kind,expected_status=case['expected_status'],expected_returncode=0))
 extras.extend([dict(name='policy-config-override',command=route+['--c=other.json','info'],kind='guard',expected_returncode=2),dict(name='current-record-inventory',command=['python3','-B',str((D/'public_inventory_v1.py').relative_to(R))],kind='inventory',expected_returncode=0),dict(name='installed-support-counts',command=['/usr/bin/python3.14','-I','-B',str((D/'public_supporting_counts_v1.py').relative_to(R))],kind='support',expected_returncode=0)])
 checked=[shlex.split(l)for l in lines if 'apoly/checked_source_service_qualified.py'in l and ' execute 'in l];need({c[c.index('execute')+1]for c in checked}=={s['id']for s in services},'Manual must exercise five current services')
 for cmd in map(shlex.split,lines):
  for flag in ('--input','--given','--request','--goal'):
   if flag in cmd:inputs.append(pin(cmd[cmd.index(flag)+1]))
 plan=dict(schema='Theory422IndependentPublicPlan-v1',status='PREPARED-NOT-EXECUTED',root_activation_required=True,automatic_promotions=0,implementation=pin(__file__),manual_input=pin(manual_input),candidate_contracts=pin(CANDIDATES),independent_runtime_review=pin(REVIEW),native_suite=pin(suite_path),input_pins=inputs,helpers=[pin(D/'public_inventory_v1.py'),pin(D/'public_supporting_counts_v1.py')],manual_commands=[dict(name=f'manual-{i+1:02}',literal=l,command=shlex.split(l),expected_returncode=0)for i,l in enumerate(lines)],literal_fenced_commands=len(lines),extra_cases=extras,substantive_research_effort=0,protected_paper_to_execution_effort=0,scope='Actual changed public wiring validation only; no new mathematical or training evidence.',inventory_policy='All89 direct current_view equality checks plus representative literal public API queries.',expected_counts=dict(services=303,retained_service_prefix=298,selected_records=89,Source_rules=427,Source_interfaces=439,native_union_rules=436,native_union_interfaces=443,supporting_rules=24,supporting_interfaces=33,new_native_rules=0,new_native_interfaces=0),analytic_cap_policy='A valid hardest declared-domain input may certify, refuse its internal precision/work cap, or stop at the admitted dispatcher time budget. Preserve observed outcome and never turn an operational refusal into impossibility.')
 put(D/'plan-v3.json',plan);print(json.dumps(dict(status=plan['status'],plan=pin(D/'plan-v3.json'),literal_commands=len(lines))))
def stable():
 need(pin(CONFIG)==CP and pin(MANUAL)==MP,'Frozen public configuration/manual changed');need((R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes(),'Config alias inactive');need((R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Manual alias inactive')
def invoke(case):
 stable();cmd=case['command'];rp=D/'outputs'/(case['name']+'-receipt.json');inputs={f:pin(cmd[cmd.index(f)+1])for f in('--input','--given','--request','--goal')if f in cmd}
 if rp.exists():
  row=read(rp);need(row['command']==cmd and row['configuration']==CP and row['manual']==MP and row['command_input_pins']==inputs,'Resume mismatch');need(pin(row['output']['path'])==row['output']and pin(row['stderr']['path'])==row['stderr'],'Changed output');out=gzip.decompress((R/row['output']['path']).read_bytes());err=gzip.decompress((R/row['stderr']['path']).read_bytes())
 else:
  start=time.monotonic()
  try:p=subprocess.run(cmd,cwd=R,capture_output=True,timeout=600,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'));code=p.returncode;out=p.stdout;err=p.stderr;timedout=False
  except subprocess.TimeoutExpired as ex:code=-124;out=ex.stdout or b'';err=ex.stderr or b'';timedout=True
  op=D/'outputs'/(case['name']+'-stdout.json.gz');ep=D/'outputs'/(case['name']+'-stderr.txt.gz');freeze(op,gzip.compress(out,mtime=0));freeze(ep,gzip.compress(err,mtime=0))
  row=dict(name=case['name'],command=cmd,literal_command=case.get('literal'),configuration=CP,manual=MP,command_input_pins=inputs,returncode=code,expected_returncode=case['expected_returncode'],allowed_returncodes=case.get('allowed_returncodes',[case['expected_returncode']]),output=pin(op),stderr=pin(ep),elapsed_seconds=round(time.monotonic()-start,4),timed_out=timedout,passed=code in case.get('allowed_returncodes',[case['expected_returncode']]),automatic_promotions=0);put(rp,row)
 need(row['passed'],case['name']+' failed: '+err[:1200].decode(errors='replace')+' '+out[:500].decode(errors='replace'));stable();print('PUBLIC',case['name'],'exit',row['returncode'],flush=True);return row,json.loads(out or err)
def unwrap(out):return out['result']if out.get('schema')=='PolicyBoundSearchResult-v2'else out

def cleanup_view(preparation):
 view=R.parent/'poly_complex-theory422-search-view';receipt=D/'policy-view-cleanup-v1.json'
 if receipt.exists():need(read(receipt)['removed']is True and not view.exists(),'Unexpected recreated view');return pin(receipt)
 need(view.is_dir()and not view.is_symlink()and view.parent.resolve()==R.parent.resolve()and view.resolve()!=R,'Exact disposable sibling view required');meta=(view/'.policy-search-view.json').read_bytes();m=json.loads(meta)
 need(m['repository']==str(R)and Path(m['directory']).resolve()==view.resolve()and m['configuration']==CONFIG and m['configuration_sha256']==CP['sha256'],'View metadata differs');actual=json.loads(gzip.decompress((R/preparation['output']['path']).read_bytes()));need(actual==m and preparation['passed'],'View preparation mismatch')
 before=pin('AGENTS.md');shutil.rmtree(view);need(not view.exists()and pin('AGENTS.md')==before,'View cleanup changed policy');stable();put(receipt,dict(schema='Theory422DisposablePublicViewCleanup-v1',status='PASS',automatic_promotions=0,directory=str(view),created_by=pin(D/'outputs'/(preparation['name']+'-receipt.json')),metadata_sha256=sha256(meta).hexdigest(),removed=True,live_policy_unchanged=True,public_config_manual_unchanged=True,reason='Exact disposable view removed before publication mutations/closure scans. Shared files never edited.'));return pin(receipt)
def polynomial(text):
 def add(a,b,sgn=1):
  out=dict(a)
  for k,v in b.items():out[k]=out.get(k,Fraction(0))+sgn*v
  return {k:v for k,v in out.items()if v}
 def mul(a,b):
  out={}
  for i,x in a.items():
   for j,y in b.items():out[i+j]=out.get(i+j,Fraction(0))+x*y
  return {k:v for k,v in out.items()if v}
 def parse(n):
  if isinstance(n,ast.Constant)and type(n.value)is int:return {0:Fraction(n.value)}if n.value else{}
  if isinstance(n,ast.Name)and n.id=='v':return {1:Fraction(1)}
  if isinstance(n,ast.UnaryOp)and isinstance(n.op,(ast.UAdd,ast.USub)):return {k:(-v if isinstance(n.op,ast.USub)else v)for k,v in parse(n.operand).items()}
  if isinstance(n,ast.BinOp):
   a=parse(n.left)
   if isinstance(n.op,ast.Pow):
    need(isinstance(n.right,ast.Constant)and type(n.right.value)is int and 0<=n.right.value<=100,'Bounded polynomial exponent');out={0:Fraction(1)}
    for _ in range(n.right.value):out=mul(out,a)
    return out
   b=parse(n.right)
   if isinstance(n.op,ast.Add):return add(a,b)
   if isinstance(n.op,ast.Sub):return add(a,b,-1)
   if isinstance(n.op,ast.Mult):return mul(a,b)
   if isinstance(n.op,ast.Div):need(set(b)=={0}and b[0]!=0,'Constant polynomial divisor');return {k:v/b[0]for k,v in a.items()}
  raise ValueError('Unsupported exact polynomial expression')
 return parse(ast.parse(text.replace('^','**'),mode='eval').body)
def root_payload(sid,math,request):
 need(math['automatic_promotions']==0 and math.get('native_composable',False)is False and math['input']==request,'Root payload authority/receiver')
 if sid=='t422-ns-differential-checked-v1':
  need(math['schema']=='Theory422NSDifferentialRecipe-v1'and math['geometric_periods_computed']is False,'NS expression boundary');ref=pin('campaign-code/theory422/root/ns-elliptic-rr-output-v2.json');need(math['basis_pin']==ref,'NS exact basis pin');block=next(b for b in read(ref['path'])['blocks']if(b['epsilon'],b['s_exponent'],b['p_exponent'])==(request['epsilon'],request['j'],request['k']));need(math['block_dimension']==block['dimension']==len(request['coefficients'])and math['compact_divisor_bounds']==block['divisor_lower_orders'],'NS block/divisor bounds')
  for field in ['a','b']:
   expected={}
   for q,b in zip(request['coefficients'],block['basis']):
    for degree,c in polynomial(b[field]).items():expected[degree]=expected.get(degree,Fraction(0))+Fraction(q)*c
   expected={k:v for k,v in expected.items()if v};need(polynomial(math[field])==expected,'Exact NS rational polynomial combination '+field)
  need(all(polynomial(math['denominator'])==polynomial(b['denominator'])for b in block['basis']),'NS common denominator');need(math['zero_differential']==(not polynomial(math['a'])and not polynomial(math['b'])),'NS zero criterion');need(math['proof']=='campaign-code/theory422/root/ns-elliptic-derivation-v1.md'and math['base_equation']=='w^2=(v^2+1)*(v^2+9)','NS geometric carrier/proof')
 else:
  need(sid=='t422-octic-family-checked-v1'and math['schema']=='Theory422MarkedOcticFamilyRecipe-v2','Exact octic payload schema');need(math['proof']==pin('campaign-code/theory422/root/octic-family-derivation-v2.md'),'Operative Neron proof');r=Fraction(request['r']);s=Fraction(request['s']);d=lcm(r.denominator,s.denominator);b=math['bounds'];need(b==dict(raw_support_terms_at_most=65536,support_degree=896,clears_every_displayed_coefficient=2**19*d,absolute_rational_degree_at_most=str(112*max(abs(r),abs(s))),cleared_integral_degree_at_most=int(58720256*max(abs(r*d),abs(s*d))),bound_is_integral_saturation_index=False),'Exact octic rational degree/clearing bounds');need('Connected component'in math['family_parameters']['selected_component']and'saturating'in math['moving_ideal_recipe'],'Smooth selected branch and retained saturation')

def run():
 global CP,MP
 plan=read(D/'plan-v3.json');need(plan['response_schema_qualification']==pin(D/'response-schema-qualification-v1.json'),'Reviewer qualification changed');need(plan['implementation']==pin(__file__)and plan['manual_input']==pin(plan['manual_input']['path']),'Plan changed');need(plan['candidate_contracts']==pin(CANDIDATES)and plan['independent_runtime_review']==pin(REVIEW),'Contract/review changed')
 for p in plan['helpers']+plan['input_pins']+[plan['native_suite']]:need(pin(p['path'])==p,'Changed dependency '+p['path'])
 CP=pin(CONFIG);MP=pin(MANUAL);stable();cfg=read(CONFIG);need(cfg['entrypoint']=='apoly/current_atlas_search_417.py','Wrong frontend');need(commands((R/MANUAL).read_text())==[x['literal']for x in plan['manual_commands']],'Published literal recipes differ')
 registry=read(cfg['checked_source_services']['manifest']['path']);reg=registry['services'];old_registry=read('atlas-deltas/theory421/checked-source-services-v1.json');old=old_registry['services'];by={s['id']:s for s in read(CANDIDATES)['services']}
 need(len(reg)==303 and len(old)==298 and reg[:298]==old and {s['id']for s in reg[298:]}==set(by),'Registry boundary');need(registry['receiver_qualifications']==old_registry['receiver_qualifications']and registry['required_qualification_service_ids']==old_registry['required_qualification_service_ids'],'Inherited qualifications changed')
 root_contracts=read('campaign-code/theory422/root/candidate-service-contracts-v1.json')['services'];
 decision=read(read('campaign-code/theory422/root/publication-contract-v1.json')['root_publication_decisions']['path']);authority=decision['checked_service_authorities']
 need(reg[298:]==[dict(s,authority=authority[s['id']])for s in root_contracts],'Registry differs beyond exact root-admitted authority')
 manual=[];extra=[];checked=[];native=[];info=writteninfo=inventory=support=discovery=preparation=None;queries=[];corpus=[];optional=[]
 def service(row,out,sid,kind):
  need(out['automatic_promotions']==0,'Dispatcher authority');inner=out.get('output',{});math=inner.get('output',{})
  if row['returncode']==0:
   need(out['status']=='checked','Dispatcher status');need(inner['schema']==by[sid]['output_schema']and inner['automatic_promotions']==0 and inner['native_composable']is False,'Wrapper boundary')
   if kind=='partial-obstruction':need(inner['status']=='REJECTED-SUPPLIED-LOWER-OPERATIONS'and math['nonzero_obstructions']>0 and math['alternative_lower_operations_open']is True,'Missing exact retained-lower-operation obstruction')
   else:
    need(inner['status']=='CHECKED-INSTANCE','Checked instance missing')
    if sid in ('t422-ns-differential-checked-v1','t422-octic-family-checked-v1'):root_payload(sid,math,read(row['command'][row['command'].index('--input')+1])['parameters'])
    else:need(math['status']=='PASS','Nested successful computation missing')
  elif row['returncode']==3:
   need(kind=='operational-cap-control'and out['status']=='budget-stop'and out['mathematical_obstruction_claimed']is False,'Unexpected public timeout')
  else:
   need(out['status']in('execution-failed','rejected','guard-rejected'),'Unexpected refusal status');need(inner.get('status')=='REJECTED'or out['status']=='rejected','Missing strict rejection')
   if kind=='operational-cap-control':need(any(s in inner.get('reason','')for s in ['work budget','precision refusal','not certified']),'Refusal must be actual operational limit')
   need(not any(k in inner for k in ['real_interval','imag_interval','certificate']),'Refusal emitted certificate')
  return dict(row,service_id=sid,case_class=kind,input=pin(row['command'][row['command'].index('--input')+1]),dispatcher_status=out['status'],nested_status=inner.get('status'),mathematical_status=math.get('status'),operational_refusal=row['returncode']!=0 and kind=='operational-cap-control')
 # Literal ordering is material: seven written commands, then sole view prepare,
 # followed by its native info, optional reranker and current service examples.
 for case in plan['manual_commands']:
  row,out=invoke(case);manual.append(row);cmd=case['command']
  if 'apoly/policy_bound_search_417.py'in cmd:
   if 'prepare'in cmd:need(preparation is None and out['only_substitution']=='AGENTS.md','Unexpected view preparation');preparation=row;print('POLICY_VIEW_READY_NO_MUTATIONS_UNTIL_REVIEW_FINISHED',flush=True)
   elif 'info'in cmd:info=(row,out)
  elif 'apoly/reviewed_frontier_qualified.py'in cmd:
   if 'info'in cmd:writteninfo=(row,out)
   else:
    ident=cmd[cmd.index('query')+1];matches=out['matches'];need(matches and matches[0]['id']==ident and matches[0]['exact_address']is True,'Exact reviewed lookup failed');queries.append(dict(row,record_id=ident))
  elif 'apoly/checked_source_service_qualified.py'in cmd:
   if 'execute'in cmd:checked.append(service(row,out,cmd[cmd.index('execute')+1],'changed'))
   else:need(set(by)=={s['id']for s in out['matches']},'Service discovery mismatch');need(all(s==next(r for r in reg if r['id']==s['id'])for s in out['matches']),'Discovered contract differs');discovery=row
  elif 'apoly/corpus_card_search.py'in cmd:need(out.get('automatic_promotions')==0,'Corpus authority');corpus.append(row)
  elif 'core_field_search_v1.py'in cmd[2]:
   need(out['guards_preserved']is True and out['native_execution']is False and out['Source_instances']==out['native_checker_calls']==out['automatic_promotions']==out['atlas_mutations']==0,'Optional reranker authority');need(out['configuration']['sha256']==CP['sha256'],'Optional configuration');optional.append(row)
  else:raise ValueError('Unreviewed literal command '+str(cmd))
 with ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(invoke,plan['extra_cases']))
 for case,(row,out)in zip(plan['extra_cases'],results):
  extra.append(row);kind=case['kind']
  if kind=='service':checked.append(service(row,out,case['service_id'],case['case_class']))
  elif kind=='native':
   need(out['current_native_admission_checked_before_and_after']is True,'Native boundary');inner=unwrap(out)['result']['result'];need(inner['status']==case['expected_status'],'Native status')
   if case['case_class']=='partial':need(bool(inner['partial_constructions']),'Useful partial missing')
   native.append(dict(row,case_class=case['case_class'],terminal_status=inner['status'],actual_checker_calls=inner['checker_calls'],execution_route=out['execution_route']))
  elif kind=='guard':need(out['status']=='rejected','Policy override accepted')
  elif kind=='inventory':need(out['status']=='PASS'and out['selected_count']==89 and out['exact_binding_sets_preserved'],'Inventory mismatch');inventory=(row,out)
  elif kind=='support':need((out['rules'],out['interfaces'],out['checker_calls'])==(24,33,0),'Support counts');support=(row,out)
 need(all(x is not None for x in(info,writteninfo,inventory,support,discovery,preparation))and len(corpus)==2 and len(queries)==3 and len(optional)==1,'Missing observations')
 for sid in by:need({'positive','changed','hostile'}<={r['case_class']for r in checked if r['service_id']==sid},'Incomplete service cases '+sid)
 observed=unwrap(info[1])['result'];ext=observed['native_principal_product_extension'];need((ext['inherited_Source_rules'],ext['inherited_Source_interfaces'],ext['current_entrypoint_rule_union'],ext['current_entrypoint_interface_union'])==(427,439,436,443),'Native counts');pub=read('theory422-scoped-math-publication-v1.json');counts=inventory[1]['library_counts'];need(counts==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending']),'Library counts');need(observed['reviewed_frontier']['records']==counts['total']and writteninfo[1]['records']==counts['total'],'Info counts');need((pub['new_native_rules'],pub['new_native_interfaces'])==(0,0),'Unexpected native additions');
 expected_manual=(R/plan['manual_input']['path']).read_text()
 for key,value in dict(total=counts['total'],scoped=counts['scoped_results'],pending=counts['pending_questions'],new_records=89,new_services=5,services=303).items():expected_manual=expected_manual.replace('{'+key+'}',str(value))
 need((R/MANUAL).read_text()==expected_manual,'Published manual differs beyond exact count interpolation');cleanup=cleanup_view(preparation)
 result=dict(schema='Theory422ActualCurrentPublicReview-v1',status='PASS',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,current_configuration=CP,current_manual=MP,literal_fenced_commands=len(manual),manual_commands=manual,checked_invocations=checked,checked_services_discovered=len(reg),reviewed_library=counts,current_info=info[0],written_info=writteninfo[0],service_discovery=discovery,native_entrypoint=cfg['entrypoint'],inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=436,current_entrypoint_interface_union=443,new_native_rules=0,new_native_interfaces=0,local_PrincipalProduct417_supporting_engine_rules=24,local_PrincipalProduct417_supporting_engine_interfaces=33,native_invocations=native,supporting_engine_observation=support[0],selected_record_observation=inventory[0],selected_records=inventory[1]['selected_records'],selected_record_count=89,exact_selected_API_queries=len(queries),all89_current_records_directly_verified=True,current_receiver_qualification_count=inventory[1]['current_receiver_qualification_count'],all_selected_current_records_and_guards_equal=True,exact298_service_prefix_preserved=True,inherited_service_qualifications_preserved=True,exact_successor_binding_sets_preserved=True,reviewed_query_observations=queries,corpus_observations=corpus,optional_reranker_observations=optional,extra_invocations=extra,plan=pin(D/'plan-v3.json'),implementation=pin(__file__),independent_candidate_runtime_review=pin(REVIEW),response_schema_qualification=pin(D/'response-schema-qualification-v1.json'),prior_receipts_resumed_without_reexecution=True,root_payload_exact_polynomial_and_bound_checks=True,actual_literal_policy_prepare_and_run=True,policy_view_preparations=1,policy_view_cleanup=cleanup,policy_view_removed_after_validation=True,aliases_mutated=False,atlas_mutated=False,substantive_research_effort=0,protected_paper_to_execution_effort=0,limitations=['Public wiring validation is not new mathematical proof, a trajectory rerun or a training sample.','Five current services remain separately callable, with no new native rules or interfaces.','Generic dispatcher labels wrapper uppercase REJECTED as execution-failed; controlled hostile exits and nested reasons are explicitly checked.','The g=0 checked computation certifies an obstruction for the retained lower operations, not a successful arity-four construction.','An internal quadrature or dispatcher time-cap refusal is operational and supplies no interval certificate or impossibility proof.','Optional core-field reranking preserves guards but its informed overlap score is not semantic accuracy; original moment regression remains.','All89 direct inventories and three exact-address queries are distinct validation scopes.','Root campaign and aggregate goal closure remain separate.'])
 put(D/'review-v1.json',result);print(json.dumps(dict(status='PASS',review=pin(D/'review-v1.json'),manual_commands=len(manual),service_calls=len(checked),native_calls=len(native),representative_queries=len(queries))))
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('action',choices=['prepare','run']);a.add_argument('--manual-input');a.add_argument('--root-activated',action='store_true');args=a.parse_args()
 if args.action=='prepare':need(bool(args.manual_input),'Exact manual input required');prepare(args.manual_input)
 else:need(args.root_activated,'Explicit root activation required');run()

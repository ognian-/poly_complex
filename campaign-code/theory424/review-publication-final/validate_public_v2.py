"""Fresh postactivation public commands; no historical outcome is copied."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import argparse,copy,gzip,json,os,re,shlex,shutil,subprocess,time

R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
D='campaign-code/theory424/';CONFIG='theory424-search-current-v1.json';MANUAL='theory424-search-manual-v1.md'
CONTRACTS=D+'runtime/candidate-service-contract-proposals-v1.json'
CP=MP=None
def need(ok,why):
    if not ok:raise ValueError(why)
def read(p):
    p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
    return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def pin(p):
    p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,value,raw=False):
    p=Path(p);p=p if p.is_absolute() else R/p
    need(p.resolve().is_relative_to(O),'Review write boundary')
    b=value if raw else (json.dumps(value,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
    need(len(b)<100_000_000,'Artifact size');p.parent.mkdir(parents=True,exist_ok=True)
    need(not p.exists() or p.read_bytes()==b,'Immutable reviewer output differs: '+str(p))
    if not p.exists():p.write_bytes(b)
    return pin(p)
def commands(text):
    return [s.strip() for block in re.findall(r'```(?:bash|sh)\n(.*?)```',text,re.S) for s in block.replace('\\\n',' ').splitlines() if s.strip() and not s.lstrip().startswith('#')]
def stable():
    need(pin(CONFIG)==CP and pin(MANUAL)==MP,'Published snapshots changed')
    need((R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes(),'Current config not activated')
    need((R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Current manual not activated')
def prepare(manual_path):
    lines=commands((R/manual_path).read_text());need(lines,'No fenced commands')
    services=read(CONTRACTS)['services'];need(len(services)==3,'Current three contracts')
    extras=[];inputs=[]
    for s in services:
        need(s['positive']==s['changed'],'Current service example represents its reviewed changed input')
        changed=D+'root/runtime-review/'+s['family']+'-changed-request-v1.json'
        need(read(changed)!=read(s['positive']['path']),'Distinct changed operand required')
        copied=O/'inputs'/(s['family']+'-changed-caller.json');inputs.append(put(copied,read(changed)))
        changed=str(copied.relative_to(R))
        extras.append(dict(name='changed-'+s['family'],kind='service',service_id=s['id'],case_class='changed',expected_returncode=0,command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute',s['id'],'--input',changed]))
        q=copy.deepcopy(read(s['changed']['path']));q['parameters']['receiver']='unprovided-original-receiver'
        ip=O/'inputs'/(s['family']+'-wrong-receiver.json');inputs.append(put(ip,q))
        extras.append(dict(name='hostile-'+s['family'],kind='service',service_id=s['id'],case_class='hostile',expected_returncode=2,command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute',s['id'],'--input',str(ip.relative_to(R))]))
    native_suite='campaign-code/theory417/runtime/native/frozen-cases-v2.json'
    suite=read(native_suite)['cases']
    route=['python3','apoly/policy_bound_search_417.py','run','--directory','../poly_complex-theory424-search-view','--']
    tail=['--request','campaign-code/theory417/runtime/native/public-ready-request-v2.json','--goal','campaign-code/theory417/runtime/native/public-ready-goal-v2.json','--execute','--reviewer','Theory424-independent-public-review','--evidence',str((O/'plan-v2.json').relative_to(R)),'--max-steps','2']
    for name,kind in [('degree10-factor2','changed'),('callback-one','partial'),('changed-factor-ideal','hostile')]:
        case=next(c for c in suite if c['name']==name);ip=O/'inputs'/(name+'.json');inputs.append(put(ip,case['given']))
        extras.append(dict(name='native-'+name,kind='native',case_class=kind,expected_status=case['expected_status'],expected_returncode=0,command=route+['native','--given',str(ip.relative_to(R)),*tail,'--checker-budget',str(case['checker_budget'])]))
    extras += [dict(name='policy-config-override',kind='guard',expected_returncode=2,command=route+['--c=other.json','info']),dict(name='current-record-inventory',kind='inventory',expected_returncode=0,command=['python3','-B',str((O/'public_inventory_v1.py').relative_to(R))]),dict(name='supporting-engine-counts',kind='support',expected_returncode=0,command=['/usr/bin/python3.14','-I','-B',str((O/'public_supporting_counts_v1.py').relative_to(R))])]
    manual=[dict(name=f'manual-{i+1:02}',literal=line,command=shlex.split(line),expected_returncode=0) for i,line in enumerate(lines)]
    need({c['command'][c['command'].index('execute')+1] for c in manual if 'execute' in c['command']}=={s['id'] for s in services},'Manual three service recipes')
    for case in manual+extras:
        for flag in ('--input','--given','--request','--goal'):
            if flag in case['command']:inputs.append(pin(case['command'][case['command'].index(flag)+1]))
    plan=dict(schema='Theory424IndependentPublicPlan-v2',status='PREPARED-NOT-EXECUTED',automatic_promotions=0,implementation=pin(__file__),manual_input=pin(manual_path),contracts=pin(CONTRACTS),runtime_review=pin(D+'review-runtime/advisory-review-v1.json'),native_suite=pin(native_suite),helpers=[pin(O/'public_inventory_v1.py'),pin(O/'public_supporting_counts_v1.py'),pin(O/'prepare_native_view_v1.py')],input_pins=inputs,manual_commands=manual,extra_cases=extras,literal_fenced_commands=len(lines),scope='Actual changed public wiring only. Each of three services gets its literal positive, one distinct previously reviewed changed operand and one hostile wrong receiver. The manual native positive and three additional native controls total four. No repeated call creates an independent mathematical family.',substantive_research_effort=0,protected_paper_to_execution_effort=0)
    print(json.dumps(dict(status=plan['status'],plan=put(O/'plan-v2.json',plan),commands=len(manual))))
def invoke(case):
    stable();cmd=case['command'];rp=O/'outputs'/(case['name']+'-receipt.json')
    input_pins={f:pin(cmd[cmd.index(f)+1]) for f in ('--input','--given','--request','--goal') if f in cmd}
    if rp.exists():
        row=read(rp);need(row['command']==cmd and row['configuration']==CP and row['manual']==MP and row['command_input_pins']==input_pins,'Resume mismatch')
        need(pin(row['output']['path'])==row['output'] and pin(row['stderr']['path'])==row['stderr'],'Changed frozen output')
        raw=gzip.decompress((R/row['output']['path']).read_bytes());err=gzip.decompress((R/row['stderr']['path']).read_bytes())
    else:
        started=time.monotonic()
        try:
            p=subprocess.run(cmd,cwd=R,capture_output=True,timeout=600,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'));code=p.returncode;raw=p.stdout;err=p.stderr;timeout=False
        except subprocess.TimeoutExpired as e:code=-124;raw=e.stdout or b'';err=e.stderr or b'';timeout=True
        op=put(O/'outputs'/(case['name']+'-stdout.json.gz'),gzip.compress(raw,mtime=0),True)
        ep=put(O/'outputs'/(case['name']+'-stderr.txt.gz'),gzip.compress(err,mtime=0),True)
        row=dict(name=case['name'],command=cmd,literal_command=case.get('literal'),configuration=CP,manual=MP,command_input_pins=input_pins,returncode=code,expected_returncode=case['expected_returncode'],output=op,stderr=ep,elapsed_seconds=round(time.monotonic()-started,4),timed_out=timeout,passed=code==case['expected_returncode'],automatic_promotions=0)
        put(rp,row)
    need(row['passed'],case['name']+' failed: '+err[:1200].decode(errors='replace')+' '+raw[:500].decode(errors='replace'))
    stable();print('PUBLIC',case['name'],'exit',row['returncode'],flush=True)
    return row,json.loads(raw or err)
def unwrap(value):return value['result'] if value.get('schema')=='PolicyBoundSearchResult-v2' else value
def cleanup(preparation):
    view=R.parent/'poly_complex-theory424-search-view';target=O/'policy-view-cleanup-v1.json'
    if target.exists():need(read(target)['removed'] and not view.exists(),'Recreated view');return pin(target)
    need(view.is_dir() and not view.is_symlink() and view.resolve()!=R,'Exact disposable view required')
    metadata=(view/'.policy-search-view.json').read_bytes();doc=json.loads(metadata)
    need(doc['repository']==str(R) and Path(doc['directory']).resolve()==view.resolve() and doc['configuration']==CONFIG and doc['configuration_sha256']==CP['sha256'],'View owner/config differs')
    need(doc==read(preparation['output']['path']),'View preparation receipt differs')
    policy=pin('AGENTS.md');shutil.rmtree(view);need(not view.exists() and pin('AGENTS.md')==policy,'Cleanup changed policy');stable()
    return put(target,dict(schema='Theory424PublicPolicyViewCleanup-v1',status='PASS',automatic_promotions=0,removed=True,directory=str(view),metadata_sha256=sha256(metadata).hexdigest(),created_by=pin(O/'outputs'/(preparation['name']+'-receipt.json')),policy_unchanged=True,snapshots_unchanged=True))
def run():
    global CP,MP
    plan=read(O/'plan-v2.json');need(plan['implementation']==pin(__file__) and plan['contracts']==pin(CONTRACTS),'Plan/contract drift')
    for p in plan['helpers']+plan['input_pins']+[plan['runtime_review'],plan['native_suite']]:need(pin(p['path'])==p,'Changed dependency')
    CP,MP=pin(CONFIG),pin(MANUAL);stable()
    need(commands((R/MANUAL).read_text())==[c['literal'] for c in plan['manual_commands']],'Published literal recipes differ')
    cfg=read(CONFIG);need(cfg['entrypoint']=='apoly/current_atlas_search_417.py','Native frontend changed')
    registry=read(cfg['checked_source_services']['manifest']['path']);services=registry['services'];old=read('atlas-deltas/theory423/checked-source-services-v1.json')
    need(len(services)==311 and services[:308]==old['services'],'Exact service append')
    need(registry['receiver_qualifications']==old['receiver_qualifications'] and registry['required_qualification_service_ids']==old['required_qualification_service_ids'],'Inherited qualification change')
    current={r['id']:r for r in read(CONTRACTS)['services']}
    decision=read(read(D+'root/publication-contract-v1.json')['root_publication_decisions']['path'])
    root_contracts=read(D+'root/candidate-service-contracts-v1.json')['services']
    need(services[308:]==[dict(s,authority=decision['checked_service_authorities'][s['id']]) for s in root_contracts],'Registry differs beyond root authority')
    manual=[];checked=[];native=[];extras=[];queries=[];corpus=[];optional=[]
    writteninfo=inventory=support=discovery=preparation=None
    def check_service(row,out,sid,kind):
        need(out['automatic_promotions']==0 and out['atlas_mutated'] is False and out['native_source_port'] is False,'Service dispatcher authority')
        inner=out.get('output',{})
        if row['returncode']==0:
            need(out['status']=='checked' and inner['schema']==current[sid]['output_schema'],'Service envelope/schema')
            need(inner['status']=='CHECKED-INSTANCE' and inner['native_composable'] is False and inner['automatic_promotions']==0,'Nested checked authority')
            need(inner['result']['status'] in ('PASS','checked-instance'),'Nested local computation')
            request=read(row['command'][row['command'].index('--input')+1])
            need(inner['canonical_parameters']==request['parameters'],'Actual request/response parameters differ')
            canonical_request=json.dumps(request,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
            need(inner['request_sha256']==out['supplied_input_sha256']==sha256(canonical_request).hexdigest(),'Canonical caller request forwarding differs')
        else:
            need(out['status']=='guard-rejected' and inner['status']=='guard-rejected','Actual changed receiver refusal')
            need(inner.get('mathematical_obstruction') is False or inner.get('result',{}).get('status') in ('REJECTED','GUARDED-REFUSAL'),'Refusal boundary')
        return dict(row,service_id=sid,case_class=kind,input=pin(row['command'][row['command'].index('--input')+1]),dispatcher_status=out['status'],nested_status=inner.get('status'))
    def check_native(row,out,kind,expected):
        need(out['current_native_admission_checked_before_and_after'] is True,'Native admission boundary')
        need(out['execution_cwd']==str(R) and out['new_component_uses_historical_policy_view'] is False,'Live native execution required')
        inner=unwrap(out)['result']['result'];need(inner['status']==expected,'Actual native status')
        if kind=='partial':need(inner['partial_constructions'],'Useful partial missing')
        return dict(row,case_class=kind,terminal_status=inner['status'],actual_checker_calls=inner['checker_calls'],execution_route=out['execution_route'],execution_cwd=out['execution_cwd'])
    for case in plan['manual_commands']:
        row,out=invoke(case);manual.append(row);cmd=case['command']
        if any(x.endswith('/prepare_native_view_v1.py')for x in cmd):
            need(preparation is None and out['only_substitution']=='AGENTS.md' and out['files']==5 and out['historical_source_execution_supported'] is False,'Unexpected preparation');preparation=row;print('POLICY_VIEW_READY_FREEZE_CONTINUES',flush=True)
        elif 'apoly/policy_bound_search_417.py' in cmd:
            need('native' in cmd,'Only explicit live native manual command expected')
            native.append(check_native(row,out,'positive','constructed'))
        elif 'apoly/reviewed_frontier_qualified.py' in cmd:
            if 'info' in cmd:writteninfo=(row,out)
            else:
                ident=cmd[cmd.index('query')+1];need(out['matches'][0]['id']==ident and out['matches'][0]['exact_address'],'Exact address failed');queries.append(row)
        elif 'apoly/checked_source_service_qualified.py' in cmd:
            if 'execute' in cmd:checked.append(check_service(row,out,cmd[cmd.index('execute')+1],'positive'))
            else:need({s['id'] for s in out['matches']}==set(current),'Service discovery');discovery=row
        elif 'apoly/corpus_card_search.py' in cmd:need(out['automatic_promotions']==0,'Corpus authority');corpus.append(row)
        elif any(s.endswith('runtime/query_current_v1.py') for s in cmd):
            need(out['schema']=='Theory424BoundedProducerQuery-v1' and out['automatic_promotions']==0 and out['current_default_changed'] is False and out['missing_is_bounded'] is True,'Optional query authority');need(out['matches'],'Typed documented query returned no producer');optional.append(row)
        else:raise ValueError('Unreviewed manual command')
    with ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(invoke,plan['extra_cases']))
    for case,(row,out) in zip(plan['extra_cases'],results):
        extras.append(row)
        if case['kind']=='service':checked.append(check_service(row,out,case['service_id'],case['case_class']))
        elif case['kind']=='native':
            native.append(check_native(row,out,case['case_class'],case['expected_status']))
        elif case['kind']=='guard':need(out['status']=='rejected','Policy override accepted')
        elif case['kind']=='inventory':need(out['status']=='PASS' and out['selected_count']==89 and out['qualification_envelope_checked_exactly'],'Record inventory');inventory=(row,out)
        elif case['kind']=='support':need((out['rules'],out['interfaces'],out['checker_calls'])==(24,33,0),'Supporting native counts');support=(row,out)
    need(all(v is not None for v in (writteninfo,inventory,support,discovery,preparation)),'Missing public lane')
    need(len(queries)==3 and len(corpus)==1 and len(optional)==2,'Manual observation coverage')
    need(len(native)==4 and {x['case_class']for x in native}=={'positive','changed','partial','hostile'},'Exactly four native cases')
    need(len(checked)==9 and all({x['case_class']for x in checked if x['service_id']==s}=={'positive','changed','hostile'}for s in current),'Three actual public cases per service')
    ext=support[1]
    need(tuple(ext[k] for k in ['inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union'])==(427,439,436,443),'Actual native counts')
    counts=inventory[1]['library_counts'];publication=read('theory424-scoped-math-publication-v1.json')
    need(counts==dict(total=publication['cumulative_reviewed_records'],scoped_results=publication['cumulative_scoped'],pending_questions=publication['cumulative_pending']),'Actual library counts')
    need(writteninfo[1]['records']==counts['total'],'Public written info counts differ')
    expected=(R/plan['manual_input']['path']).read_text()
    for k,v in dict(total=counts['total'],scoped=counts['scoped_results'],pending=counts['pending_questions'],new_records=89,new_services=3,services=311).items():expected=expected.replace('{'+k+'}',str(v))
    need(expected==(R/MANUAL).read_text(),'Manual differs beyond exact count replacement')
    cleanup_ref=cleanup(preparation)
    report=dict(schema='Theory424ActualCurrentPublicReview-v1',status='PASS',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,current_configuration=CP,current_manual=MP,literal_fenced_commands=len(manual),manual_commands=manual,checked_invocations=checked,checked_services_discovered=311,reviewed_library=counts,historical_Source_info_executed=False,written_info=writteninfo[0],service_discovery=discovery,native_entrypoint=cfg['entrypoint'],inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=436,current_entrypoint_interface_union=443,new_native_rules=0,new_native_interfaces=0,local_PrincipalProduct417_supporting_engine_rules=24,local_PrincipalProduct417_supporting_engine_interfaces=33,native_invocations=native,supporting_engine_observation=support[0],selected_record_observation=inventory[0],selected_records=inventory[1]['selected_records'],selected_record_count=89,all89_current_records_directly_verified=True,current_receiver_qualification_count=inventory[1]['current_receiver_qualification_count'],all_selected_current_records_and_guards_equal=True,exact308_service_prefix_preserved=True,inherited_service_qualifications_preserved=True,successor_binding_sets_checked=False,reviewed_query_observations=queries,corpus_observations=corpus,optional_typed_query_observations=optional,extra_invocations=extras,plan=pin(O/'plan-v2.json'),implementation=pin(__file__),root_runtime_review=pin(D+'review-runtime/advisory-review-v1.json'),runtime_review_independence_qualification='Root review is independent of runtime implementation; root-authored C49 mathematics relies on the separately pinned primary review.',actual_literal_minimal_prepare_and_policy_run=True,actual_literal_whole_repository_prepare=False,policy_view_cleanup=cleanup_ref,policy_view_removed_after_validation=True,aliases_mutated=False,atlas_mutated=False,substantive_research_effort=0,protected_paper_to_execution_effort=0,limitations=['Public wiring validation is not new mathematical proof or source execution.','The three literal recipes are positive inputs; three distinct previously reviewed changed operands and three wrong-receiver hostile controls test the actual public wiring.','All311 checked services remain separate from unchanged436-rule443-interface native union.','Six manually annotated producer families are an informed diagnostic, not semantic accuracy or learned generalization.','Inherited Source counts come from exact unchanged admitted configuration; the historical Source engine and its info command were not reconstructed. The actual417 supporting engine and four actual native cases are observed separately.','No successor coverage claim is made by this public frontend review; independent continuity review owns that check.'])
    print(json.dumps(dict(status='PASS',review=put(O/'review-v1.json',report),manual_commands=len(manual),checked_invocations=len(checked),native_invocations=len(native))))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','run']);p.add_argument('--manual-input');p.add_argument('--root-activated',action='store_true');a=p.parse_args()
    if a.action=='prepare':need(a.manual_input,'Exact manual required');prepare(a.manual_input)
    else:need(a.root_activated,'Root activation/freeze required');run()

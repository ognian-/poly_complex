"""Prepared read-only public review; execution requires explicit root GO and active404."""
from pathlib import Path
import argparse, copy, gzip, hashlib, importlib.util, json, os, re, shlex, signal, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[4];D=Path(__file__).resolve().parent
sys.path[:0]=[str(D.parent),str(R/'apoly'),str(R/'campaign-code/theory404/publication-prep'),str(R/'campaign-code/theory404/publication-engineering')]
import checked_source_service as core
from runtime_v1 import independent
CFG='theory404-search-current-v1.json';MANUAL='theory404-search-manual-v1.md'
ROOT_MANUAL='campaign-code/theory404/root/manual-input-v1.md'
LAUNCH='./campaign-code/theory361/run-python.sh';ENTRY='apoly/current_atlas_search_389.py'

def need(ok,msg):
    if not ok:raise ValueError(msg)
def pin(path):
    p=Path(path);p=p if p.is_absolute()else R/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(path):
    p=Path(path);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def save(name,value,raw=False):
    p=D/name;p.parent.mkdir(parents=True,exist_ok=True)
    b=value if raw else(json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()
    if str(p).endswith('.gz'):b=gzip.compress(b,mtime=0)
    need(not p.exists()or p.read_bytes()==b,'Immutable '+str(p));p.write_bytes(b);return pin(p)
def commands(text):
    blocks=re.findall(r'```(?:bash|sh)\n(.*?)```',text,re.S)
    out=[]
    for block in blocks:
        for line in block.splitlines():
            if line.strip()and not line.lstrip().startswith('#'):out.append(dict(command=line.strip(),argv=shlex.split(line)))
    return out
def prepare():
    manual=(R/ROOT_MANUAL).read_text();literal=commands(manual)
    need(len(literal)>=15,'Missing literal recipes')
    spec=dict(schema='Theory404PostpublicationPreparedSuite-v1',status='PREPARED-NOT-EXECUTED',automatic_promotions=0,root_go_required=True,manual_input=pin(ROOT_MANUAL),implementation=pin(__file__),literal_commands=literal,source_execution_timeout_seconds=240,public_mutations=0,root_output_destination='campaign-code/theory404/root/public-validation/review-v1.json',owned_advisory_destination=str((D/'review-advisory-v1.json').relative_to(R)),required_current_configuration=CFG,required_current_manual=MANUAL,required_after_activation=True,expected_counts=dict(total=2130,scoped_results=1885,pending_questions=245),service_contracts=pin(D.parent/'candidate-service-contract-proposals-v1.json'),native_suite=pin(D.parent/'native/frozen-suite-v1.json'),historical_before_queries=pin('campaign-code/theory404/root/runtime-frontier/before-probes-v1.json'),source_before_queries=pin(D.parent/'source-consumer-passes-v1.json'),scope='All literal manual commands; four current services positive/changed/hostile/wrong-receiver; fresh native Euler complete/changed/partial/hostile; exact87 history and six root plus three source before-query comparisons; complete89 selected-record comparison. Retained Source is not freshly executed by this bounded review.')
    save('prepared-suite-v1.json',spec);print('Prepared',len(literal),'literal commands; no public execution.',flush=True)
def active():
    need((R/'search-current.json').read_bytes()==(R/CFG).read_bytes(),'Current alias is not published404')
    need((R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Manual alias is not published404')
    s=read(D/'prepared-suite-v1.json');need(pin(ROOT_MANUAL)==s['manual_input'],'Root manual changed after preparation')
    need((R/MANUAL).read_bytes()==(R/ROOT_MANUAL).read_bytes(),'Published manual differs from prepared exact recipes')
    need(pin(__file__)==s['implementation'],'Prepared implementation changed')
    return s
def invoke(name,argv,expected=0,timeout=120):
    rp=D/'outputs'/f'{name}-receipt-v1.json'
    if rp.exists():
        row=read(rp);need(row['actual_argv']==argv and row['expected_returncode']==expected,'Resume command differs')
        need(pin(row['output']['path'])==row['output']and pin(row['stderr']['path'])==row['stderr'],'Resume evidence changed')
        raw=gzip.decompress((R/row['output']['path']).read_bytes());return row,json.loads(raw)if raw.strip()else None
    begin=time.monotonic();p=subprocess.Popen(argv,cwd=R,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'));timed=False
    try:out,err=p.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed=True;os.killpg(p.pid,signal.SIGTERM)
        try:out,err=p.communicate(timeout=2)
        except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);out,err=p.communicate()
    output=save('outputs/'+name+'-output-v1.json.gz',out,True);error=save('outputs/'+name+'-stderr-v1.txt',err,True)
    row=dict(name=name,command=argv,actual_argv=argv,returncode=p.returncode,expected_returncode=expected,passed=not timed and p.returncode==expected,output=output,stderr=error,elapsed_seconds=time.monotonic()-begin,timeout_seconds=timeout,timed_out=timed,automatic_promotions=0)
    save('outputs/'+name+'-receipt-v1.json',row);need(row['passed'],name+' failed '+err.decode(errors='replace')[:1000]);print('PASS',name,'seconds',round(row['elapsed_seconds'],2),flush=True)
    return row,json.loads(out)if out.strip()else None
def native_outcome(row,value,case,expected_status,expected_calls):
    result=value['result']['result'];need(result['status']==expected_status and result['checker_calls']==expected_calls,'Native exact status/call mismatch '+case)
    need(value['automatic_promotions']==0 and value['atlas_mutated']is False,'Native mutation boundary')
    if case=='partial':need(result['result']is None and result['certificate']is None and len(result['partial_constructions'])==2,'Native partial authority mismatch')
    if case=='hostile':need(result['result']is None and result['events'][0]['result']['status']=='rejected','Hostile native checker did not abstain')
    return dict(row,case_class=case,checker_calls=result['checker_calls'],result_status=result['status'])
def run():
    suite=active();start=save('start-v1.json',dict(schema='Theory404PublicReviewStart-v1',automatic_promotions=0,configuration=pin(CFG),manual=pin(MANUAL),suite=pin(D/'prepared-suite-v1.json'),implementation=pin(__file__),root_go_received=True,repository_mutations=False))
    cfg=read(CFG);pub=read('theory404-scoped-math-publication-v1.json');contracts=read(D.parent/'candidate-service-contract-proposals-v1.json')['services']
    def manual_run(item):
        i,c=item;row,value=invoke('manual-'+str(i),c['argv']);row.update(command=c['command'],literal_fenced_command=True)
        if type(value)is dict and 'automatic_promotions'in value:need(value['automatic_promotions']==0,'Manual promotion boundary')
        if 'corpus_card_search.py'in c['command']:need(value.get('native_checker_calls',0)==0,'Corpus invoked checker')
        if 'statement_proposal_v1.py'in c['command']:need(value['proposal_only']is True and value['native_execution']is False and value['all_current_qualifications_retained']is True,'Statement authority')
        return row,value
    with ThreadPoolExecutor(max_workers=2)as pool:manual_results=list(pool.map(manual_run,enumerate(suite['literal_commands'])))
    manual=[r for r,v in manual_results];info_row,info=next((r,v)for r,v in manual_results if type(v)is dict and v.get('command')=='info')
    need(info['data']==cfg['data'],'Actual info data mismatch');frontier=info['result']['reviewed_frontier'];ext=info['result']['native_composition_extension']
    library=json.loads(core.read_pin(cfg['reviewed_frontier']['manifest']));records=[r for lib in library['libraries']for r in json.loads(core.read_pin(lib['records']))['records']]
    counts=dict(total=len(records),scoped_results=sum(r['record_kind']=='scoped-result'for r in records),pending_questions=sum(r['record_kind']=='pending-question'for r in records))
    need(counts==suite['expected_counts']==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending']),'Published library counts mismatch')
    need(frontier['records']==len(records)and set(frontier['ids'])=={r['id']for r in records},'Actual info inventory missing records')
    roles=read('campaign-code/theory404/root/input-versions-v1.json');selected_ref=roles['inputs']['selected_records'];selected=json.loads(core.read_pin(selected_ref))['records'];actual={r['id']:r for r in records}
    need(len(selected)==89 and all(actual[r['id']]==r for r in selected),'Published89 exact root records differ')
    discovery_row,discovery=invoke('all-service-discovery',['python3','-B','apoly/checked_source_service_qualified.py','list'])
    registry=read('atlas-deltas/theory404/checked-source-services-v1.json');need(len(discovery['matches'])==len(registry['services'])==220,'Actual service discovery count')
    old=read('atlas-deltas/theory403/checked-source-services-v1.json')['services'];need(registry['services'][:216]==old,'Inherited216 service prefix changed')
    checked=[];existing={tuple(r['actual_argv']):(r,v)for r,v in manual_results}
    for family,contract in zip(('geometry','af','machine','period'),contracts):
        kinds=['positive','changed','hostile','wrong-receiver']
        for kind in kinds:
            inp=pin(D.parent/('service-inputs/'+family+'-wrong-receiver.json'))if kind=='wrong-receiver'else contract[kind+'_example'];argv=['python3','-B','apoly/checked_source_service_qualified.py','execute',contract['id'],'--input',inp['path']]
            expected=2 if kind in ('hostile','wrong-receiver')else 0;row,value=existing.get(tuple(argv),(None,None))
            if row is None:row,value=invoke('service-'+family+'-'+kind,argv,expected)
            expectedstatus='guard-rejected'if kind in ('hostile','wrong-receiver')else'checked'
            need(value['status']==expectedstatus and value['service']==contract['id'],'Service response boundary '+family+'-'+kind)
            need(value['native_source_port']is False and value['atlas_mutated']is False and value['automatic_promotions']==0,'Service promotion boundary')
            if not expected:
                independent(family,json.loads(core.read_pin(inp)),value['output'])
                required={'geometry':'checked','af':'PASS','machine':'checked','period':'CERTIFIED-NONZERO-PERIOD'}[family]
                need(value['output']['status']==required,'Nested service status '+family+'-'+kind)
            else:need(value['output']['status']in ('rejected','GUARD_REJECTED','guard-rejected'),'Nested service rejection')
            checked.append(dict(row,service_id=contract['id'],case_class=kind,input=inp,receiver_output_semantics_checked=True))
    # Exact public record87 supplies history; compare each three identical before queries.
    history_id=next(r['id']for r in selected if r['ordinal']==87);retrieval=[];comparison=[]
    frozen=read(suite['historical_before_queries']['path'])['rows']
    for i,before in enumerate(frozen,1):
        query=before['query'];limit=4
        pair=next(((r,v)for r,v in manual_results if '--reviewed-only'in r['actual_argv']and query in r['actual_argv']),None)
        if pair is None:pair=invoke('after-root-query-'+str(i),[LAUNCH,ENTRY,'query',query,'--reviewed-only','--limit',str(limit)])
        row,value=pair;arm=value['result']['reviewed_frontier'];need(arm['query']==query and arm['native_checker_calls']==0 and arm['atlas_mutations']==0,'Default query boundary')
        retrieval.append(row);comparison.append(dict(query=query,before=pin(before['output']['path']),after=row['output'],before_ids=before['top_ids'],after_ids=[r['id']for r in arm['matches']],record87_visible=history_id in [r['id']for r in arm['matches']],no_ranking_algorithm_change=True))
    source_comparison=[]
    for i,before in enumerate(read(suite['source_before_queries']['path'])['rows'],1):
        row,value=invoke('after-source-query-'+str(i),[LAUNCH,ENTRY,'query',before['query'],'--reviewed-only','--limit','4']);arm=value['result']['reviewed_frontier']
        need(arm['native_checker_calls']==0 and arm['atlas_mutations']==0,'Source query boundary');retrieval.append(row)
        source_comparison.append(dict(source_id=before['source_id'],query=before['query'],before=before['query_result'],after=row['output'],before_ids=before['top_ids'],after_ids=[r['id']for r in arm['matches']],guard=before['guard'],automatic_promotions=0))
    exact_row,exact=invoke('exact-record87-history',[LAUNCH,ENTRY,'query',history_id,'--reviewed-only','--limit','1']);hits=exact['result']['reviewed_frontier']['matches']
    need(len(hits)==1 and hits[0]['id']==history_id and hits[0]['exact_address']is True,'Exact record87 missing')
    history_text=json.dumps(hits[0]['record']);need('Theory294'in history_text and'Theory296'in history_text,'History294/296 not retained in record87')
    retrieval.append(exact_row)
    target_row,target=invoke('targeted-history294296',[LAUNCH,ENTRY,'query','Theory294 Theory296 octic period reconstruction annihilator quartic ambiguity relative cycle existence effective inverse equations','--reviewed-only','--limit','4'])
    targetids=[r['id']for r in target['result']['reviewed_frontier']['matches']];retrieval.append(target_row)
    from reviewed_frontier_qualified import QualifiedReviewedFrontier
    owner=QualifiedReviewedFrontier(cfg)
    try:
        qualified={r['id']:owner.current_view(r)for r in owner._records};optional=[]
        for row,value in manual_results:
            if 'current_field_ranker_v1.py'not in str(row['command']):continue
            need(value['library_records']==2130 and value['native_checker_calls']==0 and value['atlas_mutations']==0 and value['returned_guards_unchanged']is True,'Optional ranker boundary')
            need(value['matches']and all(m['record']==qualified[m['id']]for m in value['matches']),'Optional ranker strips qualified fields');optional.append(dict(invocation=row,mode=value['mode'],ids=[m['id']for m in value['matches']]))
        need({x['mode']for x in optional}=={'bm25','current-weighted'},'Both optional ranker forms missing');owner.verify()
    finally:owner.close()
    native=[];positive_row,positive=next((r,v)for r,v in manual_results if 'native'in r['actual_argv']and '--execute'in r['actual_argv']);native.append(native_outcome(positive_row,positive,'positive','constructed',3))
    prior=read(D.parent/'native/frozen-suite-v1.json')
    for ident,kind in [('changed','changed'),('partial','partial'),('hostile-zero-shape','hostile'),('beta-one-sixth-one-half','changed')]:
        case=next(c for c in prior['native_cases']if c['id']==ident);argv=case['command'][:];i=argv.index('--config');del argv[i:i+2];argv[argv.index('--reviewer')+1]='Theory404-postpublication-runtime-review'
        row,value=invoke('native-'+ident,argv);entry=native_outcome(row,value,kind,case['expected_status'],case['expected_checker_calls']);entry.update(input=case['given'],request=case['request'],goal=case['goal'],checker_budget=case['checker_budget']);native.append(entry)
    support_row,support=invoke('actual-support-counts',[LAUNCH,'-c',"import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;e=engine([]);e._verify();print(json.dumps({'rules':len(e._rules),'interfaces':len(e._interfaces)}))"])
    need((support['rules'],support['interfaces'])==(25,33),'Supporting engine counts')
    # Four new services add no Source port. The unchanged retained Source engine
    # receives a no-change receipt; its counts are current configuration observations.
    source_no_change=dict(status='NO-CHANGE-NOT-EXECUTED',reason='No new Source rule/interface or implementation. Fresh Euler dispatch and source installation counts are separately observed; no full retained Source construction is claimed.',prior_review=pin(D.parent/'native-api-review-v1.json'))
    counts_native=dict(inherited_Source_rules=ext['inherited_rules'],inherited_Source_interfaces=ext['inherited_interfaces'],current_entrypoint_rule_union=ext['current_entrypoint_rule_union'],current_entrypoint_interface_union=ext['current_entrypoint_interface_union'],local_Euler_supporting_engine_rules=support['rules'],local_Euler_supporting_engine_interfaces=support['interfaces'],new_native_rules=0,new_native_interfaces=0)
    need(tuple(counts_native.values())==(427,439,430,440,25,33,0,0),'Actual native counts differ')
    active();need(pin(CFG)==read(D/'start-v1.json')['configuration']and pin(MANUAL)==read(D/'start-v1.json')['manual'],'Published config/manual changed during validation')
    review=dict(schema='Theory404ActualCurrentPublicReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,authority='Fresh postactivation public execution advisory; exact copy or pinned adoption by root required.',current_configuration=pin(CFG),current_manual=pin(MANUAL),current_selected_role=selected_ref,publication=pin('theory404-scoped-math-publication-v1.json'),implementation=pin(__file__),start_pins=start,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,aliases_mutated=False,implementations_mutated=False,checked_services_discovered=220,inherited_216_rows_exactly_preserved=True,checked_invocations=checked,manual_commands=manual,literal_fenced_commands=len(manual),native_invocations=native,native_entrypoint=cfg['entrypoint'],reviewed_library=counts,current_info=info_row,service_discovery=discovery_row,supporting_engine_observation=support_row,all_selected_ids_discovered=True,all_selected_records_equal_exact_root_selection=True,all_selected_records_equal_admitted_fields=True,all_selected_ids_exactly_retrieved=False,exact_cli_query_ordinals=[87],retrieval_invocations=retrieval,default_before_after=comparison,source_before_after=source_comparison,targeted_history_ids=targetids,record87_retains294296=True,optional_search_review=optional,retained_source_no_change=source_no_change,goal_scope_achieved=False,limitations=['All89 selected records compared exactly; public exact CLI anchors are the manual examples and record87, not89 separate exact-query processes.','Native Beta(1/6,1/2) does not supply original period scale1/6 or geometric marking.','Display/ranking results remain bounded and confer no mathematical or native authority.','Retained Source execution is unchanged and not freshly run here; no new Source port or native count is inferred.'],**counts_native)
    from finish_campaign_v1 import public_review_counts
    check=public_review_counts(review,{r['id']for r in contracts},pub)
    save('review-advisory-v1.json',review);save('interface-check-v1.json',dict(status='PASS',automatic_promotions=0,result=check,review=pin(D/'review-advisory-v1.json'),root_install_performed=False));print('PASS actual current postpublication review',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','run']);p.add_argument('--execute-after-root-go',action='store_true');args=p.parse_args()
    if args.action=='run':need(args.execute_after_root_go,'Explicit root GO must precede run');run()
    else:prepare()

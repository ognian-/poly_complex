"""Actual postactivation default CLI/manual verification; advisory, no admission.

Run only after root's explicit activation notification has been recorded locally.
All commands use the default current configuration; no candidate --config flag.
"""
from pathlib import Path
from hashlib import sha256
import concurrent.futures,copy,datetime,gzip,json,os,re,shlex,subprocess,time
P=Path(__file__).resolve().parent;ROOT=P.parents[3]
REL=str(P.relative_to(ROOT))+'/'
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def read(p):
    b=(ROOT/p).read_bytes()
    return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def pin(p):
    p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,obj):
    p=P/name;p.parent.mkdir(parents=True,exist_ok=True)
    b=(json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
    if name.endswith('.gz'):b=gzip.compress(b,mtime=0)
    if p.exists():assert p.read_bytes()==b,('immutable output exists',str(p))
    else:p.write_bytes(b)
    return pin(p)
ENV=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
def run(name,argv,expected=0,stdin=None):
    started=utc();t=time.monotonic()
    p=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,input=stdin,timeout=300,env=ENV)
    raw=save('traces/'+name+'.json.gz',dict(command=argv,started_utc=started,finished_utc=utc(),elapsed_seconds=time.monotonic()-t,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,stdin=stdin,default_current_configuration=True))
    row=dict(name=name,command=argv,returncode=p.returncode,expected_returncode=expected,output=raw,passed=p.returncode==expected)
    try:data=json.loads(p.stdout)if p.stdout else None
    except json.JSONDecodeError:data=None
    print(json.dumps(dict(case=name,returncode=p.returncode,expected=expected,seconds=round(time.monotonic()-t,2))),flush=True)
    return row,data
def manual_commands(text):
    commands=[]
    for block in re.findall(r'```(?:bash|sh|shell)\n(.*?)```',text,flags=re.S):
        pending=''
        for raw in block.splitlines():
            line=raw.strip()
            if not line or line.startswith('#'):continue
            if line.endswith('\\'):pending+=line[:-1]+' ';continue
            literal=pending+line;pending=''
            tokens=shlex.split(literal)
            assert not any(t in {'|','||','&&',';','>','>>','<'}for t in tokens),('manual shell syntax requires explicit inspection',literal)
            commands.append((literal,tokens))
        assert not pending,'unterminated manual continuation'
    return commands
def main():
    activation=read(REL+'activation-notification-v1.json');assert activation['root_activation_notified']is True
    cfg=read('search-current.json');assert cfg['entrypoint']=='apoly/current_atlas_search_389.py'
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory389-search-current-v1.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory389-search-manual-v1.md').read_bytes()
    cfgpin=pin('theory389-search-current-v1.json');manualpin=pin('theory389-search-manual-v1.md')
    save('start-pins-v1.json',dict(schema='Theory389ActualCurrentPublicStartPins-v1',utc=utc(),activation=pin(REL+'activation-notification-v1.json'),configuration=cfgpin,manual=manualpin,service_registry=cfg['checked_source_services']['manifest'],reviewed_manifest=cfg['reviewed_frontier']['manifest'],script=pin(P/'validate_current_v1.py'),automatic_promotions=0))
    base=['./campaign-code/theory361/run-python.sh',cfg['entrypoint']]
    discovered,info=run('current-info',base+['info'])
    assert discovered['passed'],discovered
    fi=info['result']['reviewed_frontier'];ni=info['result']['native_composition_extension']
    assert fi['records']==1002 and ni['inherited_rules']==427 and ni['inherited_interfaces']==439
    assert ni['current_entrypoint_rule_union']==430 and ni['current_entrypoint_interface_union']==440
    assert info['configuration']['sha256']==cfgpin['sha256']
    manifest=read(cfg['reviewed_frontier']['manifest']['path']);records=[]
    for lib in manifest['libraries']:records.extend(read(lib['records']['path'])['records'])
    kinds={k:sum(r['record_kind']==k for r in records)for k in ['scoped-result','pending-question']}
    assert kinds=={'scoped-result':757,'pending-question':245}
    assert set(fi['ids'])=={r['id']for r in records}
    selected=read('campaign-code/theory389/root/selected-records-input-v2.json')['records']
    assert len(selected)==74 and {r['id']for r in selected}<={r['id']for r in records}
    qualids=cfg['reviewed_frontier']['required_qualification_record_ids']
    assert len(qualids)==17 and set(qualids)==set(fi['current_qualified_record_ids'])
    queryids=qualids+['t389-cm11-special-orbit-divisors-and-ambient-integral-lattice','t389-analytic-49-rounded-gamma-dag-native-lowering-and-law-separation','t389-homogeneous-tangent-composition-correction','t389-cantor-haar-markov-matrix','t389-cantor-haar-mellin-logphase','t389-orbit-norm-integral-pairing-mechanism']
    queries=[]
    for j,q in enumerate(queryids):
        row,data=run('exact-query-'+str(j),base+['query',q,'--reviewed-only','--limit','1'])
        matches=data['result']['reviewed_frontier']['matches']if data else []
        row.update(query=q,qualified_record=q in qualids)
        row['passed']=row['passed']and bool(matches)and matches[0]['id']==q and matches[0]['exact_address']is True
        if q in qualids:row['passed']=row['passed']and matches[0]['record'].get('current_receiver_qualification')is not None
        queries.append(row)
    row,data=run('cross-line-query',base+['query','object-jacobian-metric-gamma-rdic','--reviewed-only','--limit','4'])
    row['passed']=row['passed']and bool(data['result']['reviewed_frontier']['matches']);queries.append(row)
    listrow,services=run('checked-service-discovery',['python3','apoly/checked_source_service_qualified.py','list'])
    assert listrow['passed'] and len(services['matches'])==165
    registry=read(cfg['checked_source_services']['manifest']['path']);new=registry['services'][155:]
    assert len(new)==10 and set(r['id']for r in services['matches'])==set(r['id']for r in registry['services'])
    jobs=[]
    for s in new:
        for case in ['positive','changed','hostile']:
            key=case+'_example'
            if key in s:ip=s[key]
            else:
                oldtrace=read('campaign-code/theory389/review-runtime/service-traces/'+s['id']+'-'+case+'.json.gz')
                ip=save('inputs/'+s['id']+'-'+case+'.json',oldtrace['input'])
            jobs.append((s,case,ip))
    def execute_service(job):
        s,case,ip=job;expected=2 if case=='hostile'else 0
        row,data=run(s['id']+'-'+case,['python3','apoly/checked_source_service_qualified.py','execute',s['id'],'--input',ip['path']],expected)
        row.update(service_id=s['id'],case_class=case,input=ip)
        row['passed']=row['passed']and data is not None and data['status']==('guard-rejected'if case=='hostile'else'checked')
        if expected==0:row['passed']=row['passed']and data['output']['schema']==s['output_schema']and data['output']['automatic_promotions']==0
        return row
    with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:checked=list(pool.map(execute_service,jobs))
    native=[];D='campaign-code/theory389/root/native-probes/'
    for case,budget in [('positive',3),('changed',3),('partial',2),('shape-zero',3),('tiny-shape',3),('cost-short',3)]:
        argv=base+['native','--given',D+case+'-given-v1.json','--request',D+case+'-request-v1.json','--goal',D+case+'-goal-v1.json','--execute','--reviewer','Theory389-postactivation-independent-runtime','--evidence',REL+'start-pins-v1.json','--checker-budget',str(budget),'--max-steps','3']
        row,data=run('native-'+case,argv);result=data['result']['result']if data else {}
        expected='constructed'if case in ['positive','changed']else'budget-stop'if case=='partial'else'no-certificate'
        row.update(case_class=case if case in ['positive','changed','partial']else'hostile',result_status=result.get('status'),checker_calls=result.get('checker_calls'))
        row['passed']=row['passed']and result.get('status')==expected and result.get('checker_calls',budget+1)<=budget
        if case=='partial':row['passed']=row['passed']and result['checker_calls']==2 and result['result']is None and result['certificate']is None and len(result['partial_constructions'])==2
        native.append(row)
    for sort in ['BetaInterval388','SharedEulerFactors388','DirichletInterval388']:
        row,data=run('native-forged-'+sort,base+['native','--given',D+sort+'-forged-v1.json','--request',D+'positive-request-v1.json'],2);row['case_class']='hostile';native.append(row)
    row,data=run('native-interface-discovery',base+['interfaces','--given',D+'positive-given-v1.json','--output-sort','DirichletInterval388'])
    row['passed']=row['passed']and len(data['result']['interfaces'])==1;row['case_class']='positive';native.append(row)
    manual=[];commands=manual_commands((ROOT/'search-manual.md').read_text())
    assert commands
    for i,(literal,argv) in enumerate(commands):
        row,data=run('manual-'+str(i),argv)
        row.update(command=literal,actual_argv=argv,literal_fenced_command=True);manual.append(row)
    aliases=(ROOT/'search-current.json').read_bytes()==(ROOT/'theory389-search-current-v1.json').read_bytes()and(ROOT/'search-manual.md').read_bytes()==(ROOT/'theory389-search-manual-v1.md').read_bytes()
    unchanged=pin('theory389-search-current-v1.json')==cfgpin and pin('theory389-search-manual-v1.md')==manualpin
    ok=aliases and unchanged and all(r['passed']for r in checked+native+manual+queries+[discovered,listrow])
    report=dict(schema='Theory389ActualCurrentPublicReview-v1',status='PASS'if ok else'FAIL',utc=utc(),authority='Independent postactivation runtime and manual observations; no mathematical admission or atlas mutation',current_configuration=cfgpin,current_manual=manualpin,native_entrypoint=cfg['entrypoint'],current_entrypoint_rule_union=ni['current_entrypoint_rule_union'],current_entrypoint_interface_union=ni['current_entrypoint_interface_union'],inherited_Source_rules=ni['inherited_rules'],inherited_Source_interfaces=ni['inherited_interfaces'],aliases_equal_published_snapshots=aliases,published_manual_and_config_unchanged=unchanged,checked_services_discovered=len(services['matches']),reviewed_library=dict(total=fi['records'],scoped_results=kinds['scoped-result'],pending_questions=kinds['pending-question']),all74_selected_ids_discovered=True,qualification_ids=qualids,qualification_ids_exercised=17,checked_invocations=checked,native_invocations=native,manual_commands=manual,literal_fenced_commands=len(commands),retrieval_invocations=queries,current_info=discovered,service_discovery=listrow,activation=pin(REL+'activation-notification-v1.json'),fresh_prepublication_runtime_review=pin('campaign-code/theory389/review-runtime/review-v1.json'),automatic_promotions=0,aliases_mutated=False,implementations_mutated=False,services_are_separately_callable=True,native_euler_is_partial_arithmetic_not_physical_law=True)
    save('review-v1.json',report)
    save('seal-v1.json',dict(schema='Theory389ActualCurrentPublicReviewSeal-v1',status=report['status'],review=pin(P/'review-v1.json'),script=pin(P/'validate_current_v1.py'),start_pins=pin(P/'start-pins-v1.json'),automatic_promotions=0))
    print(json.dumps(dict(status=report['status'],checked=len(checked),native=len(native),manual=len(manual),queries=len(queries))),flush=True)
    if not ok:raise SystemExit(1)
if __name__=='__main__':main()

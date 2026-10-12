"""Plan, then independently check final current services/native routes/manual.

Default execution is read-only planning. --execute requires already activated
immutable aliases and writes only this service-review directory. Root may copy
the resulting review unchanged to root/public-validation/review-v1.json.
"""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import argparse,gzip,json,os,re,shlex,subprocess,sys
from check_public_services_v1 import ROOT,OUT,pin,save,require,plan,run_case,public,core

ENV=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')

def read(path):return json.loads((ROOT/path).read_bytes())

def manual_commands(text):
    commands=[]
    for block in re.findall(r'```(?:bash|sh|shell)\n(.*?)```',text,flags=re.S):
        pending=''
        for raw in block.splitlines():
            line=raw.strip()
            if not line or line.startswith('#'):continue
            if line.endswith('\\'):pending+=line[:-1]+' ';continue
            literal=pending+line;pending='';tokens=shlex.split(literal)
            require(not any(t in {'|','||','&&',';','>','>>','<'} for t in tokens),'Literal manual shell syntax requires explicit root review: '+literal)
            require(tokens and tokens[0] in {'python','python3','./campaign-code/theory361/run-python.sh'},'Unsupported literal manual command: '+literal)
            require(not any('PATH.json' in t or 'SIBLING_DIRECTORY' in t for t in tokens),'Manual command is an uninstantiated placeholder: '+literal)
            commands.append((literal,tokens))
        require(not pending,'Unterminated manual continuation')
    require(commands,'No executable fenced manual commands')
    return commands

def run(name,command,expected=0):
    process=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=300,env=ENV)
    output=save('final-public-v1/'+name+'.json.gz',gzip.compress((json.dumps(dict(command=command,returncode=process.returncode,stdout=process.stdout,stderr=process.stderr),indent=2,sort_keys=True)+'\n').encode(),mtime=0))
    row=dict(name=name,command=command,returncode=process.returncode,expected_returncode=expected,output=output,passed=process.returncode==expected)
    try:value=json.loads(process.stdout)
    except json.JSONDecodeError:value=None
    require(row['passed'],'Final public command exit differs: '+name)
    return row,value

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',default='theory390-search-current-v1.json')
    parser.add_argument('--execute',action='store_true')
    args=parser.parse_args()
    cfg,rows,new,before=plan(args.config)
    manual=cfg['immutable_manual'];commands=manual_commands((ROOT/manual).read_text())
    baseline=read('theory390-baseline.json');prior=json.loads(core.read_pin(baseline['current_search']));extension=prior['native_composition_extension']
    require(cfg['entrypoint']==prior['entrypoint'] and cfg['native_composition_extension']==extension,'Inherited native routing changed')
    probes='campaign-code/theory389/root/native-probes/'
    native_cases=[('positive',3,'constructed'),('changed',3,'constructed'),('partial',2,'budget-stop'),('shape-zero',3,'no-certificate')]
    for name,_,_ in native_cases:
        for kind in ('given','request','goal'):pin(probes+name+'-'+kind+'-v1.json')
    if not args.execute:
        print(json.dumps(dict(status='PLAN-ONLY',new_service_invocations=2*len(new),native_cases=[r[0] for r in native_cases],literal_manual_commands=len(commands),configuration=pin(args.config),manual=pin(manual),repository_writes=0,automatic_promotions=0),indent=2));return
    initial=dict(configuration=pin(args.config),manual=pin(manual),registry=cfg['checked_source_services']['manifest'],admission=cfg['checked_source_services']['admission'],implementation=pin(Path(__file__)),automatic_promotions=0)
    start=save('final-public-start-v1.json',(json.dumps(initial,indent=2,sort_keys=True)+'\n').encode())
    base=['./campaign-code/theory361/run-python.sh',cfg['entrypoint']]
    info_row,info=run('current-info',base+['info']);require(info['configuration']['sha256']==initial['configuration']['sha256'],'Info read another configuration')
    frontier=info['result']['reviewed_frontier'];native_info=info['result']['native_composition_extension']
    publication=read('theory390-scoped-math-publication-v1.json')
    library=read(cfg['reviewed_frontier']['manifest']['path']);records=[]
    for lib in library['libraries']:records.extend(json.loads(core.read_pin(lib['records']))['records'])
    counts=dict(total=len(records),scoped_results=sum(r['record_kind']=='scoped-result' for r in records),pending_questions=sum(r['record_kind']=='pending-question' for r in records))
    require(counts==dict(total=publication['cumulative_reviewed_records'],scoped_results=publication['cumulative_scoped'],pending_questions=publication['cumulative_pending']),'Published library count differs')
    require(frontier['records']==counts['total'] and set(frontier['ids'])=={r['id'] for r in records},'Public info omits or invents written records')
    roles=read('campaign-code/theory390/root/input-versions-v1.json');selected=json.loads(core.read_pin(roles['inputs']['selected_records']))['records']
    require({r['id'] for r in selected}<={r['id'] for r in records},'Current selected record absent')
    quals=cfg['reviewed_frontier']['required_qualification_record_ids'];require(set(quals)==set(frontier['current_qualified_record_ids']),'Public record qualification set differs')
    query_ids=list(dict.fromkeys([*quals,selected[0]['id'],selected[-1]['id']]))
    queries=[]
    for i,ident in enumerate(query_ids):
        row,data=run('exact-query-'+str(i),base+['query',ident,'--reviewed-only','--limit','1']);matches=data['result']['reviewed_frontier']['matches']
        require(matches and matches[0]['id']==ident and matches[0]['exact_address'] is True,'Exact current query mismatch: '+ident)
        if ident in quals:require(matches[0]['record'].get('current_receiver_qualification') is not None,'Current record qualification absent')
        row.update(query=ident,qualified_record=ident in quals);queries.append(row)
    listrow,discovered=run('service-discovery',[sys.executable,'apoly/checked_source_service_qualified.py','list'])
    require({r['id'] for r in discovered['matches']}=={r['id'] for r in rows},'Actual public service discovery differs')
    with ThreadPoolExecutor(max_workers=2) as pool:
        checked=list(pool.map(run_case,[(args.config,row,kind) for row in new for kind in ('positive','hostile')]))
    native=[]
    for name,budget,expected_status in native_cases:
        command=base+['native','--given',probes+name+'-given-v1.json','--request',probes+name+'-request-v1.json','--goal',probes+name+'-goal-v1.json','--execute','--reviewer','Theory390-independent-final-public-review','--evidence',start['path'],'--checker-budget',str(budget),'--max-steps','3']
        row,data=run('native-'+name,command);result=data['result']['result']
        require(result['status']==expected_status and result['checker_calls']<=budget,'Native typed execution outcome differs: '+name)
        if name=='partial':require(result['checker_calls']==2 and result['result'] is None and result['certificate'] is None and len(result['partial_constructions'])==2,'Native budget2 lost useful partial boundary')
        row.update(case_class='hostile' if name=='shape-zero' else name,result_status=result['status'],checker_calls=result['checker_calls'],input=pin(probes+name+'-given-v1.json'));native.append(row)
    manual_rows=[]
    for i,(literal,argv) in enumerate(commands):
        row,_=run('manual-'+str(i),argv);row.update(command=literal,actual_argv=argv,literal_fenced_command=True);manual_rows.append(row)
    require(public.load(str(ROOT/args.config))==before,'Final service configuration changed during review')
    require(pin(args.config)==initial['configuration'] and pin(manual)==initial['manual'],'Immutable manual or configuration changed during review')
    require((ROOT/'search-current.json').read_bytes()==(ROOT/args.config).read_bytes() and (ROOT/'search-manual.md').read_bytes()==(ROOT/manual).read_bytes(),'Final aliases changed during review')
    for key in ('current_entrypoint_rule_union','current_entrypoint_interface_union'):require(native_info[key]==extension[key],'Native union differs: '+key)
    report=dict(schema='Theory390ActualCurrentPublicReview-v1',status='PASS',authority='Independent actual postactivation CLI/manual observations; no mathematical admission.',current_configuration=initial['configuration'],current_manual=initial['manual'],native_entrypoint=cfg['entrypoint'],current_entrypoint_rule_union=native_info['current_entrypoint_rule_union'],current_entrypoint_interface_union=native_info['current_entrypoint_interface_union'],aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,checked_services_discovered=len(discovered['matches']),reviewed_library=counts,all_selected_ids_discovered=True,qualification_ids=quals,checked_invocations=checked,native_invocations=native,manual_commands=manual_rows,literal_fenced_commands=len(commands),retrieval_invocations=queries,current_info=info_row,service_discovery=listrow,start_pins=start,implementation=pin(Path(__file__)),automatic_promotions=0,aliases_mutated=False,implementations_mutated=False)
    receipt=save('final-public-review-v1.json',(json.dumps(report,indent=2,sort_keys=True)+'\n').encode())
    print(json.dumps(dict(status='PASS',review=receipt,checked=len(checked),native=len(native),manual=len(manual_rows),queries=len(queries)),indent=2))

if __name__=='__main__':main()

"""Execute literal416 manual recipes only after root activation.

Before activation --prepare-plan writes only reviewer plan/inputs. After an
explicit root signal, --activated executes the frozen commands and creates the
documented fresh sibling view. It never activates aliases or changes evidence.
"""
from pathlib import Path
from hashlib import sha256
import collections,copy,gzip,json,os,re,shlex,subprocess,sys,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;O=D/'public-outputs-v1'
MANUAL_INPUT='campaign-code/theory416/root/manual-input-v1.md'
CONFIG='theory416-search-current-v1.json';MANUAL='theory416-search-manual-v1.md'
PLAN=D/'publication-validation-plan-v1.json'
def read(p):
    p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
    return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
    p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,msg):
    if not ok:raise AssertionError(msg)
def freeze(p,data):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():need(p.read_bytes()==data,'Frozen output differs: '+str(p))
    else:p.write_bytes(data)
def dump(p,obj):freeze(p,(json.dumps(obj,sort_keys=True,indent=2)+'\n').encode())
def commands(text):
    return [line.strip()for block in re.findall(r'```(?:bash|sh)\n(.*?)```',text,re.S)
            for line in block.replace('\\\n',' ').splitlines()if line.strip()and not line.lstrip().startswith('#')]
def prepare():
    literal=commands((R/MANUAL_INPUT).read_text());need(len(literal)==19,'Review changed manual command count before executing')
    given=read('campaign-code/theory416/runtime/native/public-ready-given-v1.json')
    changed=copy.deepcopy(given)
    changed[1]['value']['divisor_coefficients']=[-x for x in changed[1]['value']['divisor_coefficients']]
    hostile=copy.deepcopy(given);hostile[0]['value']['checkpoint']['history'][2][1]='R'
    for label,g in [('native-negative',changed),('native-history-hostile',hostile)]:dump(D/'public-inputs-v1'/(label+'.json'),g)
    duplicate=D/'public-inputs-v1/duplicate-principal.json'
    freeze(duplicate,b'{"schema":"Theory416Principal114Request-v1","schema":"Theory416Principal114Request-v1"}\n')
    view='../poly_complex-theory416-search-view'
    route=['python3','apoly/policy_bound_search_416.py','run','--directory',view,'--']
    tail=['--request','campaign-code/theory416/runtime/native/public-ready-request-v1.json','--goal','campaign-code/theory416/runtime/native/public-ready-goal-v1.json',
          '--execute','--reviewer','Theory416-independent-public-review','--evidence',str(PLAN.relative_to(R)),'--max-steps','2']
    extra=[]
    for name,inp,budget,status,kind in [
        ('native-negative','campaign-code/theory416/review-runtime/public-inputs-v1/native-negative.json',2,'constructed','changed'),
        ('native-one-callback','campaign-code/theory416/runtime/native/public-ready-given-v1.json',1,'budget-stop','partial'),
        ('native-history-hostile','campaign-code/theory416/review-runtime/public-inputs-v1/native-history-hostile.json',2,'no-certificate','hostile')]:
        extra.append(dict(name=name,command=route+['native','--given',inp,*tail,'--checker-budget',str(budget)],expected_returncode=0,kind='native',expected_status=status,case_class=kind))
    extra.append(dict(name='policy-config-override',command=route+['--c=other.json','info'],expected_returncode=2,kind='guard'))
    extra.append(dict(name='service-duplicate-key',command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute','t416-principal114-checked-v1','--input',str(duplicate.relative_to(R))],expected_returncode=2,kind='service',service_id='t416-principal114-checked-v1',case_class='hostile'))
    extra.append(dict(name='service-witt-boundary',command=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute','t416-witt-fvr-finite-q1-checked-v3','--input','campaign-code/theory416/runtime/requests/witt-fvr-level-crossing-v3.json'],expected_returncode=2,kind='service',service_id='t416-witt-fvr-finite-q1-checked-v3',case_class='hostile'))
    extra.append(dict(name='inherited415-planning-route',command=route+['native','--given','campaign-code/theory415/runtime/native/public-ready-given-v1.json','--request','campaign-code/theory415/runtime/native/public-ready-request-v1.json','--max-steps','2'],expected_returncode=0,kind='inherited-planning'))
    extra.append(dict(name='installed-supporting-counts',command=['/usr/bin/python3.14','-I','-B','campaign-code/theory416/review-runtime/public_supporting_counts_v1.py'],expected_returncode=0,kind='counts'))
    plan=dict(schema='Theory416IndependentPublicationValidationPlan-v1',status='PREPARED-NOT-EXECUTED',before_activation=True,execution_performed=False,
        root_activation_signal_required=True,activation_aliases_required=True,manual_input=pin(MANUAL_INPUT),implementation=pin(__file__),
        supporting_implementation=pin(D/'public_supporting_counts_v1.py'),literal_fenced_commands=len(literal),
        manual_commands=[dict(name='manual-'+str(i+1).zfill(2),literal=line,command=shlex.split(line),expected_returncode=0)for i,line in enumerate(literal)],
        extra_cases=extra,per_command_timeout_seconds=600,documented_new_view=view,
        current_reviewed_map=pin('campaign-code/theory416/runtime/publication-role-map-v3.json'),
        public_side_effects='Create documented nonsymlink sibling policy view through exact manual prepare command; write only reviewer plans, inputs and outputs otherwise.',
        validation_scope='All19 literal commands, all6 public service successes, current native positive/changed/partial/hostile, strict dispatcher guards, changed415 live route sentinel, actual434/442 union and24/33 supporting counts, current selected records and guards.',
        no_historical_mathematical_replay=True,unchanged_mathematical_proof_credit=0,automatic_promotions=0)
    dump(PLAN,plan);print(json.dumps(dict(status='READY-AWAITING-ROOT-ACTIVATION',plan=pin(PLAN),literal_commands=19,additional_cases=len(extra)),indent=2))

CP=MP=None
def stable():
    need(pin(CONFIG)==CP and pin(MANUAL)==MP,'Published snapshot changed during public review')
    need((R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes(),'Configuration alias is not activated snapshot')
    need((R/'search-manual.md').read_bytes()==(R/MANUAL).read_bytes(),'Manual alias is not activated snapshot')
def invoke(case):
    stable();name=case['name'];cmd=case['command'];expected=case['expected_returncode'];rp=O/(name+'-receipt.json')
    inputs={flag:pin(cmd[cmd.index(flag)+1])for flag in ['--input','--given','--request','--goal']if flag in cmd and cmd[cmd.index(flag)+1]!='-'}
    if rp.exists():
        row=read(rp);need(row['command']==cmd and row['configuration']==CP and row['manual']==MP and row['command_input_pins']==inputs,'Resume evidence changed')
        for key in ['output','stderr']:need(pin(row[key]['path'])==row[key],'Existing invocation bytes changed')
        stdout=gzip.decompress((R/row['output']['path']).read_bytes());stderr=gzip.decompress((R/row['stderr']['path']).read_bytes())
    else:
        start=time.monotonic();timed_out=False
        try:
            child=subprocess.run(cmd,cwd=R,capture_output=True,timeout=600,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
            code=child.returncode;stdout=child.stdout;stderr=child.stderr
        except subprocess.TimeoutExpired as exc:
            code=-124;stdout=exc.stdout or b'';stderr=exc.stderr or b'';timed_out=True
        out=O/(name+'-stdout.json.gz');err=O/(name+'-stderr.txt.gz')
        freeze(out,gzip.compress(stdout,mtime=0));freeze(err,gzip.compress(stderr,mtime=0))
        row=dict(name=name,command=cmd,literal_command=case.get('literal'),configuration=CP,manual=MP,
            command_input_pins=inputs,returncode=code,expected_returncode=expected,output=pin(out),stderr=pin(err),
            elapsed_seconds=time.monotonic()-start,timed_out=timed_out,passed=code==expected,automatic_promotions=0)
        dump(rp,row)
    need(row['returncode']==expected,(name,row['returncode'],stderr[:1000],stdout[:1000]));stable()
    print('PUBLIC',name,'exit',row['returncode'],flush=True)
    try:value=json.loads(stdout or stderr)
    except json.JSONDecodeError:value=dict(raw_stdout=stdout.decode(),raw_stderr=stderr.decode())
    return row,value
def unwrap(out):return out['result']if out.get('schema')=='PolicyBoundSearchResult-v2'else out
def native_observation(row,out,kind):
    need(out['execution_route']=='Recorder415-or-Continuation416-live-current-policy','Wrong native policy route')
    need(out['current_native_admission_checked_before_and_after']is True and out['returncode']==row['returncode'],'Native admission or child exit missing')
    actual=unwrap(out)['result'];result=actual.get('result')
    return dict(row,case_class=kind,execution_route=out['execution_route'],actual_checker_calls=0 if result is None else result['checker_calls'],
        terminal_status='planning-only'if result is None else result['status']),result

def run():
    global CP,MP
    plan=read(PLAN);need(plan['implementation']==pin(__file__)and plan['manual_input']==pin(MANUAL_INPUT),'Prepared harness/manual changed')
    CP=pin(CONFIG);MP=pin(MANUAL);stable();cfg=read(CONFIG)
    need(cfg['entrypoint']=='apoly/current_atlas_search_416.py','416 frontend not activated')
    need((R/MANUAL).read_bytes()==(R/MANUAL_INPUT).read_bytes(),'Published manual differs from reviewed literal input')
    need(commands((R/MANUAL).read_text())==[x['literal']for x in plan['manual_commands']],'Published literal commands differ')
    contracts=read('campaign-code/theory416/runtime/candidate-service-contract-proposals-v3.json')['services'];by={s['id']:s for s in contracts}
    reg=read(cfg['checked_source_services']['manifest']['path']);old=read(read('theory415-search-current-v1.json')['checked_source_services']['manifest']['path'])
    need(len(reg['services'])==276 and reg['services'][:270]==old['services'],'Inherited service prefix/count changed')
    need({s['id']for s in reg['services'][270:]}==set(by),'Six new public service identities differ')
    for row in reg['services'][270:]:need({k:v for k,v in row.items()if k!='authority'}=={k:v for k,v in by[row['id']].items()if k!='authority'},'Changed admitted contract beyond root authority')
    manual=[];checked=[];native=[];extra=[];info=None;support=None;discovered=None
    def service(row,out,sid,kind):
        need(type(out['automatic_promotions'])is int and out['automatic_promotions']==0,'Dispatcher promotion boundary')
        if row['returncode']==0:
            need(out['status']=='checked'and out['output']['schema']==by[sid]['output_schema'],'Missing checked output/schema')
            need(out['output']['automatic_promotions']==0 and out['output']['native_composable']is False,'Nested service promotion/native boundary')
        else:need(out['status']in ['rejected','guard-rejected'],'Public service hostile not rejected')
        return dict(row,service_id=sid,case_class=kind,input=pin(row['command'][row['command'].index('--input')+1]))
    for case in plan['manual_commands']:
        row,out=invoke(case);manual.append(row);cmd=case['command']
        if 'apoly/policy_bound_search_416.py'in cmd:
            if 'prepare'in cmd:need(out['only_substitution']=='AGENTS.md','Policy prepare substitution differs')
            elif 'info'in cmd:info=(row,out);need(out['execution_route']=='Source-Euler389-historical-policy-view','Info inherited route differs')
            elif '--reviewed-only'in cmd:
                ident=cmd[cmd.index('query')+1]
                need(unwrap(out)['result']['reviewed_frontier']['matches'][0]['id']==ident,'Literal current record query failed')
            elif 'native'in cmd:
                observation,result=native_observation(row,out,'positive'if'--execute'in cmd else'planning');native.append(observation)
                if '--execute'in cmd:
                    need(result['status']=='constructed'and result['checker_calls']==2,'Literal native execution did not construct')
                    value=result['result'];need(value['product']==1357 and value['factor_power_identity']is True,'Actual product/function power differs')
                    c=value['cost_accounting'];need(c['total_source_transition_calls']==542 and c['additional_recorder_steps']==71932,'Both replay/literal recorder costs differ')
        elif 'apoly/checked_source_service_qualified.py'in cmd:
            if 'execute'in cmd:checked.append(service(row,out,cmd[cmd.index('execute')+1],'positive'))
            else:need({s['id']for s in out['matches']}==set(by),'Public service discovery does not find all six');discovered=row
        elif 'compact_ledger_events_v1.py'in ' '.join(cmd):
            seq=int(cmd[cmd.index('--sequence')+1]);events=read('campaign-code/theory414/root/ledger-append-proposal-v1.json')['events']
            need(out==next(x for x in events if x['sequence']==seq),'Historical event reader changes exact event')
    for case in plan['extra_cases']:
        row,out=invoke(case);extra.append(row)
        if case['kind']=='native':
            observation,result=native_observation(row,out,case['case_class']);native.append(observation)
            need(result['status']==case['expected_status'],'Native changed/partial/hostile status differs')
        elif case['kind']=='service':checked.append(service(row,out,case['service_id'],case['case_class']))
        elif case['kind']=='guard':need(out['status']=='rejected','Policy configuration override accepted')
        elif case['kind']=='inherited-planning':
            observation,result=native_observation(row,out,'inherited-planning');need(result is None,'Inherited415 sentinel unexpectedly executed');native.append(observation)
        elif case['kind']=='counts':support=(row,out);need((out['rules'],out['interfaces'],out['checker_calls'])==(24,33,0),'Installed supporting counts differ')
    need(info is not None and support is not None and discovered is not None,'Missing actual current route observations')
    ext=unwrap(info[1])['result']['native_recorder_continuation_extension']
    for key,val in [('inherited_Source_rules',427),('inherited_Source_interfaces',439),('Euler389_rules',3),('Euler389_interfaces',1),('Recorder415_rules',2),('Recorder415_interfaces',1),('new_component_rules',2),('new_component_interfaces',1),('current_entrypoint_rule_union',434),('current_entrypoint_interface_union',442)]:need(ext[key]==val,'Current native union differs: '+key)
    # Validate the actual current record owner and newly published guards. This
    # reads the current data; it replays no historical mathematical checker.
    sys.path.insert(0,str(R/'apoly'))
    from reviewed_frontier_qualified import QualifiedReviewedFrontier
    owner=QualifiedReviewedFrontier(cfg)
    try:
        actual={x['id']:x for x in owner._records};need(len(actual)==len(owner._records),'Duplicate current record identity')
        versions=read('campaign-code/theory416/root/input-versions-v1.json');selected_ref=versions['inputs']['selected_records']
        need(pin(selected_ref['path'])==selected_ref,'Changed selected records')
        selected=read(selected_ref['path'])['records']
        for row in selected:need(actual[row['id']]==row and owner.current_view(row)==row,'Published row or guard differs: '+row['id'])
        kinds=collections.Counter(x.get('record_kind')for x in owner._records);owner.verify()
    finally:owner.close()
    counts=dict(total=len(actual),scoped_results=kinds['scoped-result'],pending_questions=len(actual)-kinds['scoped-result'])
    pub=read('theory416-scoped-math-publication-v1.json')
    need(counts==dict(total=pub['cumulative_reviewed_records'],scoped_results=pub['cumulative_scoped'],pending_questions=pub['cumulative_pending']),'Published/current library counts differ')
    need(unwrap(info[1])['result']['reviewed_frontier']['records']==counts['total'],'Actual info census differs')
    stable()
    review=dict(schema='Theory416ActualCurrentPublicReview-v1',status='PASS',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,
        aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,current_configuration=CP,current_manual=MP,
        literal_fenced_commands=len(manual),manual_commands=manual,checked_invocations=checked,checked_services_discovered=len(reg['services']),
        reviewed_library=counts,current_info=info[0],service_discovery=discovered,native_entrypoint=cfg['entrypoint'],
        inherited_Source_rules=427,inherited_Source_interfaces=439,Euler389_rules=3,Euler389_interfaces=1,Recorder415_rules=2,Recorder415_interfaces=1,
        current_entrypoint_rule_union=434,current_entrypoint_interface_union=442,new_native_rules=2,new_native_interfaces=1,
        local_RecorderContinuation114_416_supporting_engine_rules=support[1]['rules'],local_RecorderContinuation114_416_supporting_engine_interfaces=support[1]['interfaces'],
        native_invocations=native,supporting_engine_observation=support[0],extra_invocations=extra,selected_records=selected_ref,
        selected_record_count=len(selected),all_selected_current_records_and_guards_equal=True,exact270_service_prefix_preserved=True,
        plan=pin(PLAN),implementation=pin(__file__),independent_prepublication_review=pin(D/'advisory-review-v2.json'),
        actual_literal_policy_prepare_and_run=True,aliases_mutated=False,unchanged_mathematical_proof_credit=0,
        limitations=['First actual published routes justify frozen valid inputs; no new mathematical proof or paper-to-execution credit.',
                    'Actual source/recorder transitions, principal calls and checker callbacks remain distinct.',
                    'Root adoption and full campaign closure are separate.'])
    dump(D/'public-review-v1.json',review)
    print(json.dumps(dict(status='PASS',literal_commands=len(manual),service_calls=len(checked),native_cases=len(native),selected_records=len(selected)),indent=2),flush=True)

if __name__=='__main__':
    if sys.argv[1:]==['--prepare-plan']:prepare()
    elif sys.argv[1:]==['--activated']:run()
    else:raise SystemExit('Use --prepare-plan; execute --activated only after explicit root activation signal.')

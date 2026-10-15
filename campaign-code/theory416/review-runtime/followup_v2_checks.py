"""Independent policy-wrapper and sixth-service followup; no live alias changes."""
from independent_checks_v1 import *
import io

FD=D/'followup-v2'
FD.mkdir(exist_ok=True)
def put(name,value):return save('followup-v2/'+name,value)

def wrapper_checks():
    W=mod('apoly/policy_bound_search_416.py','review_policy416')
    assert (ROOT/'apoly/current_atlas_search_416.py').read_bytes()==(RT/'current_atlas_search_416.py').read_bytes()
    assert (ROOT/'campaign-code/theory416/root/native-composition/component_v1.py').read_bytes()==(RT/'native_component_v1.py').read_bytes()
    cfg=load(RT/'search-current-snapshot-v1.json')
    cfg['entrypoint']='apoly/current_atlas_search_416.py'
    cfg['policy_bound_native_search']=dict(qualified_entrypoint=pin('apoly/current_atlas_search_416.py'),entrypoint='apoly/policy_bound_search_416.py',
        implementation=pin('apoly/policy_bound_search_416.py'),current_policy=pin('AGENTS.md'),historical_policy=pin(W.SNAPSHOT),automatic_promotions=0)
    cfg['native_recorder_continuation_extension']=dict(component='RecorderContinuation114_416',admission=pin('campaign-code/theory416/root/native-composition-admission-v1.json'),automatic_promotions=0)
    config=put('bounded-installed-route-config-v1.json',cfg)
    W.policy();W.configuration_binding(ROOT/config['path']);router,admissions=W.live_native_binding(config['path'])
    identity=W.system_python_identity()
    rows=[]
    for name,interface,live in [('continuation416',router.INTERFACE,True),('recorder415',router.previous.INTERFACE,True),('unknown-source-interface','missing-review-interface',False)]:
        request=put('requests/'+name+'.json',dict(interface=interface,inputs=['checkpoint','divisor']))
        args=['native','--given',str(RT/'native/public-ready-given-v1.json'),'--request',str(ROOT/request['path'])]
        command,route,stdin=W.dispatch_request(router,args)
        assert command=='native' and route is live and stdin is None
        rows.append(dict(case=name,routed_live=route))
    for name,sort,live in [('interfaces416',router.OUTPUT,True),('interfaces415',router.previous.OUTPUT,True),('interfaces-source','Source',False)]:
        command,route,_=W.dispatch_request(router,['interfaces','--given',str(RT/'native/public-ready-given-v1.json'),'--output-sort',sort])
        assert command=='interfaces' and route is live;rows.append(dict(case=name,routed_live=route))
    stdin_request=json.dumps(dict(interface=router.INTERFACE,inputs=['checkpoint','divisor']))
    original=sys.stdin
    try:
        sys.stdin=io.StringIO(stdin_request)
        _,route,preserved=W.dispatch_request(router,['native','--given',str(RT/'native/public-ready-given-v1.json'),'--request','-'])
        assert route is True and preserved==stdin_request
    finally:sys.stdin=original
    guards=[]
    for name,args,data in [
        ('multiple-stdin',['native','--given','-','--request','-'],stdin_request),
        ('duplicate-request-key',['native','--given',str(RT/'native/public-ready-given-v1.json'),'--request','-'],'{"interface":"a","interface":"b"}')]:
        original=sys.stdin
        try:
            sys.stdin=io.StringIO(data)
            try:W.dispatch_request(router,args)
            except (ValueError,KeyError)as exc:guards.append(dict(case=name,rejected=True,reason=str(exc)))
            else:raise AssertionError(name)
        finally:sys.stdin=original
    bad=copy.deepcopy(cfg);bad['policy_bound_native_search']['implementation']['sha256']='0'*64
    badref=put('requests/stale-policy-binding.json',bad)
    try:W.configuration_binding(ROOT/badref['path'])
    except ValueError as exc:guards.append(dict(case='stale-wrapper-pin',rejected=True,reason=str(exc)))
    else:raise AssertionError('stale wrapper accepted')
    bad=copy.deepcopy(cfg);del bad['native_recorder_continuation_extension']
    badref=put('requests/missing416.json',bad)
    try:W.live_native_binding(badref['path'])
    except ValueError as exc:guards.append(dict(case='missing416-admission',rejected=True,reason=str(exc)))
    else:raise AssertionError('missing416 accepted')
    # Actual installed routing and engine-contract verification, with zero checker
    # budget, under a review-local config. No aliases or historical view created.
    command=[W.SYSTEM_PYTHON,'-I','-B','apoly/current_atlas_search_416.py','--config',config['path'],'native',
        '--given',str(RT/'native/public-ready-given-v1.json'),'--request',str(RT/'native/public-ready-request-v1.json'),
        '--goal',str(RT/'native/public-ready-goal-v1.json'),'--execute','--checker-budget','0','--max-steps','2',
        '--reviewer','Theory416-independent-wrapper-followup','--evidence','campaign-code/theory416/review-runtime/followup_v2_checks.py']
    cp=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=120)
    assert cp.returncode==0,(cp.stdout,cp.stderr)
    out=json.loads(cp.stdout);assert out['result']['component']=='RecorderContinuation114_416' if 'component'in out['result'] else out['result']['envelope']['component']=='RecorderContinuation114_416'
    assert out['result']['result']['status']=='budget-stop' and out['result']['result']['checker_calls']==0
    execution=put('installed-zero-budget-route-v1.json.gz',dict(command=command,exit_code=cp.returncode,output=out,stderr=cp.stderr))
    _,after=W.live_native_binding(config['path']);assert after==admissions
    return put('policy-wrapper-review-v1.json',dict(schema='Theory416IndependentPolicyWrapperReview-v1',status='PASS-ADVISORY',root_adjudicated=False,
        independent_of_primary=True,automatic_promotions=0,wrapper=pin('apoly/policy_bound_search_416.py'),router=pin('apoly/current_atlas_search_416.py'),
        config=config,dispatch_cases=rows,stdin_preserved=True,guard_cases=guards,installed_route=execution,system_interpreter=identity,
        both_admissions_validated_before_after=True,router_and_component_byte_identical=True,
        historical_view_created=False,live_aliases_modified=False,full_wrapper_run_not_executed=True,
        required_later='Actual wrapper prepare/run and full successful public native/service execution after root activation. This is bounded dispatch/guard and installed-router review.',
        source389_route='Unchanged inherited launcher in separate historical-policy view; reviewed by code comparison, no new old-mathematics replay.'))

def witt_checks():
    service=load(RT/'candidate-service-contract-proposals-v3.json')['services'][-1]
    assert service['id']=='t416-witt-fvr-finite-q1-checked-v3'
    for ref in service['dependencies']:verify(ref)
    request=dict(schema='Theory416WittFVRRequest-v1',source_ring='F3[t,e]/(e^10)',target_ring='F3[t,d]/(d^27)',start_level=4,
        coefficients=[-23,14,7,5,-11,19,-2,8,4],word='RVF')
    frozen=put('witt-frozen-cases-v1.json',dict(schema='Theory416IndependentWittRuntimeCases-v1',before_execution=True,
        request=request,hostiles=['invalid-return-level','float-coefficient','substituted-target-ring'],automatic_promotions=0))
    rows=[]
    badfloat=copy.deepcopy(request);badfloat['coefficients'][0]=1.0
    cases=[('changed-word',request,0),('invalid-return-level',dict(request,word='RRRV'),0),
        ('crossing-after-return',dict(request,word='RRRVRR'),2),('float-coefficient',badfloat,2),('substituted-target-ring',dict(request,target_ring='F3[t,d]/(d^28)'),2)]
    for name,z,expected in cases:
        inp=put('requests/witt-'+name+'.json',z)
        command=['python3','-B',service['implementation']['path'],'--input',inp['path']]
        cp=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=120);out=json.loads(cp.stdout)
        assert cp.returncode==expected,(name,cp.returncode,out)
        if expected==0:
            assert out['status']=='PASS' and out['native_composable'] is False and out['automatic_promotions']==0
            assert all(x['map_commutes']for x in out['trace'])
            if name=='changed-word':assert out['source'] and out['target']
        else:assert out['status']=='GUARD_REJECTED'
        rows.append(dict(case=name,exit_code=cp.returncode,response=put('witt-'+name+'-response-v1.json.gz',dict(command=command,output=out,stderr=cp.stderr))))
    import checked_source_service as core,checked_source_service_qualified as qualified
    backend=[]
    for name,z,expected in [cases[0],cases[-1]]:
        output,code=core.execute(service,qualified.strict_input(json.dumps(z).encode()));output=qualified.qualify_result(output,None)
        assert code==expected and output['status']==('checked'if expected==0 else'guard-rejected')
        backend.append(dict(case=name,exit_code=code,response=put('witt-backend-'+name+'-v1.json.gz',output)))
    return put('witt-service-review-v1.json',dict(schema='Theory416IndependentSixthServiceRuntimeReview-v1',status='PASS-ADVISORY',automatic_promotions=0,
        root_adjudicated=False,independent_of_primary=True,service_id=service['id'],frozen_cases=frozen,standalone_cases=rows,backend_cases=backend,
        mathematical_review=pin('campaign-code/theory416/review-integral/witt-execution/adjudication-v1.json'),
        scope='Finite t-free q1 source-generated FVR module into chosen target envelope, p3 lengths1..4 only. No native port, full Witt complex, dt, derived, solid or training claim.'))

if __name__=='__main__':
    if sys.argv[1]=='wrapper':print(wrapper_checks())
    elif sys.argv[1]=='witt':print(witt_checks())

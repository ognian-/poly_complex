"""Fresh CLI invocations and malformed requests, without touching primary files."""
from pathlib import Path
import json, subprocess, copy, hashlib
D=Path(__file__).resolve().parent
P=Path('campaign-code/theory415/analytic')
specs=[
 ('order','classical_order_interval_v1.py',{'schema':'Theory415ClassicalOrderIntervalRequest-v1','receiver':'actual-81-head-classical-Gamma-Haar-coupling','time':'9/16'}),
 ('selected','selected_entropy_v1.py',{'schema':'Theory415SelectedGEMEntropyRequest-v1','receiver':'original-continuous-GEM-Gamma-selection','u':'2','a':'1','n':240}),
 ('pole','elliptic_branch_poles_v1.py',{'schema':'Theory415EplusBranchPoleRequest-v1','receiver':'fixed-Eplus-V2=4/3U3+9U2-6U+1','numerator':['2','-4','0','0','0','1'],'pole_order':1})]
rows=[]
for name,script,req in specs:
    cases=[('new-valid',req,True)]
    bad=copy.deepcopy(req);bad['receiver']='unbound-peer-receiver';cases.append(('wrong-receiver',bad,False))
    bad=copy.deepcopy(req);bad['unannounced']=True;cases.append(('unknown-field',bad,False))
    bad=copy.deepcopy(req)
    if name=='order':bad['time']=True
    elif name=='selected':bad['n']=True
    else:bad['pole_order']=True
    cases.append(('boolean-number',bad,False))
    bad=copy.deepcopy(req)
    if name=='order':bad['time']='1/2'
    elif name=='selected':bad['n']=1
    else:bad['pole_order']=9
    cases.append(('bound-hostile',bad,False))
    raw=json.dumps(req)[:-1]+',"receiver":"'+req['receiver']+'"}'
    cases.append(('duplicate-key',raw,False))
    cases.append(('nonobject',[],False))
    for label,body,accept in cases:
        rp=D/f'{name}-{label}-request-v1.json';op=D/f'{name}-{label}-response-v1.json';ep=D/f'{name}-{label}-stderr-v1.txt'
        rp.write_text(body if type(body) is str else json.dumps(body)+'\n')
        cmd=['./campaign-code/theory361/run-python.sh',str(P/script),str(rp)]
        run=subprocess.run(cmd,text=True,capture_output=True,timeout=60)
        op.write_text(run.stdout);ep.write_text(run.stderr)
        payload=json.loads(run.stdout)
        assert run.returncode==(0 if accept else 2),(name,label,run.returncode,run.stderr)
        assert payload['status']==('PASS' if accept else 'REJECT'),(name,label,payload)
        assert payload['automatic_promotions']==0
        if accept:assert payload['native_composable'] is False
        rows.append({'service':name,'case':label,'command':cmd,'exit_code':run.returncode,'status':payload['status'],'response':str(op),'stderr_empty':not run.stderr})
out={'schema':'Theory415IndependentAnalyticCLI-v1','status':'PASS','new_valid_requests':3,'hostile_requests':18,'rows':rows,'native_composable_admissions':0,'automatic_promotions':0}
(D/'service-cli-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS 3 fresh changed-valid CLI requests and 18 malformed/guard rejections')

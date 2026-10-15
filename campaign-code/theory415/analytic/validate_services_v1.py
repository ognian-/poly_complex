"""Changed exact cases and hostile guards for the three analytic candidates."""
from sage.all import *
from pathlib import Path
import json,sys,subprocess,hashlib
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
import elliptic_branch_poles_v1 as pole
import selected_entropy_v1 as selected
import classical_order_interval_v1 as order
rows=[]
for prefix,script in [('order','classical_order_interval_v1.py'),('pole','elliptic_branch_poles_v1.py'),('selected','selected_entropy_v1.py')]:
    for case in ['positive','changed','hostile']:
        request=D/(prefix+'-'+case+'-request-v1.json')
        proc=subprocess.run(['./campaign-code/theory361/run-python.sh',str(D/script),str(request)],capture_output=True,text=True,check=False)
        out=json.loads(proc.stdout);expected='REJECT' if case=='hostile' else 'PASS'
        assert out['status']==expected and proc.returncode==(2 if expected=='REJECT' else 0)
        (D/(prefix+'-'+case+'-cli-output-v1.json')).write_text(json.dumps(out,indent=2)+'\n')
        rows.append({'family':prefix,'case':case,'status':out['status'],'exit_code':proc.returncode})
exact=[]
P,U,Q=pole.P,pole.U,pole.Q
for m in [1,2,4,8]:
    for n in [0,1,3,8]:
        R=U**n+2*U+3
        A=Q*R.derivative()+(QQ(1)/2-m)*Q.derivative()*R
        a,b,F,steps=pole.reduce(A,m)
        assert a==b==0 and F==R/Q**m
        exact.append({'pole_order':m,'primitive_degree':n,'exact':True})
# Linear combination check on a changed nonexact branch-pole receiver.
for m in [1,3,8]:
    a,b,_,_=pole.reduce(U**5-3*U+1,m);c,d,_,_=pole.reduce(2*U**7+U**2,m)
    e,f,_,_=pole.reduce(3*(U**5-3*U+1)-2*(2*U**7+U**2),m)
    assert (e,f)==(3*a-2*c,3*b-2*d)
hostile=[]
for name,mod,prefix in [('order',order,'order'),('pole',pole,'pole'),('selected',selected,'selected')]:
    base=json.load(open(D/(prefix+'-positive-request-v1.json')))
    changes=[dict(base,receiver='different'),dict(base,extra=0),dict(base,schema='different')]
    if name=='order':changes +=[dict(base,time=True),dict(base,time='6/8'),dict(base,time='17')]
    if name=='pole':changes +=[dict(base,pole_order=9),dict(base,numerator=['1','0']),dict(base,numerator=[True]),dict(base,numerator=['2/2'])]
    if name=='selected':changes +=[dict(base,n=True),dict(base,u='2/2'),dict(base,a='0'),dict(base,u='1/128')]
    for request in changes:
        try:(mod.bounds if name=='order' else mod.evaluate)(request)
        except ValueError: hostile.append({'family':name,'rejected':True})
        else:raise AssertionError('hostile accepted')
out={'schema':'Theory415AnalyticServiceValidation-v1','status':'PASS','actual_CLI_calls':rows,'exact_branch_primitive_controls':exact,'changed_linearity_controls':3,'additional_hostile_controls':hostile,'automatic_promotions':0,'registered':False}
(D/'service-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual CLIs,16 exact rational primitives,3 changed linearities and',len(hostile),'hostiles')

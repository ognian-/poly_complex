"""Actual public CLI receiver and hostile controls, not a general marking proof."""
from pathlib import Path
import json,subprocess,sys
BASE=Path(__file__).resolve().parent
CLI=BASE/'c49_period_coordinates_v1.py'
D=BASE/'period-requests';D.mkdir(exist_ok=True)
checks=[]
def call(name,r,good=True):
 p=D/(name+'.json');p.write_text(json.dumps(r) if not isinstance(r,str) else r)
 cp=subprocess.run([sys.executable,'-B',str(CLI),str(p)],capture_output=True,text=True)
 out=json.loads(cp.stdout);assert cp.returncode==(0 if good else 2),(name,cp.returncode,cp.stdout,cp.stderr)
 checks.append(dict(name=name,returncode=cp.returncode,output=out));return out
schema='Theory426C49PeriodCoordinatesRequest-v1'
receiver='actual-C49-saturated-old-six-with-two-Prym-periods'
base=dict(schema=schema,receiver=receiver,mode='forward')
examples={'A-difference':[[-1,1],[1,1],[0,1],[0,1],[0,1],[0,1]],'B-difference':[[0,1],[0,1],[0,1],[-1,1],[1,1],[0,1]],'half-sum':[[1,2]]*6,'mixed':[[5,2],[-3,2],[9,2],[-5,2],[7,2],[13,2]]}
for name,cs in examples.items():
 out=call(name,dict(base,coefficients=cs))['result']
 inv=dict(schema=schema,receiver=receiver,mode='inverse',elliptic_pushforward=out['elliptic_pushforward'],period_boxes=out['period_boxes'])
 back=call(name+'-inverse',inv)['result'];assert back['coefficients']==cs and back['existence_certified'] is False
call('wrong-receiver',dict(base,receiver='arbitrary98',coefficients=examples['mixed']),False)
call('bool-coordinate',dict(base,coefficients=[[True,1]]+[[0,1]]*5),False)
call('nonintegral-half-A',dict(base,coefficients=[[1,2]]+[[0,1]]*5),False)
call('unknown-field',dict(base,coefficients=examples['mixed'],algebraic_cycle=True),False)
call('duplicate','{"schema":"Theory426C49PeriodCoordinatesRequest-v1","schema":"wrong"}',False)
call('nonfinite','{"schema":NaN}',False)
call('wide-inverse',dict(schema=schema,receiver=receiver,mode='inverse',elliptic_pushforward=[0,0],period_boxes=[['-100','100','-100','100']]*2),False)
last=checks[7]['output']['result']
call('inconsistent-push',dict(schema=schema,receiver=receiver,mode='inverse',elliptic_pushforward=[1,1],period_boxes=last['period_boxes']),False)
out=dict(schema='Theory426PeriodCoordinateChecks-v1',status='PASS',actual_cli_calls=len(checks),checks=checks,automatic_promotions=0)
(BASE/'period-coordinate-cli-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',calls=len(checks))))
